#!/usr/bin/env python3
"""Generate the Contoso Financial enterprise Sentinel LLD (.drawio). v1.1 post-adversarial."""

import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'icons'))
from icon_styles import ICON_STYLES

def az(key, fs=9, bold=True):
    st = ICON_STYLES[key]
    return st + (f'fontSize={fs};fontStyle=1;' if bold else f'fontSize={fs};')

cells = []

def v(cid, value, style, x, y, w, h, parent="1"):
    cells.append(
        f'        <mxCell id="{cid}" value="{value}" style="{style}" vertex="1" parent="{parent}">\n'
        f'          <mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry" />\n'
        f'        </mxCell>')

def e(cid, value, color, src, tgt, exit=None, entry=None, pts=None,
      width=2, dashed=False, font=None, lblx=None):
    st = ('edgeStyle=orthogonalEdgeStyle;rounded=1;orthogonalLoop=1;jettySize=auto;html=1;'
          f'endArrow=block;endFill=1;strokeWidth={width};fontSize=9;'
          f'labelBackgroundColor=#ffffff;strokeColor={color};fontColor={font or color};')
    if dashed: st += 'dashed=1;'
    if exit:  st += f'exitX={exit[0]};exitY={exit[1]};exitDx=0;exitDy=0;'
    if entry: st += f'entryX={entry[0]};entryY={entry[1]};entryDx=0;entryDy=0;'
    lx = f' x="{lblx}"' if lblx is not None else ''
    wp = ''
    if pts:
        wp = '<Array as="points">' + ''.join(f'<mxPoint x="{px}" y="{py}" />' for px, py in pts) + '</Array>'
    geo = f'<mxGeometry relative="1"{lx} as="geometry">{wp}</mxGeometry>'
    cells.append(
        f'        <mxCell id="{cid}" value="{value}" style="{st}" edge="1" parent="1" '
        f'source="{src}" target="{tgt}">\n          {geo}\n        </mxCell>')

ORANGE, ORANGE_F = '#E8820C', '#B25E00'
BLUE  = '#1F6FC4'
PURP  = '#7030A0'
GREEN, GREEN_F = '#2E8B2E', '#207320'
GRAY  = '#888888'
ICON   = 'sketch=0;html=1;verticalLabelPosition=bottom;verticalAlign=top;align=center;outlineConnect=0;'
ICONT  = 'sketch=0;html=1;verticalLabelPosition=top;verticalAlign=bottom;align=center;outlineConnect=0;'
def box(fill, stroke, fc='#ffffff', fs=10):
    return (f'rounded=1;whiteSpace=wrap;html=1;fillColor={fill};strokeColor={stroke};'
            f'fontColor={fc};fontSize={fs};fontStyle=1;')
def zone(border, fill, sw=3):
    return ('swimlane;rounded=1;html=1;startSize=28;'
            f'fillColor={border};swimlaneFillColor={fill};strokeColor={border};'
            f'strokeWidth={sw};fontColor=#ffffff;fontSize=12;fontStyle=1;pointerEvents=0;')
CAP = lambda b,f: (f'text;html=1;strokeColor={b};fillColor={f};align=center;'
                   'verticalAlign=middle;fontSize=10;fontStyle=1;rounded=1;')

# ---------- title ----------
v('title', 'Contoso Financial — Enterprise Log Collection &amp; Detection Platform (Microsoft Sentinel) — Low-Level Design  |  v1.1  |  2026-06-12  |  Draft — Internal',
  'text;html=1;strokeColor=none;fillColor=#4B2A6A;align=center;verticalAlign=middle;fontColor=#ffffff;fontSize=18;fontStyle=1;',
  40, 20, 2560, 50)

