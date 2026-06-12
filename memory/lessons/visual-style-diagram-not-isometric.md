# User default: visuals must look like a diagram, not isometric art

- **Type:** preference
- **Source:** run 2026-06-12-sentinel-custom-logs-01, user feedback "openai lld doesnt even look like lld"
- **Status:** active

For this user, the AI leadership visual must resemble a technical architecture
diagram: flat 2D vector, white background, bordered zone panels, labeled boxes,
orthogonal arrows — "polished Microsoft-docs figure" style. Do NOT default to
isometric 3D marketing art. Use the diagram-style prompt saved in
output/sentinel-custom-logs-lld.visual-prompt.txt as the template.

Known limit to state up front: arrow topology in generated images is approximate;
the .drawio export is the precise artifact.

Related: [[imagegen-no-dense-text]]
