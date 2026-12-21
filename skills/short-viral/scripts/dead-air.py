#!/usr/bin/env python3
"""Dead-air map of a video, optionally joined with a retention curve.

Usage: python3 scripts/dead-air.py VIDEO [--voice VOICE_STEM] [--curve CURVE_CSV]
                                         [--holds "31.9-32.4,..."] [--min 0.25]

Read-only. Needs ffmpeg/ffprobe. Without a voice stem, voice gaps under music
come from voice-activity detection when the faster-whisper package is
installed; otherwise only full silences on the mix are found (reported).
Curve CSV: two columns, second and percent of viewers still watching.
Prints one JSON object.
"""
import json, re, subprocess, sys, argparse


def ff(args):
    p = subprocess.run(["ffmpeg", "-hide_banner", "-nostats"] + args,
                       capture_output=True, text=True)
    return p.stderr


def duration(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "csv=p=0", path], capture_output=True, text=True).stdout
    return float(out.strip())


def silences(path, mn):
    log = ff(["-i", path, "-af", f"silencedetect=n=-35dB:d={mn}", "-vn", "-f", "null", "-"])
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
    return [(s, e) for s, e in zip(starts, ends + [None] * (len(starts) - len(ends)))]


def vad_gaps(path, mn, total):
    try:
        from faster_whisper.audio import decode_audio
        from faster_whisper.vad import get_speech_timestamps, VadOptions
    except Exception:
        return None
    a = decode_audio(path, sampling_rate=16000)
    ts = get_speech_timestamps(a, VadOptions(threshold=0.5, min_silence_duration_ms=int(mn * 1000),
                                             speech_pad_ms=0, min_speech_duration_ms=100))
    gaps, prev = [], 0.0
    for t in ts:
        s, e = t["start"] / 16000, t["end"] / 16000
        if s - prev > mn:
            gaps.append((prev, s))
        prev = e
    if total - prev > mn:
        gaps.append((prev, total))
    return gaps


def video_events(path):
    log = ff(["-i", path, "-vf", "freezedetect=n=0.003:d=0.5", "-an", "-f", "null", "-"])
    fs = [float(x) for x in re.findall(r"freeze_start: ([\d.]+)", log)]
    fe = [float(x) for x in re.findall(r"freeze_end: ([\d.]+)", log)]
    log = ff(["-i", path, "-vf", "blackdetect=d=0.05:pic_th=0.9:pix_th=0.15", "-an", "-f", "null", "-"])
    black = [(float(a), float(b)) for a, b in re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", log)]
    log = ff(["-i", path, "-vf", "scdet=threshold=10", "-an", "-f", "null", "-"])
    cuts = sorted({round(float(x), 2) for x in re.findall(r"lavfi\.scd\.time: ([\d.]+)", log)})
    return list(zip(fs, fe + [None] * (len(fs) - len(fe)))), black, cuts


def drops(curve_path):
    pts = []
    for line in open(curve_path, encoding="utf-8"):
        parts = re.split(r"[,;\t]", line.strip())
        try:
            pts.append((float(parts[0]), float(parts[1].rstrip("%"))))
        except (ValueError, IndexError):
            continue
    out = []
    for (t0, v0), (t1, v1) in zip(pts, pts[1:]):
        if v0 - v1 >= 3:
            out.append({"from_s": t0, "to_s": t1, "lost_points": round(v0 - v1, 1)})
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--voice")
    ap.add_argument("--curve")
    ap.add_argument("--holds", default="")
    ap.add_argument("--min", type=float, default=0.25)
    a = ap.parse_args()
    total = duration(a.video)
    holds = []
    for h in filter(None, a.holds.split(",")):
        s, e = h.split("-")
        holds.append((float(s), float(e)))

    def intended(s, e):
        return any(s < he + 0.15 and e > hs - 0.15 for hs, he in holds)

    events = []
    for s, e in silences(a.video, a.min):
        events.append({"type": "silence_in_mix", "start": round(s, 2), "end": round(e if e else total, 2)})
    if a.voice:
        src, gaps = "voice stem", [(s, e if e else total) for s, e in silences(a.voice, a.min)]
    else:
        gaps = vad_gaps(a.video, a.min, total)
        src = "voice activity detection on the mix" if gaps is not None else None
    if gaps:
        for s, e in gaps:
            kind = "voice_starts_late" if s < 0.05 else "voice_gap"
            events.append({"type": kind, "start": round(s, 2), "end": round(e, 2)})
    frz, black, cuts = video_events(a.video)
    for s, e in frz:
        events.append({"type": "frozen_image", "start": round(s, 2), "end": round(e if e else total, 2)})
    for s, e in black:
        events.append({"type": "black_frames", "start": round(s, 2), "end": round(e, 2)})
    for ev in events:
        ev["duration"] = round(ev["end"] - ev["start"], 2)
        ev["intended_hold"] = intended(ev["start"], ev["end"])
    events.sort(key=lambda x: x["start"])
    res = {
        "file": a.video, "duration_s": round(total, 2), "min_gap_s": a.min,
        "voice_gap_source": src or "none: only full silences on the mix are visible; install faster-whisper or use the voice stem",
        "events": events,
        "visual_changes": {"first_15s": len([c for c in cuts if c <= 15]), "total": len(cuts)},
    }
    if a.curve:
        ds = drops(a.curve)
        for d in ds:
            d["events_near"] = [f'{e["type"]} {e["start"]}-{e["end"]}' for e in events
                                if e["start"] <= d["to_s"] + 1 and e["end"] >= d["from_s"] - 1
                                and not e["intended_hold"]]
        res["curve_drops"] = ds
    print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