# ---------- Zone 1: Branch sites ----------
v('z1', 'Branch Sites ×120 — template BR-nnn  (10.32.0.0/14)', zone('#57A64A', '#F1FAF0'), 40, 90, 620, 530)
v('z1c', 'Site template — local collection, 48 h spool, MPLS forward', CAP('#57A64A','#D5E8D4'), 55, 580, 590, 22)
v('b1', 'br-rtr-01&#xa;10.32.n.1', ICONT+'shape=mxgraph.cisco.routers.router;fillColor=#036897;strokeColor=#ffffff;fontSize=9;', 100, 180, 60, 60)
v('b2', 'br-sw-0[1-4]&#xa;Cat9200', ICONT+'shape=mxgraph.cisco.switches.workgroup_switch;fillColor=#036897;strokeColor=#ffffff;fontSize=9;', 240, 180, 60, 60)
v('b3', 'br-fw-01&#xa;PA-440', ICONT+'shape=mxgraph.cisco.security.firewall;fillColor=#FA582D;strokeColor=#ffffff;fontSize=9;', 380, 180, 60, 60)
v('b4', 'POS / Win11 — AMA client&#xa;installer · 10.32.n.0/24', ICONT+'shape=mxgraph.cisco.computers_and_peripherals.pc;fillColor=#036897;strokeColor=#ffffff;fontSize=9;', 515, 185, 50, 50)
v('b5', 'br-syslog-01 · rsyslog&#xa;48 h local spool · TLS forward&#xa;multi-target failover', box('#2E6DB4','#1A4E8A'), 120, 420, 280, 80)
e('eb1', '1. syslog&#xa;UDP 514 / TCP 6514', ORANGE, 'b1','b5', (0.5,1),(0.25,0), [(130,370),(190,370)], font=ORANGE_F, lblx=-0.5)
e('eb2', '', ORANGE, 'b2','b5', (0.5,1),(0.5,0), font=ORANGE_F)
e('eb3', '', ORANGE, 'b3','b5', (0.5,1),(0.75,0), [(410,385),(330,385)], font=ORANGE_F)

v('mpls', 'MPLS WAN', 'shape=cloud;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#666666;fontSize=9;', 45, 630, 110, 60)
e('eb5', '2. fwd syslog&#xa;TCP 6514 TLS', ORANGE, 'b5','mpls', (0.25,1),(0.5,0), [(190,565),(100,565)], font=ORANGE_F)

