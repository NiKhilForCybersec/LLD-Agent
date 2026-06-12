# LLD Network Diagram — Lessons Learned & Playbook

A reusable cheat-sheet for building **enterprise security / SIEM hybrid LLD** diagrams
(`.drawio` → PNG/SVG/PDF) with the drawio-skill. Built from the Splunk Cloud Hybrid LLD
and the earlier Google SecOps LLD. Next time: follow this, don't re-derive it.

Reference files to copy from:
- `splunk-cloud-hybrid-lld.drawio` — hub-and-spoke (central SIEM)
- `google-secops-hybrid-lld.drawio` — linear left-to-right zones

---

## 0. The fast workflow (Windows)

The draw.io CLI lives at `C:\Program Files\draw.io\draw.io.exe`. `--version` prints nothing
and exports spew benign `disk_cache / Gpu Cache` errors — **ignore them, the file is still written.**
Pipe stderr away with `2>$null | Out-Null`.

```powershell
$d  = "C:\Program Files\draw.io\draw.io.exe"
$b  = "<path>\diagram"   # no extension

# 1. validate structure (0 errors required; overlap warnings are expected — see §6)
python "<skill>\scripts\validate.py" "$b.drawio"

# 2. preview PNG — NO -e, cap width <2576 for vision self-check
& $d -x -f png --width 2400 -b 20 -o "$b.png" "$b.drawio" 2>$null | Out-Null

# 3. final exports — WITH -e (editable), then repair the PNG (draw.io truncates IEND)
& $d -x -f png -e -s 2 -b 20 -o "$b.drawio.png" "$b.drawio" 2>$null | Out-Null
& $d -x -f svg -e -b 20 -o "$b.svg"        "$b.drawio" 2>$null | Out-Null
& $d -x -f pdf -e -b 20 -o "$b.pdf"        "$b.drawio" 2>$null | Out-Null
python "<skill>\scripts\repair_png.py" "$b.drawio.png"
```

**Self-check without re-rendering the whole 2400px image:** crop regions with .NET
`System.Drawing` and Read just those crops. This is the single biggest time-saver —
full-canvas thumbnails are too small to spot label overlaps.

```powershell
Add-Type -AssemblyName System.Drawing
$src=[System.Drawing.Image]::FromFile("$b.png"); $W=$src.Width; $H=$src.Height
$rect=New-Object System.Drawing.Rectangle([int]($W*0.36),0,[int]($W*0.5),[int]($H*0.55))
$bmp=New-Object System.Drawing.Bitmap($rect.Width,$rect.Height)
$g=[System.Drawing.Graphics]::FromImage($bmp)
$g.DrawImage($src,(New-Object System.Drawing.Rectangle(0,0,$rect.Width,$rect.Height)),$rect,[System.Drawing.GraphicsUnit]::Pixel)
$bmp.Save("$b._crop.png",[System.Drawing.Imaging.ImageFormat]::Png); $g.Dispose();$bmp.Dispose();$src.Dispose()
```
Delete `_crop*.png` before finishing.

---

## 1. Layout strategy — pick ONE up front

| Pattern | When | How |
|---|---|---|
| **Hub-and-spoke** | One platform is "central" (managed SIEM, central cloud) | Put the hub dead-center, ring the other zones around it, route every source INTO the hub. |
| **Linear zones** | Sequential pipeline (sources → SIEM → ITSM) | 4 side-by-side swimlane columns, left→right. |

Decide the canvas as a grid **before** writing any XML. For a dense hub diagram I used
**2600 × 1740**, title band on top, zones in the middle ring, and a bottom strip
(Legend | Port table | Notes). Leave **60–80px routing corridors** between zones — never
let a zone touch the next one; edges live in those gaps.

Hub-and-spoke placement that worked:
- Center: the SIEM platform (visually dominant, thick `strokeWidth=4` purple border)
- Top-left / bottom-left: the two on-prem source zones
- A WAN/Internet **cloud** sits in the corridor between the left zones and the hub
- Bottom-right: cloud/SaaS sources
- Right: SOAR / ITSM / analyst & admin access
- Bottom: Legend, Port/Protocol table, Notes (full width, three columns)

---

## 2. Zone scaffold (copy-paste)

**Use a rounded `swimlane` per zone — NOT a background rect + separate header bar.**
A square-cornered header bar laid over a `rounded=1` background pokes out of the corner
radius (user-flagged defect, 2026-06-12). The swimlane's built-in title band follows the
rounded outline. Edges attach to component cells, never to the zone, so `pointerEvents=0`
keeps the zone from stealing connections; children stay `parent="1"` with absolute coords.

```xml
<mxCell id="z1" value="Branch / On-Prem Sources  (10.20.0.0/16)"
  style="swimlane;rounded=1;html=1;startSize=28;fillColor=#57A64A;swimlaneFillColor=#F1FAF0;strokeColor=#57A64A;strokeWidth=3;fontColor=#ffffff;fontSize=12;fontStyle=1;pointerEvents=0;"
  vertex="1" parent="1">
  <mxGeometry x="40" y="90" width="720" height="590" as="geometry" />
</mxCell>
```
(`fillColor` = title band color, `swimlaneFillColor` = body tint.)

