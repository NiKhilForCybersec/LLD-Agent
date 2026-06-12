# Always export with -b 20 — zero-border exports clip zone strokes

- **Type:** correction
- **Source:** user feedback 2026-06-12 "left side the pic is cropped"
- **Status:** active

draw.io CLI defaults to border 0: the content bounding box touches the image edge, so
half of every outer zone stroke (strokeWidth 3-4 → 1.5-2px) is cut off — most visible
on the left. Pass `-b 20` on EVERY export (preview, final PNG, SVG, PDF). Verified fix:
leftmost 20px now white. Playbook §0 and CLAUDE.md updated.

Related: [[zone-headers-use-swimlane]]