# ---------- Zone 2: HQ DC ----------
v('z2', 'HQ Data Center — Site HQ-DC1  (10.16.0.0/12)', zone('#2E6DB4', '#EEF4FB'), 40, 700, 620, 660)
v('z2c', 'Server estate (Azure Arc-enabled), DMZ, HA collectors, controlled egress', CAP('#2E6DB4','#DAE8FC'), 55, 1325, 590, 22)
v('h1', 'dc0[1-4] AD DS&#xa;10.16.1.10-13 · Arc + AMA', ICONT+'shape=mxgraph.office.servers.windows_server;fillColor=#505050;strokeColor=none;fontSize=9;', 170, 790, 60, 60)
v('h2', 'win-app ×60&#xa;Arc + AMA · Sec+Sys', ICONT+'shape=mxgraph.office.servers.windows_server;fillColor=#2E6DB4;strokeColor=none;fontSize=9;', 290, 790, 60, 60)
v('h3', 'rhel ×40&#xa;rsyslog · auth+audit', ICONT+'shape=mxgraph.veeam2.linux_server;fillColor=#005F4B;strokeColor=none;fontSize=9;', 410, 790, 60, 60)
v('h4', 'sql-prod AG&#xa;audit · Arc+AMA', 'shape=cylinder3;whiteSpace=wrap;html=1;fillColor=#DAE8FC;strokeColor=#6C8EBF;fontSize=9;', 510, 790, 110, 60)
v('h5', 'ESXi ×24 / vcsa-01&#xa;syslog', box('#f5f5f5','#666666','#333333',9), 60, 900, 130, 50)
v('h7', 'sentinel-cef-0[1-2] (HA)&#xa;Arc + AMA-CEF · 10.16.5.21-22&#xa;keepalived VIP 10.16.5.20', box('#2E6DB4','#1A4E8A'), 100, 1000, 260, 80)
v('h9', 'pfw-edge-0[1-2] HA&#xa;Egress · FQDN allowlist&#xa;10.16.0.1', box('#C0392B','#8E3B38'), 420, 1000, 200, 80)
v('h8', 'Trading App trd-app-0[1-8]&#xa;Logs Ingestion API client&#xa;10.16.40.0/24', box('#2E6DB4','#1A4E8A'), 170, 1180, 220, 70)
v('dmz', 'DMZ  (10.18.0.0/24)', 'swimlane;rounded=1;html=1;startSize=24;fillColor=#E18A00;swimlaneFillColor=#FFF7EC;strokeColor=#E18A00;strokeWidth=2;fontColor=#ffffff;fontSize=10;fontStyle=1;pointerEvents=0;', 430, 1160, 200, 140)
v('waf', 'f5-waf-01&#xa;CEF', box('#E18A00','#B26F00','#ffffff',9), 10, 35, 85, 50, parent='dmz')
v('dfw', 'dmz-fw-01', ICON+'shape=mxgraph.cisco.security.firewall;fillColor=#FA582D;strokeColor=#ffffff;fontSize=8;', 115, 35, 55, 55, parent='dmz')
e('em1', 'TCP 6514', ORANGE, 'mpls','h7', (0.5,1),(0.1,0), [(100,800)], font=ORANGE_F)
e('eh3', '4. syslog UDP 514 / TCP 6514', ORANGE, 'h3','h7', (0.5,1),(0.6,0), [(440,965),(256,965)], font=ORANGE_F)
e('eh5', '', ORANGE, 'h5','h7', (0.5,1),(0.3,0), font=ORANGE_F)
e('ewaf', 'WAF CEF 6514', ORANGE, 'waf','h7', (0,0.5),(1,0.75), [(400,1220),(400,1060)], font=ORANGE_F, lblx=-0.65)
e('eh1', '5. Arc+AMA — TLS 443', BLUE, 'h1','h9', (0.5,1),(0.25,0), [(200,975),(470,975)], lblx=-0.35)
e('eh2', '', BLUE, 'h2','h9', (0.5,1),(0.5,0), [(320,988),(520,988)])
e('eh4', '', BLUE, 'h4','h9', (0.5,1),(0.75,0))
e('eh7', 'AMA fwd&#xa;TLS 443', BLUE, 'h7','h9', (1,0.25),(0,0.25))
e('eh8', '6. Logs Ingestion API&#xa;HTTPS 443', PURP, 'h8','h9', (0.5,0),(0.25,1), [(280,1135),(470,1135)], lblx=-0.55)
v('inet', 'Internet&#xa;TLS 1.2+', 'shape=cloud;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#666666;fontSize=9;verticalLabelPosition=bottom;verticalAlign=top;', 700, 1020, 130, 80)
e('eh9', '7. egress&#xa;TLS 443', PURP, 'h9','inet', (1,0.5),(0,0.5), width=3)
e('eb4', '3. AMA — TLS 443&#xa;(branch endpoints)', BLUE, 'b4','inet', (0.5,1),(0.25,0), [(540,580),(665,580),(665,990),(732,990)], lblx=-0.3)