Legacy two-piece variant (avoid for new diagrams):

```xml
<!-- background -->
<mxCell id="3" value="" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#F1FAF0;strokeColor=#57A64A;strokeWidth=3;verticalAlign=top;pointerEvents=0;" vertex="1" parent="1">
  <mxGeometry x="40" y="90" width="720" height="590" as="geometry" />
</mxCell>
<!-- header bar (same x/y/width, height ~28) -->
<mxCell id="4" value="Branch / On-Prem Sources  (10.20.0.0/16)" style="text;html=1;strokeColor=none;fillColor=#57A64A;align=center;verticalAlign=middle;fontColor=#ffffff;fontSize=12;fontStyle=1;pointerEvents=0;" vertex="1" parent="1">
  <mxGeometry x="40" y="90" width="720" height="28" as="geometry" />
</mxCell>
<!-- caption strip pinned to the bottom of the zone -->
<mxCell id="32" value="Local Collection &amp; Forwarding – Branch Site" style="text;html=1;strokeColor=#57A64A;fillColor=#D5E8D4;align=center;verticalAlign=middle;fontSize=10;fontStyle=1;rounded=1;" vertex="1" parent="1">
  <mxGeometry x="55" y="650" width="690" height="22" as="geometry" />
</mxCell>
```

**Zone border palette** (fill is a 5%-tint of the border):

| Zone meaning | border | fill |
|---|---|---|
| On-prem / branch (green) | `#57A64A` | `#F1FAF0` |
| HQ / data center (blue) | `#2E6DB4` | `#EEF4FB` |
| Central SIEM (purple, dominant) | `#7030A0` | `#F7F1FB` |
| SOAR / ITSM / access (teal) | `#2E7D7B` | `#EAF5F4` |
| Cloud / SaaS (orange) | `#E18A00` | `#FFF7EC` |
| Title band | fill `#4B2A6A`, white text, fontSize 18 |

---

## 3. Icon recipes that render (no blank boxes)

Always run `python <skill>\scripts\shapesearch.py "<keywords>"` for vendor shapes — a wrong
`mxgraph.*` name renders as an empty box. These are verified-good:

| Component | style fragment |
|---|---|
| Router | `shape=mxgraph.cisco.routers.router;fillColor=#036897;strokeColor=#ffffff;` |
| Switch | `shape=mxgraph.cisco.switches.workgroup_switch;` |
| Wireless AP | `shape=mxgraph.cisco.wireless.wireless_access_point;` |
| Firewall (Palo Alto) | `shape=mxgraph.cisco.security.firewall;fillColor=#FA582D;` |
| Firewall (Check Point) | `shape=mxgraph.cisco.security.firewall;fillColor=#E2231A;` |
| Windows / AD server | `shape=mxgraph.office.servers.windows_server;fillColor=#505050;strokeColor=none;` |
| Linux server | `shape=mxgraph.veeam2.linux_server;fillColor=#005F4B;strokeColor=none;` |
| DHCP server | `shape=mxgraph.citrix.dhcp_server;` |
| DNS server | `shape=mxgraph.citrix.dns_server;` |
| PC / endpoint | `shape=mxgraph.cisco.computers_and_peripherals.pc;fillColor=#036897;` |
| Laptop (analyst) | `shape=mxgraph.cisco.computers_and_peripherals.laptop;fillColor=#036897;` |
| Database | `shape=cylinder3;fillColor=#DAE8FC;strokeColor=#6C8EBF;` |
| Indexer / storage | `shape=cylinder3;fillColor=#EAF3E2;strokeColor=#65A637;` |
| Syslog / log collector | `shape=mxgraph.cisco_safe.compositeIcon;bgIcon=mxgraph.cisco_safe.architecture.generic_appliance;resIcon=mxgraph.cisco_safe.architecture.log_collector;` |
| WAN / Internet cloud | `shape=cloud;` (built-in, always works) |

Icon wrapper boilerplate: `sketch=0;html=1;verticalLabelPosition=bottom;verticalAlign=top;align=center;outlineConnect=0;`
Icons are ~50–70px; the **label sits below** (`verticalLabelPosition=bottom`), so keep labels
short or they collide with the neighbor's label.

Things without a clean icon (forwarders, XDR connectors, SaaS brands, ESXi) → just use a
**rounded box** in the vendor's brand color with white bold text. Brand fills used:
Splunk `#65A637` / heavy `#4F8A28`, ServiceNow `#62D84E`, Azure `#0078D4`, O365 `#D83B01`,
CrowdStrike `#E01B22`, AWS `#FF9900` (dark `#232F3E` text), Zscaler `#0C6CB4`, Proofpoint `#0067B9`.

---

## 4. Edges — the color code + the routing rules

**Traffic-type color convention** (keep consistent across the whole diagram, mirror it in the Legend):

