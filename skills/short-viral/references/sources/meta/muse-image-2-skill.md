# Prompting Muse Image

## Use style and character references

Muse Image has no internet access and cannot look up visual references. Include each
visual reference as an input image in `images` when calling `/v1/images/edits`.
In the prompt, use `@Image1` for the first attachment, `@Image2` for the second, and so on. Tags are case-sensitive.

- **Style reference.** Pick an example that shows the look the user wants. Name the qualities
  to carry over, such as the linework, palette, or paper texture.
- **Character reference.** Pick a view that shows the features needed in the new scene. For a
  full-body mascot, use an image that shows its silhouette and costume.

> Draw the fox from @Image1 buying a midnight ferry ticket. Keep its torn ear and blue scarf.
> Use the two-color ink and rough paper of @Image2. Frame the ticket window head-on.

## Gather web context before the API call

If the image depends on current facts or a webpage the user mentions, look them up before
calling Muse Image. Put the verified details directly in `prompt`. If appearance matters,
inspect a reference image and attach it in `images` on `/v1/images/edits`.

For a poster advertising a museum's current exhibition, look up the museum's listing and put
the exact title, dates, and venue in the prompt. If the user wants the museum facade in the
poster, attach a photo of it.

## Realistic image prompts

Use these techniques only for a photorealistic still or a reference frame for video that should
look like footage of real people.
For an illustrated portrait or an animated character, preserve the requested art style.

Preserve the subject, genre, mood and intensity. Compose around the main subject or action. Use shot → scene → physical evidence → context → finish as a flexible scaffold.

Choose the photographic genre first. Specify viewpoint, distance, framing and light. Describe their visible consequences rather than listing camera specifications. Broadcast sports needs readable action and coherent court geometry; landscapes need characteristic terrain and plausible seasonal conditions.

Show concrete physical relationships: where subjects look, what touches what, how weight is supported, and how the surroundings respond. Use a few contextual details. Avoid choreographing every expression or filling every background with clutter.

Describe exposure before adding texture: where highlights lose detail, shadows retain broad shapes, and distance limits resolution. Apply the same lighting and exposure to people and surroundings. For suitable daylight scenes, try directional sun with cooler reflected light; preserve other requested lighting.

For people, explicitly place the exposure effects on cheeks, hands and clothing, not just the background. Let bright skin patches lose fine detail and deep clothing folds lose texture. Keep these transitions consistent with the light source and material.

Direct beauty through composition, tonal depth, restrained color and areas of rest. Avoid making every surface equally sharp, bright or saturated. “Make it realistic,” elaborate skin descriptions, grain and blur are not reliable fixes.

Anchor materials in their surroundings: metal reflects colors, feet press into ground, thin leaves transmit light, and distant hills lose contrast. Keep unusual subjects and their surroundings physically coherent.

Write connected paragraphs. Keep lighting, scale, season and materials consistent. Describe texture visible at the camera’s distance. Express emotion through concrete actions, pauses and relationships between people, without prescribing every facial movement.

### Film-style shots

For a film-print look, try slightly underexposed 35mm, restrained color, lifted shadows, irregular grain and faint halation across the scene. Judge whole-frame photographic coherence.

## Output size and framing

For a preferred aspect ratio, describe it in the prompt and leave `size` on `auto`.
For a required ratio or exact dimensions, set `size` to a supported `WxH`, such as
`1920x1080` for 16:9.

### Precise editing

Ask Muse to preserve the framing and request the input dimensions
when supported. If the crop must be exact, crop the input first, request the cropped
dimensions, and save the crop offset so you can place the edit back on the original.
For example, to edit a 1608×1600 image at 1600×1600, remove four columns from each side
before the call. Place the result at `(4, 0)` on the original to align the two canvases.

## Animated GIFs

Generate the animation as a sequence of still frames, then assemble them into a GIF outside the API.
