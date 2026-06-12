# Leadership-visual prompt recipes

The AI image is a **presentation visual**, not an engineering artifact. Image models
garble dense text — so describe the architecture's SHAPE and STORY, never ask for exact
labels, IPs, or port numbers. The .drawio export carries the precision; this carries the wow.

## Prompt template

```
A premium <STYLE> illustration of an enterprise security architecture for a leadership
presentation. <ZONE STORY — 2-3 sentences: what zones exist, what sits in the center,
which direction data flows>. Clean composition, generous negative space, subtle depth,
corporate color palette anchored on <BRAND COLORS>. Minimal text: only short zone titles
(<LIST 3-5 SHORT TITLES>). No paragraphs of text, no port numbers, no small labels.
16:9 landscape, suitable for a title slide.
```

## Styles that land with leadership

| Style keyword | Look |
|---|---|
| `isometric 3D` | Tech-forward; zones as floating platforms, glowing data flows. The default. |
| `clean flat vector` | Modern SaaS-marketing look; best when brand colors must dominate. |
| `blueprint / technical schematic` | Dark navy + white line work; serious engineering tone. |
| `glassmorphism dashboard` | Translucent panels; good for SOC/monitoring stories. |

## Worked example (Splunk hybrid SIEM)

> A premium isometric 3D illustration of an enterprise security architecture for a
> leadership presentation. Two on-premises sites (a branch office and a headquarters data
> center) on the left send streams of glowing telemetry through a stylized WAN cloud into
> a large central cloud SIEM platform; on the right, the platform feeds a security
> automation layer and an IT service desk, with analysts at workstations. Clean
> composition, generous negative space, subtle depth, corporate palette anchored on
> Splunk green (#65A637) and deep purple (#7030A0). Minimal text: only short zone titles
> ("Branch", "Data Center", "Cloud SIEM", "Automation"). No paragraphs of text, no port
> numbers. 16:9 landscape, suitable for a title slide.

## Iteration rules

- User says "more professional" → drop saturation, add negative space, switch to flat vector.
- Garbled text appears → cut the title list down or add "no text at all".
- Wrong emphasis → restate which element is "the large central focal point".
- Keep every accepted prompt: save it next to the output as `<name>.visual-prompt.txt`
  and note the winning style in `memory/lessons/` so it becomes the user's default.

## Restyle mode (--ref-image) — added 2026-06-12

For an existing diagram render, prefer restyling over text-to-image:

```bash
python3 imagegen/generate_visual.py --provider openai \
  --ref-image diagram-canvas.png --fidelity high \
  --prompt "Restyle this exact diagram ... do not add, remove, move or rename anything ..." \
  --out visual.png --size 1536x1024 --quality high
```

- Crop OFF the legend/matrix/notes strip before sending — tiny table text only garbles.
- Preserves zones, boxes, arrows and overall composition; label text degrades as node
  count rises (~40 nodes → decorative pseudo-text). Cover art only at that density.