# ---------- Zone 3: Azure hub ----------
v('z3', 'Azure Platform — Tenant: contoso.onmicrosoft.com · Sub: SEC-PROD-001 · East US (paired: West US)', zone('#7030A0', '#F7F1FB', 4), 880, 390, 940, 860)
v('z3c', 'RG: rg-secops-prod (ARM resources) — Entra ID &amp; Azure DevOps are tenant-level services', CAP('#7030A0','#E1D5E7'), 895, 1210, 910, 22)
v('a1', 'Microsoft Entra ID — Token Endpoint&#xa;Tenant: contoso.onmicrosoft.com&#xa;SPN: spn-logingest-prod', az('entra-id'), 1008, 460, 64, 64)
v('a2', 'Azure Key Vault&#xa;kv-secops-prod&#xa;SPN secrets · 90-day rotation', az('key-vault'), 1268, 460, 64, 64)
v('a9', 'Ingestion Health — Azure Monitor&#xa;DCE/DCR error + latency metrics&#xa;no-data watchdog → SOC Teams', az('monitor'), 1578, 460, 64, 64)
v('a3', 'Data Collection Endpoint&#xa;dce-secops-prod-eus&#xa;East US · AMPLS-ready', az('dce'), 998, 640, 64, 64)
v('a4', 'DCRs: dcr-win / dcr-syslog / dcr-custom&#xa;transformKql → normalized schemas&#xa;drop debug noise (−18% GB)', az('dcr'), 1278, 640, 64, 64)
v('a6', 'Log Analytics Workspace law-secops-prod · East US&#xa;1.2 TB/day · 90 d hot / 2 y archive&#xa;AppLogs_CL · CommonSecurityLog · SecurityEvent · Syslog', az('log-analytics'), 1064, 800, 72, 72)
v('a7', 'Microsoft Sentinel&#xa;220 analytics rules · NRT · UEBA&#xa;TI · Hunting · MITRE ATT&amp;CK', az('sentinel', fs=11), 1516, 780, 88, 88)
v('a5', 'Sentinel Native Data Connectors&#xa;M365 · Entra ID · Defender XDR · CrowdStrike FDR · Zscaler · AWS S3/SQS', box('#7030A0','#4B2A6A'), 920, 1080, 560, 90)
v('a8', 'Azure DevOps&#xa;Sentinel content CI/CD&#xa;detection rules-as-code', az('devops'), 1628, 1080, 64, 64)
e('ei1', '9. Arc/AMA/API ingest&#xa;TLS 443 · ≈1.0 TB/day', PURP, 'inet','a3', (1,0.5),(0,0.5), [(855,680)], width=3)
e('ei2', '8. OAuth2 token&#xa;(client credentials)', PURP, 'inet','a1', (0.5,0),(0,0.5), [(765,500)])
e('ei3', '8a. fetch SPN secret', PURP, 'inet','a2', (0.75,0),(0.5,0), [(797,435),(1300,435)], dashed=True)
e('ea34', '10. route by stream', GRAY, 'a3','a4', (1,0.5),(0,0.5), font='#555555', dashed=True, lblx=0.2)
e('ea46', 'transform + ingest', GRAY, 'a4','a6', (0.5,1),(0.5,0), [(1310,760),(1100,760)], font='#555555', dashed=True)
e('ea56', 'normalized ingest', GRAY, 'a5','a6', (0.32,0),(0.5,1), font='#555555', dashed=True)
e('ea67', '12. KQL analytics', GREEN, 'a6','a7', (1,0.5),(0,0.5), font=GREEN_F)
e('ea87', 'deploy content (CI/CD)', GREEN, 'a8','a7', (0.5,0),(1,0.9), font=GREEN_F, dashed=True)
e('ea94', 'DCR/DCE metrics', GRAY, 'a4','a9', (0.5,0),(0.5,1), [(1310,600),(1610,600)], font='#555555', dashed=True)

# ---------- Zone 4: SaaS & multi-cloud ----------
v('z4', 'SaaS &amp; Multi-Cloud Log Sources (API pull / native connectors)', zone('#E18A00', '#FFF7EC'), 880, 1330, 940, 330)
v('z4c', 'Outbound API collection — no inbound exposure', CAP('#E18A00','#FFE6CC'), 895, 1620, 910, 22)
v('s1', 'Microsoft 365&#xa;Unified Audit', box('#D83B01','#A32D01'), 910, 1400, 170, 70)
v('s2', 'Entra ID logs&#xa;SignIn / Audit', box('#0078D4','#005A9E'), 1100, 1400, 170, 70)
v('s3', 'Defender XDR&#xa;alerts / incidents', box('#0078D4','#005A9E'), 1290, 1400, 170, 70)
v('s4', 'CrowdStrike&#xa;Falcon FDR', box('#E01B22','#A31318'), 1480, 1400, 160, 70)
v('s5', 'Zscaler ZIA&#xa;NSS cloud feed', box('#0C6CB4','#085081'), 1660, 1400, 140, 70)
v('s6a', 'CloudTrail', 'sketch=0;outlineConnect=0;fontColor=#232F3E;gradientColor=none;fillColor=#E7157B;strokeColor=#ffffff;dashed=0;verticalLabelPosition=bottom;verticalAlign=top;align=center;html=1;fontSize=8;aspect=fixed;shape=mxgraph.aws4.resourceIcon;resIcon=mxgraph.aws4.cloudtrail;', 1240, 1505, 44, 44)
v('s6b', 'GuardDuty', 'sketch=0;outlineConnect=0;fontColor=#232F3E;gradientColor=none;fillColor=#DD344C;strokeColor=#ffffff;dashed=0;verticalLabelPosition=bottom;verticalAlign=top;align=center;html=1;fontSize=8;aspect=fixed;shape=mxgraph.aws4.resourceIcon;resIcon=mxgraph.aws4.guardduty;', 1318, 1505, 44, 44)
v('s6c', 'S3 + SQS', 'sketch=0;outlineConnect=0;fontColor=#232F3E;gradientColor=none;fillColor=#7AA116;strokeColor=#ffffff;dashed=0;verticalLabelPosition=bottom;verticalAlign=top;align=center;html=1;fontSize=8;aspect=fixed;shape=mxgraph.aws4.resourceIcon;resIcon=mxgraph.aws4.s3;', 1396, 1505, 44, 44)
v('s6', 'AWS prod accounts ×12 — org acct 1122334455 · us-east-1', 'text;html=1;align=center;verticalAlign=middle;fontSize=9;fontStyle=1;fontColor=#7A4F01;', 1150, 1582, 380, 18)
e('es1', '11. API pull — HTTPS 443', PURP, 's1','a5', (0.5,0),(0.1,1), lblx=-0.15)
e('es2', '', PURP, 's2','a5', (0.5,0),(0.3,1), [(1185,1310),(1088,1310)])
e('es3', '', PURP, 's3','a5', (0.5,0),(0.5,1), [(1375,1295),(1200,1295)])
e('es4', '', PURP, 's4','a5', (0.5,0),(0.7,1), [(1560,1280),(1312,1280)])
e('es5', '', PURP, 's5','a5', (0.5,0),(0.85,1), [(1730,1265),(1396,1265)])
e('es6', 'S3/SQS poll — HTTPS 443', PURP, 's6','a5', (0,0.5),(0,0.5), [(900,1560),(900,1125)], lblx=-0.6)

