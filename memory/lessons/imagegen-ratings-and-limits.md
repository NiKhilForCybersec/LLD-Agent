# AI visuals: rated 3/10 vs draw.io — know the ceiling, pick the technique

- **Type:** correction
- **Source:** run 2026-06-12-contoso-sentinel-platform-01, user rating 3/10
- **Status:** active

User compares every AI visual against the draw.io render — and draw.io wins on
anything dense. Decision tree learned from testing both techniques:

1. **≤ ~15 nodes:** text-to-image in flat-diagram style is acceptable cover art.
2. **Dense LLDs:** use `--ref-image` (gpt-image-1 images/edits, input_fidelity=high,
   feed the zone canvas WITHOUT the bottom tables) — preserves layout/topology, but
   labels become decorative pseudo-text. Present it only as backdrop/cover art, never
   for reading.
3. **The real quality lever is the draw.io output itself** (vector, infinitely sharp):
   invest feedback rounds there — palette, shadows, typography, spacing — not in
   chasing image-model fidelity.

Related: [[imagegen-no-dense-text]], [[visual-style-diagram-not-isometric]]
