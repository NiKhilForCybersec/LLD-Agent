# Large LLDs (>25 nodes): generate via Python script, not hand-written XML

- **Type:** recipe
- **Source:** run 2026-06-12-contoso-sentinel-platform-01
- **Status:** active

For complex diagrams, write a generator script (see output/build_contoso_lld.py) with
v()/e() helpers and palette/zone constants instead of hand-writing 150+ mxCells. Wins:
pre-planned routing-corridor lanes as data, one-line fix-and-regenerate during audit
rounds, no escaping mistakes. Keep the script next to the .drawio as the true source.

Hard-won routing rules baked into the helper approach:
- Icon nodes that emit downward edges need labels ON TOP (verticalLabelPosition=top),
  or every vertical lane bisects its own caption.
- Nested fan-in lanes must be ordered: the farther the horizontal run, the higher the
  lane (smaller y), or verticals cross other sources' horizontals.
- Edge labels on shared corridors: set label position offset (mxGeometry x=-0.5)
  toward the source so parallel-edge labels don't merge into one block.

Related: [[zone-headers-use-swimlane]], [[org-grade-density-required]]
