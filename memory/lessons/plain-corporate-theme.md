# Default theme: plain corporate — color is semantic, never decorative

- **Type:** preference
- **Source:** user feedback 2026-06-12 "official LLDs will be plain, not too many colors, professionality"
- **Status:** active — OVERRIDES the colorful zone palette in playbook §2

Official LLDs use a monochrome base:
- Canvas white; title: dark text on white + a single 3px navy rule (#1F4E79) underneath.
- Zones: swimlane band #ECECEC, body #FFFFFF, border #8C8C8C (1.5px; hub 2.5px;
  sub-zones 1px), title text #333333. NO colored zone fills.
- Nodes: white boxes, #7F7F7F border, #262626 text. Component identity comes from
  official icons (the only natural color) + typography, not box fills.
- Network icons muted: #595959; firewalls #C0504D.
- Edges — exactly two accents + grays: #404040 solid (local/industrial protocols),
  #1F4E79 solid (anything to cloud: telemetry/API/auth/portal), #548235 (response/
  ITSM), #8C8C8C dashed (passive/internal). Legend mirrors these four.
- Semantic exceptions allowed sparingly (e.g. SIS isolation = red dashed border).

Implementation: zone()/box()/CAP() in the generator return plain styles regardless of
the colors call-sites pass (see build_fabrikam_ot_lld.py after 2026-06-12).

Related: [[org-grade-density-required]], [[official-icon-pipeline]], [[zone-headers-use-swimlane]]