| Meaning | stroke / font |
|---|---|
| Syslog / logs (UDP 514, TCP 6514) | `#E8820C` / `#B25E00` |
| Splunk forwarding / agent (TCP 9997) | `#1F6FC4` |
| API / management / secure ingest (HTTPS 443) | `#7030A0` |
| Automation / SOAR / ITSM flow | `#2E8B2E` / `#207320` |
| Internal/structural (within a platform) | `#888888`, often `dashed=1` |

Base edge style (always include the routing keywords + a white label backing):
```
edgeStyle=orthogonalEdgeStyle;rounded=1;orthogonalLoop=1;jettySize=auto;html=1;
endArrow=block;endFill=1;strokeWidth=2;fontSize=9;labelBackgroundColor=#ffffff;
```
Every edge cell **must** have the expanded geometry child or it won't render:
`<mxGeometry relative="1" as="geometry" />` (add `<Array as="points">` inside for waypoints).

Routing rules that saved the diagram:
- **Pin `exitX/exitY` + `entryX/entryY`** on every edge once a node has 2+ connections —
  spread them across the perimeter (e.g. three arrows into one side → entryX 0.25/0.5/0.75).
- **Never let a sub-source's arrow pass through a peer box.** This was the #1 bug: two columns
  of SaaS sources meant column-1 arrows crossed column-2 boxes and dumped labels on them.
  **Fix = sources on the LEFT and RIGHT, collectors CENTERED**, arrows point inward. No crossings.
- **Route long cross-zone arrows through the corridors** with explicit waypoints, not through
  zone interiors. E.g. WAN→hub and forwarder→WAN ran up a vertical corridor at a fixed x just
  outside the zone edge.
- **Don't stack converging arrows on one box edge.** The MS SQL→Heavy-Forwarder (TCP 1433) arrow
  originally ran straight down THROUGH the Universal-Forwarder box; rerouting it down a side
  corridor (exit right → waypoints at x+offset → enter target right side) cleared it.
- Funnel many SaaS sources into 1–2 "collector" boxes (Add-on / HEC), then **2 bold arrows**
  from collectors into the hub. Cleaner than 8 arrows into the hub, and architecturally honest.

---

## 5. Bottom strip — Legend / Port table / Notes

- **Legend & tables = `swimlane` containers** (`startSize=30`) with the title as the swimlane
  value. Children use `parent=<swimlaneId>` and **relative coordinates** (origin at the
  swimlane's top-left, below the 30px title).
- **Legend rows** = a tiny colored rounded-rect (`width=70 height=10`) as the line sample +
  a left-aligned `text` cell beside it. One row per traffic color.
- **Port/Protocol table** = build it as a grid of `text` cells (2 columns: port | description),
  shaded header row (`fillColor=#EEEEEE`), tinted port-cell per traffic color. Don't fight with
  HTML `<table>` in a label — discrete cells are reliable and easy to edit.
- **Notes** = a single `text` cell whose `value` is an **HTML `<ul><li>` list** (escape it:
  `&lt;ul&gt;&lt;li&gt;…&lt;/li&gt;&lt;/ul&gt;`), `align=left;verticalAlign=top`. Cleaner than
  a dozen `&#xa;` line breaks.

---

## 6. Gotchas / don't-waste-time-again

- `validate.py` reports a **warning for every zone-background ↔ child overlap** — that's
  expected and harmless (the bg is a `pointerEvents=0` rect, children sit on top with `parent=1`).
  Only **`0 error(s)`** matters.
- Preview PNG must be exported **without `-e`** — `-e` PNGs have a truncated IEND chunk that the
  vision API rejects with 400. Final PNG keeps `-e`, then run `repair_png.py`.
- `--width` and `-s` are mutually exclusive; use `--width 2400` for preview (under the 2576px
  vision ceiling), `-s 2` for the final.
- XML escaping: `&` → `&amp;`, line break in a label → `&#xa;`, never `--` inside an XML comment.
- Snap all x/y/w/h to multiples of 10; group related nodes in bands; center children under parents.
- The IDE may auto-create a `.$name.drawio.dtmp` lock/temp file while the file is open — ignore it.

---

## 7. Component → connection checklist (security/SIEM LLD)

So nothing gets orphaned (every listed component had ≥1 edge):
- Network devices / firewalls / DNS / Linux / ESXi → **Syslog** collector (orange)
- Windows / AD / DHCP / endpoints → **Universal Forwarder** (blue; WinRM 5985/5986 or TCP 9997)
- DB → **DB Connect / Heavy Forwarder** (TCP 1433 / JDBC TLS)
- Collectors + UFs → **Heavy Forwarder** → **WAN** → **central SIEM** (TCP 9997 / HTTPS 443)
- SaaS/Cloud → **Add-on / Data Manager / HEC** → central SIEM (HTTPS 443 / API)
- SIEM correlation → **Notable events** → **SOAR** → **ServiceNow** → **Analyst** (green chain)
- Analyst & Admin workstations → SIEM UI / Admin console (HTTPS 443)

If a component in the brief has no stated connection (e.g. "Core Network Devices"), give it the
obvious one (→ Syslog collector) rather than leaving it dangling.
