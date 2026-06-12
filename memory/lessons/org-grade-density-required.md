# LLDs must carry org-grade detail, not just topology

- **Type:** correction
- **Source:** run 2026-06-12-sentinel-custom-logs-01, user feedback "organizational LLDs have details, comprehensive with all needed things"
- **Status:** active

A topologically-correct diagram with generic labels is an HLD, not an LLD. For this
user every LLD must include: hostnames + IPs for on-prem nodes, resource names + region
for cloud resources (e.g. dce-secops-prod-eus), tenant/SPN identifiers, subscription +
resource-group context in zone captions, product versions/plans where relevant, and a
full-width **Document Control** table (version/date/author/change/approver). Use
realistic placeholder values and tell the user to substitute real ones. Gate 3 of the
audit pipeline now enforces this.

Also: the AI-generated visual is cover art only — it can never carry this density;
never present it as the LLD. The .drawio/PDF is the deliverable.

Related: [[visual-style-diagram-not-isometric]], [[zone-headers-use-swimlane]]
