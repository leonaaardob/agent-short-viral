#!/bin/sh
# short-viral preflight: probes the machine side of the agent's environment.
# Usage: sh scripts/preflight.sh [work_dir]
# Prints one JSON object. Read-only: installs nothing, sends no credentials.
# Agent-side tools (image/video generation, scheduler, browser, secrets form,
# platform connectors) are not visible from a shell: inventory them yourself,
# see references/setup-and-state.md.

WORK_DIR="${1:-.}"
first=1

emit() { # key status detail
  if [ "$first" -eq 1 ]; then first=0; else printf ','; fi
  detail=$(printf '%s' "$3" | tr '\n"\\' '   ' | cut -c1-160)
  printf '\n  "%s": {"ok": %s, "detail": "%s"}' "$1" "$2" "$detail"
}

has() { command -v "$1" >/dev/null 2>&1; }

check_bin() { # key binary version_flag
  if has "$2"; then
    v=$("$2" $3 2>&1 | head -n 1)
    emit "$1" true "$v"
  else
    emit "$1" false "not found in PATH"
  fi
}

net() { # key url
  if has curl; then
    code=$(curl -s -o /dev/null -m 6 -w '%{http_code}' "$2" 2>/dev/null)
    case "$code" in
      000|"") emit "$1" false "no response from $2" ;;
      *) emit "$1" true "HTTP $code from $2" ;;
    esac
  else
    emit "$1" false "curl missing, cannot test $2"
  fi
}

printf '{\n  "skill": "short-viral", "preflight_version": "1"'
first=0

emit os true "$(uname -s 2>/dev/null) $(uname -m 2>/dev/null)"

check_bin ffmpeg ffmpeg -version
check_bin ffprobe ffprobe -version
if has ffmpeg; then
  filters=$(ffmpeg -hide_banner -filters 2>/dev/null)
  for f in loudnorm drawtext subtitles; do
    if printf '%s' "$filters" | grep -q " $f "; then
      emit "ffmpeg_$f" true "filter available"
    else
      emit "ffmpeg_$f" false "filter missing in this ffmpeg build"
    fi
  done
else
  for f in loudnorm drawtext subtitles; do emit "ffmpeg_$f" false "ffmpeg missing"; done
fi

check_bin python3 python3 --version
check_bin node node --version
check_bin npm npm --version
check_bin curl curl --version
check_bin monid_cli monid --version

stt=""
for b in whisper whisper-cli whisper-cpp; do
  if has "$b"; then stt="$b"; break; fi
done
if [ -n "$stt" ]; then emit whisper true "$stt found"; else emit whisper false "no whisper, whisper-cli or whisper-cpp in PATH"; fi

if has python3 && python3 -c "import faster_whisper" >/dev/null 2>&1; then emit faster_whisper true "python3 module found (voice-activity detection)"; else emit faster_whisper false "python3 module faster_whisper missing"; fi

if [ -d "$WORK_DIR" ] && [ -w "$WORK_DIR" ]; then
  free_mb=$(df -Pm "$WORK_DIR" 2>/dev/null | awk 'NR==2 {print $4}')
  emit work_dir_writable true "$WORK_DIR, ${free_mb:-?} MB free"
else
  emit work_dir_writable false "$WORK_DIR not writable"
fi

net net_web https://www.google.com
net net_monid_api https://api.monid.ai
net net_tiktok https://www.tiktok.com
net net_youtube https://www.youtube.com

printf '\n}\n'