# ---------- Zone 5: SOC & ITSM ----------
v('z5', 'Global SOC &amp; ITSM — Follow-the-sun (SGP / LON / NYC)', zone('#2E7D7B', '#EAF5F4'), 1880, 390, 720, 860)
v('z5c', 'Response, automation, ticketing, threat intel', CAP('#2E7D7B','#D5E8E6'), 1895, 1210, 690, 22)
v('o1', 'Sentinel Automation — Logic Apps&#xa;45 playbooks · Managed Identity&#xa;pb-enrich · pb-contain-host · pb-notify', box('#2E7D7B','#1F5755'), 1940, 480, 280, 80)
v('o2', 'ServiceNow SIR&#xa;contoso.service-now.com&#xa;bi-directional sync', box('#62D84E','#3F8F33','#1A3315'), 2300, 480, 240, 80)
v('o3', 'MISP TI Platform&#xa;ti-misp-01 · feeds: FS-ISAC, OSINT&#xa;push via Upload Indicators API (SPN)', box('#2E7D7B','#1F5755'), 1940, 700, 260, 80)
v('o4', 'SOC T1/T2/T3 ×24&#xa;PAW · VLAN 60', ICON+'shape=mxgraph.cisco.computers_and_peripherals.laptop;fillColor=#036897;strokeColor=#ffffff;fontSize=9;', 2150, 950, 70, 50)
e('eo1', '13. incidents → automation rules', GREEN, 'a7','o1', (1,0.5),(0,0.5), [(1848,850),(1848,520)], font=GREEN_F)
e('eo2', '14. create / update INC&#xa;REST 443', GREEN, 'o1','o2', (1,0.5),(0,0.5), font=GREEN_F)
e('eo3', '15. TI push — Upload&#xa;Indicators API 443', PURP, 'o3','a7', (0,0.5),(1,0.75), [(1832,740),(1832,880)])
e('eo4', 'assignment / notify', GREEN, 'o2','o4', (0.5,1),(1,0.5), [(2420,975)], font=GREEN_F, dashed=True)
e('eo5', '16. Defender portal&#xa;security.microsoft.com · 443', PURP, 'o4','a7', (0,0.5),(1,0.25), [(1864,975),(1864,820)])

# ---------- Legend ----------
v('leg', 'Legend', 'swimlane;startSize=30;html=1;fillColor=#FFFFFF;strokeColor=#666666;fontSize=12;fontStyle=1;', 40, 1740, 560, 300)
LROW = [('#E8820C', 0, 'Syslog / CEF (UDP 514, TCP 6514)'),
        ('#1F6FC4', 0, 'Agent — Azure Arc + Azure Monitor Agent (TLS 443)'),
        ('#7030A0', 0, 'API / secure ingest / portal (HTTPS 443)'),
        ('#2E8B2E', 0, 'Detection / incident / automation / ITSM'),
        ('#888888', 1, 'Azure-internal managed data plane (dashed grey)'),
        ('#2E8B2E', 1, 'Async / secondary — secret fetch, CI/CD, sync (dashed)'),
        ('#888888', 0, 'Local / structural')]
