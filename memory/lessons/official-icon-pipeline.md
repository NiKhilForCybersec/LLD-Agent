# Use latest official icons via icons/ pipeline — not built-in mxgraph.azure shapes

- **Type:** preference + recipe
- **Source:** user feedback 2026-06-12 "rich collection of icons, new updated latest icons"
- **Status:** active

draw.io's built-in Azure libraries (mxgraph.azure, mscae) are years stale. The repo now
has an icon pipeline:

1. `icons/fetch_icons.py` — pulls current official Azure SVGs from maskati/azure-icons
   (a daily mirror of the live Azure portal set — has DCE/DCR/Sentinel/LAW icons no
   classic set has). Add new keys to the ICONS dict as needs grow.
2. `icons/build_styles.py` — compiles to `icon_styles.py` (generator import) and
   `azure-latest.drawiolib` (File → Open Library in the draw.io UI).
3. Generators: `from icon_styles import ICON_STYLES`; icon nodes are ~64px,
   `verticalLabelPosition=bottom` + `labelBackgroundColor=#ffffff` white label chips.

Conventions: Azure services → official Azure icons; AWS services → built-in
`mxgraph.aws4.resourceIcon` (official style); network gear → cisco shapes; third-party
SaaS (CrowdStrike/Zscaler/ServiceNow/M365) → brand-colored boxes (logo redistribution
is a licensing risk; simple-icons purged MS/vendor marks).

Related: [[icon-recipes-pointer]], [[org-grade-density-required]]