for i,(col,dash,txt) in enumerate(LROW):
    y = 42+i*36
    st = f'rounded=1;html=1;fillColor={"none" if dash else col};strokeColor={col if dash else "none"};' + ('strokeWidth=2;dashed=1;' if dash else '')
    v(f'leg{i}s','',st,20,y+5,70,10,parent='leg')
    v(f'leg{i}t',txt,'text;html=1;align=left;verticalAlign=middle;fontSize=10;',110,y,430,20,parent='leg')

# ---------- Port / Protocol matrix ----------
v('pt', 'Port / Protocol Matrix', 'swimlane;startSize=30;html=1;fillColor=#FFFFFF;strokeColor=#666666;fontSize=12;fontStyle=1;', 640, 1740, 1180, 300)
COLS=[(10,170),(190,170),(370,420),(800,370)]
HDR=['Flow','Protocol / Port','Path','Purpose']
for j,(hx,hw) in enumerate(COLS):
    v(f'pth{j}',HDR[j],'text;html=1;align=center;verticalAlign=middle;fontSize=10;fontStyle=1;fillColor=#EEEEEE;strokeColor=#CCCCCC;',hx,40,hw,22,parent='pt')
ROWS=[
 ('1, 4 — Site syslog','UDP 514 / TCP 6514','devices → br-syslog / sentinel-cef collectors','local log collection'),
 ('2 — Branch forward','TCP 6514 (TLS, MPLS)','br-syslog-01 → sentinel-cef VIP 10.16.5.20','centralize branch syslog'),
 ('3, 5, 7, 9 — Agent path','HTTPS / TCP 443','Arc+AMA → handler.control · {dce}.ingest · ods.opinsights','agent control + telemetry'),
 ('6 — Custom app','HTTPS / TCP 443','trd-app → {dce}.ingest.monitor.azure.com','Logs Ingestion API POST'),
 ('8 / 8a — Identity','HTTPS / TCP 443','trd-app → login.microsoftonline.com · {vault}.vault.azure.net','SPN token + secret'),
 ('11 — SaaS / AWS pull','HTTPS / TCP 443','Azure → vendor APIs · S3+SQS (cross-acct IAM role)','native connector polling'),
 ('14 — ITSM sync','HTTPS / TCP 443 (REST)','Logic Apps ↔ contoso.service-now.com','incident lifecycle sync'),
 ('15 — Threat intel','HTTPS / TCP 443','ti-misp-01 → Sentinel Upload Indicators API (SPN)','IOC push'),
 ('16 — Analyst access','HTTPS / TCP 443','PAW VLAN 60 → security.microsoft.com (CA + PIM)','triage, hunting, admin'),
 ('10, 12–13 — Internal','Azure backbone (n/a)','DCE → DCR → LAW → Sentinel → Incidents','managed data/control plane'),
]
for i,row in enumerate(ROWS):
    y=62+i*22
    for j,(hx,hw) in enumerate(COLS):
        fill=';fillColor=#F7F1FB' if j==0 else ''
        v(f'ptr{i}_{j}',row[j],f'text;html=1;align=left;verticalAlign=middle;fontSize=9;strokeColor=#CCCCCC;spacingLeft=6{fill};',hx,y,hw,22,parent='pt')

# ---------- Notes ----------
v('nt', 'Implementation Notes', 'swimlane;startSize=30;html=1;fillColor=#FFFFFF;strokeColor=#666666;fontSize=12;fontStyle=1;', 1860, 1740, 740, 300)
notes=('&lt;ul&gt;'
 '&lt;li&gt;Sizing: ≈1.2 TB/day total (peak 35 k EPS); AWS+SaaS ≈200 GB/day via connectors&lt;/li&gt;'
 '&lt;li&gt;&lt;b&gt;Azure Arc&lt;/b&gt;: all on-prem servers Arc-enabled (Connected Machine agent) — required for AMA + DCR association; Win11 POS uses AMA client installer + Monitored Object (Entra-joined)&lt;/li&gt;'
 '&lt;li&gt;Branch resilience: 48 h rsyslog spool, multi-target failover; HQ CEF pair behind keepalived VIP 10.16.5.20 (health-checked)&lt;/li&gt;'
 '&lt;li&gt;DCR transformKql normalizes + drops debug noise (−18% billable GB); retention 90 d Analytics hot / 2 y archive&lt;/li&gt;'
 '&lt;li&gt;Identity: SPN least-privilege (Monitoring Metrics Publisher on DCRs); secrets in kv-secops-prod (90-day rotation); analysts via CA + PIM, Sentinel Responder&lt;/li&gt;'
 '&lt;li&gt;&lt;b&gt;Portal&lt;/b&gt;: SOC operates in Defender portal (security.microsoft.com) — Sentinel Azure-portal experience retires Jul 2026&lt;/li&gt;'
 '&lt;li&gt;Health: DCE/DCR error+latency alerts; per-table no-data watchdog → SOC Teams channel&lt;/li&gt;'
 '&lt;li&gt;Egress FW allowlist: *.ingest.monitor.azure.com · global.handler.control.monitor.azure.com · {ws}.ods.opinsights.azure.com · login.microsoftonline.com · {vault}.vault.azure.net · management.azure.com · *.his.arc.azure.com · *.guestconfiguration.azure.com&lt;/li&gt;'
 '&lt;li&gt;Roadmap: AMPLS + Private Link on DCE; West US DR workspace. Detection content versioned in Azure DevOps, CI/CD rules-as-code&lt;/li&gt;'
 '&lt;/ul&gt;')
v('nt1', notes, 'text;html=1;align=left;verticalAlign=top;fontSize=9;', 10, 38, 720, 258, parent='nt')

# ---------- Document control ----------
v('dc', 'Document Control', 'swimlane;startSize=26;html=1;fillColor=#FFFFFF;strokeColor=#666666;fontSize=12;fontStyle=1;', 40, 2080, 2560, 110)
DCC=[('Version',10,110),('Date',130,150),('Author',290,360),('Change Summary',660,1540),('Approver',2210,330)]
for name,x,w in DCC:
    v(f'dch_{name.split()[0].lower()}',name,'text;html=1;align=center;verticalAlign=middle;fontSize=10;fontStyle=1;fillColor=#EEEEEE;strokeColor=#CCCCCC;',x,34,w,22,parent='dc')
DCR_ROWS=[
 ('1.0','2026-06-12','LLD-Agent (AI-assisted) / N. Reddy','Initial design — multi-site collection, hybrid ingestion, SaaS/AWS connectors, SOC integration','Pending — Security Architecture Board'),
 ('1.1','2026-06-12','LLD-Agent (AI-assisted) / N. Reddy','Adversarial-review fixes: Azure Arc enablement, full egress allowlist, WAF CEF route, Defender portal, TI push model, keepalived VIP','Pending — Security Architecture Board'),
]
for i,row in enumerate(DCR_ROWS):
    y=56+i*22
    for (name,x,w),val in zip(DCC,row):
        align='center' if w<200 else 'left'
        sp=';spacingLeft=6' if align=='left' else ''
        v(f'dcr{i}_{name.split()[0].lower()}',val,f'text;html=1;align={align};verticalAlign=middle;fontSize=10;strokeColor=#CCCCCC{sp};',x,y,w,22,parent='dc')

xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
 '<mxfile host="drawio" version="26.0.0">\n'
 '  <diagram name="Contoso Sentinel Platform LLD">\n'
 '    <mxGraphModel dx="1600" dy="900" grid="1" gridSize="10" page="0" background="#FFFFFF">\n'
 '      <root>\n'
 '        <mxCell id="0" />\n'
 '        <mxCell id="1" parent="0" />\n'
 + '\n'.join(cells) + '\n'
 '      </root>\n'
 '    </mxGraphModel>\n'
 '  </diagram>\n'
 '</mxfile>\n')
open('contoso-sentinel-platform-lld.drawio','w').write(xml)
print(f'wrote contoso-sentinel-platform-lld.drawio ({len(cells)} cells)')
