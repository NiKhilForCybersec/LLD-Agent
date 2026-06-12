#!/usr/bin/env python3
"""Maple Trust Financial (Toronto) — Microsoft Sentinel LLD, hybrid Azure + on-prem,
Canada Central with private-only ingestion (ExpressRoute + AMPLS), DR Canada East.
Plain corporate theme. Official Azure icons via icons/icon_styles.py."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'icons'))
from icon_styles import ICON_STYLES

cells = []
def v(cid, value, style, x, y, w, h, parent="1"):
    cells.append(f'        <mxCell id="{cid}" value="{value}" style="{style}" vertex="1" parent="{parent}">\n'
                 f'          <mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry" />\n        </mxCell>')
def e(cid, value, color, src, tgt, exit=None, entry=None, pts=None, width=2, dashed=False, font=None, lblx=None):
    st = ('edgeStyle=orthogonalEdgeStyle;rounded=1;orthogonalLoop=1;jettySize=auto;html=1;'
          f'endArrow=block;endFill=1;strokeWidth={width};fontSize=9;'
          f'labelBackgroundColor=#ffffff;strokeColor={color};fontColor={font or color};')
    if dashed: st += 'dashed=1;'
    if exit:  st += f'exitX={exit[0]};exitY={exit[1]};exitDx=0;exitDy=0;'
    if entry: st += f'entryX={entry[0]};entryY={entry[1]};entryDx=0;entryDy=0;'
    lx = f' x="{lblx}"' if lblx is not None else ''
    wp = '<Array as="points">' + ''.join(f'<mxPoint x="{px}" y="{py}" />' for px,py in pts) + '</Array>' if pts else ''
    cells.append(f'        <mxCell id="{cid}" value="{value}" style="{st}" edge="1" parent="1" source="{src}" target="{tgt}">\n'
                 f'          <mxGeometry relative="1"{lx} as="geometry">{wp}</mxGeometry>\n        </mxCell>')

DARK, NAVY, GRN, GRNF, GRAY = '#404040', '#1F4E79', '#548235', '#3F6428', '#8C8C8C'
ICON = 'sketch=0;html=1;verticalLabelPosition=bottom;verticalAlign=top;align=center;outlineConnect=0;'
def az(key, fs=9, label_top=False):
    st = ICON_STYLES[key] + f'fontSize={fs};fontStyle=1;'
    if label_top:
        st = st.replace('verticalLabelPosition=bottom;verticalAlign=top','verticalLabelPosition=top;verticalAlign=bottom')
    return st
def box(fs=10):
    return f'rounded=1;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#7F7F7F;fontColor=#262626;fontSize={fs};fontStyle=1;'
def zone(sw=1.5, start=28):
    return (f'swimlane;rounded=1;html=1;startSize={start};fillColor=#ECECEC;swimlaneFillColor=#FFFFFF;'
            f'strokeColor=#8C8C8C;strokeWidth={sw};fontColor=#333333;fontSize=12;fontStyle=1;pointerEvents=0;')
CAP = ('text;html=1;strokeColor=#BFBFBF;fillColor=#FAFAFA;align=center;verticalAlign=middle;'
       'fontSize=10;fontStyle=1;rounded=1;fontColor=#595959;')
NIC = 'fillColor=#595959;strokeColor=#ffffff;fontSize=9;'

# ---- title ----
v('title','Maple Trust Financial — Hybrid Security Monitoring Platform (Microsoft Sentinel · Canada Central) — Low-Level Design  |  v1.0  |  2026-06-12  |  Draft — Internal',
  'text;html=1;strokeColor=none;fillColor=#FFFFFF;align=center;verticalAlign=middle;fontColor=#1F1F1F;fontSize=18;fontStyle=1;', 40,20,2600,50)
v('titlerule','', 'fillColor=#1F4E79;strokeColor=none;', 40,72,2600,3)

# ---- Z1 branches ----
v('z1','Branch Offices ×85 — Canada-wide  (10.40.0.0/17 · /24 per site)', zone(), 40,100,620,300)
v('z1c','Thin branches — no local servers; all traffic via SD-WAN to TOR-DC1', CAP, 55,360,590,22)
v('brrtr','sdwan-br-nnn&#xa;VeloCloud 510&#xa;.1 per site', ICON+'shape=mxgraph.cisco.routers.router;'+NIC, 120,170,60,60)
v('brpc','Win11 ×3,800&#xa;Defender for Endpoint&#xa;(XDR cloud telemetry)', ICON+'shape=mxgraph.cisco.computers_and_peripherals.pc;'+NIC, 400,175,50,50)
v('sdwan','SD-WAN / MPLS&#xa;backbone', 'shape=cloud;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#7F7F7F;fontSize=9;verticalLabelPosition=bottom;verticalAlign=top;', 300,440,120,70)
e('eb1','1. netdev syslog&#xa;TCP 6514', DARK,'brrtr','sdwan',(0.5,1),(0.25,0),[(150,300),(330,300)], lblx=-0.25)
e('eb2','2. MDE — TLS 443', NAVY,'brpc','sdwan',(0.5,1),(0.75,0),[(425,300),(390,300)])
e('eb3','2a. central internet breakout&#xa;(MDE / XDR + control plane)', NAVY,'sdwan','inetcp',(0,0.5),(0,0.5),[(25,475),(25,1110)], lblx=-0.35)

# ---- Z2 HQ DC ----
v('z2','HQ Data Center — TOR-DC1, Toronto  (10.16.0.0/16)', zone(), 40,540,620,720)
v('z2c','Server estate (Arc-enabled) · HA collectors · private path to Azure', CAP, 55,1220,590,22)
v('coresw','core-sw-0[1-2]&#xa;Nexus 9k · syslog', ICON+'shape=mxgraph.cisco.switches.workgroup_switch;'+NIC, 90,620,60,60)
v('ad','dc0[1-6] AD DS&#xa;10.16.1.10-15&#xa;Arc + AMA', ICON+'shape=mxgraph.office.servers.windows_server;fillColor=#505050;strokeColor=none;fontSize=9;', 210,620,60,60)
v('win','win-app ×140&#xa;Arc + AMA', ICON+'shape=mxgraph.office.servers.windows_server;fillColor=#595959;strokeColor=none;fontSize=9;', 330,620,60,60)
v('rhel','rhel ×90&#xa;Arc + AMA&#xa;(Syslog DCR)', ICON+'shape=mxgraph.veeam2.linux_server;fillColor=#595959;strokeColor=none;fontSize=9;', 450,620,60,60)
v('sql','sql-prod AG ×6&#xa;audit · Arc+AMA', 'shape=cylinder3;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#7F7F7F;fontColor=#262626;fontSize=9;fontStyle=1;spacingTop=14;', 545,615,100,65)
v('esxi','ESXi ×38 / vcsa-0[1-2]&#xa;syslog', box(9), 90,790,140,50)
v('cef','sentinel-cef-0[1-3] (HA)&#xa;Arc + AMA-CEF · 10.16.5.21-23&#xa;NLB VIP .20 · 7-day buffer (QoS replay)', box(), 120,900,300,80)
v('eredge','er-edge-rtr-0[1-2]&#xa;BGP · 1 Gbps', ICON+'shape=mxgraph.cisco.routers.router;'+NIC, 500,900,60,60)
v('pfw','pfw-core-0[1-2]&#xa;control-plane egress&#xa;(FQDN allowlist)', ICON+'shape=mxgraph.cisco.security.firewall;fillColor=#C0504D;strokeColor=#ffffff;fontSize=9;', 350,1080,60,60)
v('inetcp','Internet&#xa;(control plane only)', 'shape=cloud;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#7F7F7F;fontSize=9;verticalLabelPosition=bottom;verticalAlign=top;', 150,1080,100,60)
e('em0','', DARK,'sdwan','coresw',(0.25,1),(0,0.5),[(330,520),(25,520),(25,650)])
e('eh0','3. syslog TCP 6514 (TLS)&#xa;UDP 514 legacy (exception list)', DARK,'coresw','cef',(0.5,1),(0.1,0), lblx=-0.3)
e('eh1','', NAVY,'rhel','eredge',(0.5,1),(0.9,0),[(480,885),(554,885)])
e('eh2','', DARK,'esxi','cef',(0.5,1),(0.3,0))
e('eh3','4. Arc + AMA — TLS 443&#xa;(private path via ER)', NAVY,'ad','eredge',(0.5,1),(0.3,0),[(240,845),(518,845)], lblx=-0.25)
e('eh4','', NAVY,'win','eredge',(0.5,1),(0.5,0),[(360,858),(530,858)])
e('eh5','', NAVY,'sql','eredge',(0.5,1),(0.7,0),[(595,872),(542,872)])
e('eh6','5. CEF fwd — AMA&#xa;TLS 443', NAVY,'cef','eredge',(1,0.5),(0,0.5))
e('ecp','Arc / Entra control plane&#xa;(allowlist — data plane stays private)', GRAY,'cef','pfw',(0.5,1),(0.5,0),[(270,1050),(380,1050)], dashed=True, font='#595959', lblx=0.4)
e('ecp2','', GRAY,'pfw','inetcp',(0,0.5),(1,0.5), dashed=True)

# ---- Z3 connectivity ----
v('z3','Hybrid Connectivity — private', zone(), 700,540,240,720)
v('z3c','No public ingestion path', CAP, 712,1220,216,22)
v('er','ExpressRoute&#xa;er-mapletrust-tor · 1 Gbps&#xa;private peering · standby: QC', az('expressroute'), 784,860,72,72)
v('vpn','S2S VPN (backup)&#xa;over internet — DR only', box(9), 720,1080,200,50)
e('eer','', NAVY,'eredge','er',(1,0.5),(0,0.5), width=3)
e('evpn','last-resort path&#xa;(to vpngw-hub-cc)', GRAY,'vpn','er',(0.5,0),(0.5,1), dashed=True, font='#595959')

# ---- Z4 Azure ----
v('z4','Microsoft Azure — Canada Central (paired DR: Canada East) · Tenant: mapletrust.onmicrosoft.com', zone(2.5), 980,100,1180,1460)
v('z4c','Landing zone: CONN-PROD-01 / APP-PROD-0[1-3] / SEC-PROD-01 — log data residency: Canada · XDR/Entra global (DPIA on file)', CAP, 995,1520,1150,22)
v('za','Connectivity Hub VNet — vnet-hub-cc (10.100.0.0/22) · Sub: CONN-PROD-01', zone(1,24), 1010,150,560,400)
v('azfw','azfw-hub-cc&#xa;Premium · IDPS&#xa;TLS inspection', az('azure-firewall'), 40,60,64,64, parent='za')
v('bastion','bas-hub-cc&#xa;ops access&#xa;(RDP/SSH)', az('bastion'), 220,60,64,64, parent='za')
v('hubvnet','vnet-hub-cc&#xa;ergw-hub-cc (ErGw1AZ)&#xa;vpngw-hub-cc (coexist)', az('vnet'), 400,60,64,64, parent='za')
v('pe','Private Endpoint — pe-ampls&#xa;sub-resource: azuremonitor&#xa;snet-ingest 10.100.2.0/26', az('private-link'), 40,230,64,64, parent='za')
v('ampls','AMPLS ampls-prod&#xa;links DCE + LAW&#xa;public ingest disabled', az('ampls'), 220,230,64,64, parent='za')
v('dns','DNS Private Resolver&#xa;privatelink zones ×5&#xa;← on-prem forwarders', box(9), 400,240,140,60, parent='za')
e('edns','', GRAY,'dns','pe',(0,0.5),(1,0.25), dashed=True)
v('zb','Spoke VNets — Prod Workloads · Sub: APP-PROD-0[1-3] · 10.104.0.0/14', zone(1,24), 1010,620,560,400)
v('aks','aks-prod-cc-01&#xa;3 node pools · CNI&#xa;Container Insights', az('aks'), 40,60,64,64, parent='zb')
v('vm','vm-prod ×220&#xa;AMA via Azure Policy&#xa;DCR-assigned', az('vm'), 220,60,64,64, parent='zb')
v('webapp','app-svc ×12 (ASE v3)&#xa;diag settings → LAW', az('webapp'), 40,230,64,64, parent='zb')
v('sqlmi','sqlmi-prod-0[1-4]&#xa;SQL audit → LAW', az('sql-mi'), 220,230,64,64, parent='zb')
v('zc','Tenant Logs &amp; Platform Ops', zone(1,24), 1620,150,510,400)
v('entra','Microsoft Entra ID&#xa;SignIn · Audit&#xa;Identity Protection', az('entra-id'), 40,60,64,64, parent='zc')
v('activity','Activity Logs&#xa;all subscriptions&#xa;(Azure Policy)', az('activity-log'), 220,60,64,64, parent='zc')
v('monitor','Ingestion health&#xa;DCE/DCR metrics&#xa;no-data watchdog', az('monitor'), 400,60,64,64, parent='zc')
v('zd','SIEM Core — rg-secops-prod · Sub: SEC-PROD-01', zone(1,24), 1620,620,510,560)
v('dce','dce-secops-cc&#xa;public network access&#xa;DISABLED', az('dce'), 40,70,64,64, parent='zd')
v('dcr','DCRs: dcr-win / dcr-linux / dcr-cef&#xa;transformKql → normalized', az('dcr'), 220,70,64,64, parent='zd')
v('kv','kv-sec-prod&#xa;CMK for LAW&#xa;(PIPEDA control)', az('key-vault'), 420,70,64,64, parent='zd')
v('law','law-secops-cc — dedicated cluster&#xa;≈640 GB/day · 90 d hot / 7 y archive&#xa;CMK (cluster-level) · table RBAC', az('log-analytics'), 40,260,72,72, parent='zd')
v('sentinel','Microsoft Sentinel&#xa;240 analytics rules · UEBA&#xa;Defender XDR correlation', az('sentinel',fs=11), 260,250,88,88, parent='zd')
v('dr','DR — Canada East (paired region): law-secops-ce via workspace replication (preview) + critical-table export → Event Hub · pre-provisioned dce-secops-ce + AMPLS-ce · ER standby circuit (QC POP) · RTO 4 h / RPO 15 min (replication SLA) · NOTE: Sentinel incidents &amp; automation NOT replicated — content redeployed from repo, connectors re-pointed by runbook',
  box(9)+'dashed=1;dashPattern=4 3;align=left;spacingLeft=10;', 1010,1290,1120,80)

# azure edges
e('eer2','6. ER private peering — ingestion + mgmt&#xa;(no internet path)', NAVY,'er','hubvnet',(1,0.5),(0.5,0),[(960,190),(1442,190)], width=3, lblx=-0.35)
e('ehub','to ingestion PEs', NAVY,'hubvnet','pe',(0.5,1),(0.5,0),[(1442,345),(1082,345)])
e('eass','scope link', GRAY,'ampls','pe',(0,0.5),(1,0.5), dashed=True, font='#595959')
e('epe','9. private ingestion&#xa;(AMPLS)', NAVY,'pe','dce',(1,0.5),(0,0.5),[(1590,412),(1590,722)], width=3, lblx=0.4)
e('eegr','spoke egress via azfw (UDR)', GRAY,'aks','azfw',(0.5,0),(0.5,1), dashed=True, font='#595959')
e('ebas','', GRAY,'bastion','vm',(0.5,1),(0.5,0), dashed=True, font='#595959')
e('evm','7. AMA + Container Insights&#xa;(Azure backbone, DCR)', NAVY,'vm','dcr',(1,0.75),(0,0.7),[(1320,724)], lblx=0.25)
e('eaks','', NAVY,'aks','dcr',(1,0.25),(0,0.3),[(1320,700)])
e('eweb','7a. diag settings / audit&#xa;(Azure backbone)', NAVY,'webapp','law',(1,0.25),(0,0.3),[(1320,866),(1500,866),(1500,901)], lblx=0.3)
e('esqlmi','', NAVY,'sqlmi','law',(1,0.75),(0,0.7),[(1320,898),(1500,898),(1500,931)])
e('eentra','8. Entra logs — native connector', NAVY,'entra','sentinel',(0.5,1),(1,0.25),[(1692,585),(2118,585),(2118,892)], lblx=-0.35)
v('defxdr','Microsoft Defender XDR&#xa;MDE: 3,800 endpoints&#xa;(global service — DPIA)', box(9), 40,250,200,64, parent='zc')
e('exdr','8a. XDR incidents — connector', NAVY,'defxdr','sentinel',(1,0.5),(1,0.5),[(2004,432),(2004,914)], lblx=0.3)
e('eact','policy diag → LAW', NAVY,'activity','law',(0.5,1),(1,0.25),[(1872,600),(1790,600),(1790,898)])
e('emon','watch DCR/DCE metrics', GRAY,'monitor','dcr',(0.5,1),(0.5,0),[(2052,660),(1872,660)], dashed=True, font='#595959')
e('edd','10. route + transform', GRAY,'dce','dcr',(1,0.5),(0,0.5), dashed=True, font='#595959')
e('edl','', GRAY,'dcr','law',(0.5,1),(0.5,0),[(1872,800),(1696,800)], dashed=True)
e('ekv','CMK', GRAY,'kv','law',(0.5,1),(0.5,0),[(2092,820),(1696,820)], dashed=True, font='#595959')
e('elaw','11. KQL — scheduled analytics', GRN,'law','sentinel',(1,0.5),(0,0.5), font=GRNF)
e('edr','workspace replication (preview)', GRAY,'law','dr',(0.5,1),(0.5,0),[(1696,1240),(1570,1240)], dashed=True, font='#595959')

# ---- Z5 SOC ----
v('z5','Global SOC — Toronto / London / Singapore (follow-the-sun)', zone(), 2200,100,440,700)
v('z5c','Response &amp; automation — joint runbooks', CAP, 2215,760,410,22)
v('o1','Sentinel Automation — Logic Apps&#xa;Canada Central · Consumption&#xa;pb-enrich · pb-disable-user · MI', az('logic-apps',label_top=True), 2280,210,64,64)
v('o2','ServiceNow SIR&#xa;mapletrust.service-now.com&#xa;bi-directional sync', box(), 2270,420,300,70)
v('o4','SOC T1/T2/T3&#xa;PAW · VLAN 60', ICON+'shape=mxgraph.cisco.computers_and_peripherals.laptop;'+NIC, 2330,640,70,50)
e('eo1','12. incidents → automation rules', GRN,'sentinel','o1',(1,0.9),(0,0.5),[(2186,950),(2186,242)], font=GRNF, lblx=-0.35)
e('eo2','13. create / update INC&#xa;REST 443', GRN,'o1','o2',(0.5,1),(0.5,0), font=GRNF)
e('eo3','assignment / notify', GRN,'o2','o4',(0.5,1),(0.5,0), dashed=True, font=GRNF)
e('eo4','14. Defender portal&#xa;security.microsoft.com · CA + PIM', NAVY,'o4','sentinel',(0,0.5),(1,0.75),[(2172,665),(2172,936)], lblx=-0.45)

# ---- legend ----
v('leg','Legend','swimlane;startSize=30;html=1;fillColor=#FFFFFF;strokeColor=#BFBFBF;fontSize=12;fontStyle=1;', 40,1650,560,300)
LROW=[('#404040',0,'On-prem / local protocols (syslog, control)'),
      ('#1F4E79',0,'Telemetry / API / auth / portal to Azure (TLS 443)'),
      ('#548235',0,'Detection / incident / response flow'),
      ('#8C8C8C',1,'Internal association / control plane / standby')]
for i,(col,dash,txt) in enumerate(LROW):
    y=48+i*52
    st=f'rounded=1;html=1;fillColor={"none" if dash else col};strokeColor={col if dash else "none"};'+('strokeWidth=2;dashed=1;' if dash else '')
    v(f'leg{i}s','',st,20,y+5,70,10,parent='leg')
    v(f'leg{i}t',txt,'text;html=1;align=left;verticalAlign=middle;fontSize=10;',110,y,430,20,parent='leg')

# ---- matrix ----
v('pt','Port / Protocol Matrix','swimlane;startSize=30;html=1;fillColor=#FFFFFF;strokeColor=#BFBFBF;fontSize=12;fontStyle=1;', 640,1650,1180,300)
COLS=[(10,170),(190,190),(370,420),(800,370)]
for j,h in enumerate(['Flow','Protocol / Port','Path','Purpose']):
    v(f'pth{j}',h,'text;html=1;align=center;verticalAlign=middle;fontSize=10;fontStyle=1;fillColor=#EEEEEE;strokeColor=#CCCCCC;',COLS[j][0],40,COLS[j][1],24,parent='pt')
ROWS=[
 ('1, 3 — Syslog','TCP 6514 (TLS) · UDP 514 legacy','netdev/ESXi → sentinel-cef-0[1-3] (NLB VIP)','device logs to collectors'),
 ('4, 5 — AMA (servers)','HTTPS / TCP 443','Arc servers + CEF → {dce} via ER + PE','agent telemetry — private path'),
 ('6 — ExpressRoute','private peering (BGP)','er-edge-rtr → ergw-hub-cc','all ingestion + mgmt, no internet'),
 ('7, 7a — Azure spokes','HTTPS / TCP 443 (backbone)','AKS/VM → AMA → DCE (DCR-routed) · PaaS → LAW','workload logs via diag settings'),
 ('2, 8, 8a — Cloud-native','HTTPS / TCP 443','Win11 → MDE · Entra/Activity/XDR → connectors','endpoint + identity telemetry'),
 ('9 — Private ingest','HTTPS / TCP 443','pe-ampls (azuremonitor) → AMPLS → DCE/LAW','public access disabled'),
 ('CP — Control plane','HTTPS / TCP 443','pfw-core allowlist → Entra/Arc endpoints','auth + agent mgmt only'),
 ('13 — ITSM sync','HTTPS / TCP 443 (REST)','Logic Apps ↔ mapletrust.service-now.com','incident lifecycle'),
 ('14 — Analyst access','HTTPS / TCP 443','PAW VLAN 60 → security.microsoft.com (CA+PIM)','Defender portal: triage, hunting'),
]
for i,row in enumerate(ROWS):
    y=64+i*24
    for j,(hx,hw) in enumerate(COLS):
        fill=';fillColor=#F5F5F5' if j==0 else ''
        v(f'ptr{i}_{j}',row[j],f'text;html=1;align=left;verticalAlign=middle;fontSize=9;strokeColor=#CCCCCC;spacingLeft=6{fill};',hx,y,hw,24,parent='pt')

# ---- notes ----
v('nt','Implementation Notes','swimlane;startSize=30;html=1;fillColor=#FFFFFF;strokeColor=#BFBFBF;fontSize=12;fontStyle=1;', 1860,1650,780,300)
notes=('&lt;ul&gt;'
 '&lt;li&gt;&lt;b&gt;Residency&lt;/b&gt;: log data in Canada Central; DR in Canada East — PIPEDA-aligned; LAW on a &lt;b&gt;dedicated cluster&lt;/b&gt; with CMK (kv-sec-prod). Defender XDR + Entra logs are global-service data — &lt;b&gt;cross-border DPIA on file&lt;/b&gt;&lt;/li&gt;'
 '&lt;li&gt;&lt;b&gt;Private-only ingestion&lt;/b&gt;: single PE to AMPLS (azuremonitor); DCE/LAW public ingest disabled; query mode Open; 5 privatelink DNS zones + DNS Private Resolver; on-prem conditional forwarders on dc0[1-6]&lt;/li&gt;'
 '&lt;li&gt;Control-plane exception: Entra/Arc/AMA mgmt via pfw-core allowlist — &lt;b&gt;data plane never touches internet&lt;/b&gt;; branch Win11 telemetry rides MDE (XDR cloud) by design&lt;/li&gt;'
 '&lt;li&gt;Arc at scale via Azure Policy; DCRs auto-assigned (dcr-win / dcr-linux / dcr-cef); transformKql −16% billable GB&lt;/li&gt;'
 '&lt;li&gt;Sizing ≈640 GB/day: SecurityEvent 280 · Syslog/CEF 190 · Azure workloads 120 · Entra/Activity 50 — collector replay QoS-limited to protect the 1 Gbps ER&lt;/li&gt;'
 '&lt;li&gt;Retention: 90 d Analytics + &lt;b&gt;7 y archive&lt;/b&gt; — mapped to OSFI B-13 / AML record-keeping requirements&lt;/li&gt;'
 '&lt;li&gt;DR: &lt;b&gt;workspace replication (preview)&lt;/b&gt; + critical-table export → Event Hub; Sentinel content redeployed from repo; incidents not replicated (accepted, documented)&lt;/li&gt;'
 '&lt;li&gt;Connectivity resilience: ER standby circuit (Québec City POP) + S2S VPN to vpngw-hub-cc (ER/VPN coexistence) — DR only&lt;/li&gt;'
 '&lt;li&gt;Health: DCE/DCR error + latency alerts and per-table no-data watchdog → SOC Teams channel&lt;/li&gt;'
 '&lt;/ul&gt;')
v('nt1',notes,'text;html=1;align=left;verticalAlign=top;fontSize=10;',10,38,760,255,parent='nt')

# ---- doc control ----
v('dc','Document Control','swimlane;startSize=26;html=1;fillColor=#FFFFFF;strokeColor=#BFBFBF;fontSize=12;fontStyle=1;', 40,1990,2600,110)
DCC=[('Version',10,110),('Date',130,150),('Author',290,360),('Change Summary',660,1580),('Approver',2250,330)]
for name,x,w in DCC:
    v(f'dch_{name.split()[0].lower()}',name,'text;html=1;align=center;verticalAlign=middle;fontSize=10;fontStyle=1;fillColor=#EEEEEE;strokeColor=#CCCCCC;',x,34,w,22,parent='dc')
row=('1.0','2026-06-12','LLD-Agent (AI-assisted) / N. Reddy','Initial design — hybrid collection (85 branches + TOR-DC1), private-only ingestion via ER+AMPLS, Canada Central SIEM core, Canada East DR','Pending — Security Architecture Board')
for (name,x,w),val in zip(DCC,row):
    align='center' if w<200 else 'left'; sp=';spacingLeft=6' if align=='left' else ''
    v(f'dcr0_{name.split()[0].lower()}',val,f'text;html=1;align={align};verticalAlign=middle;fontSize=10;strokeColor=#CCCCCC{sp};',x,56,w,22,parent='dc')

xml=('<?xml version="1.0" encoding="UTF-8"?>\n<mxfile host="drawio" version="26.0.0">\n'
 '  <diagram name="Maple Trust Sentinel Hybrid LLD">\n'
 '    <mxGraphModel dx="1600" dy="900" grid="1" gridSize="10" page="0" background="#FFFFFF">\n'
 '      <root>\n        <mxCell id="0" />\n        <mxCell id="1" parent="0" />\n'
 +'\n'.join(cells)+'\n      </root>\n    </mxGraphModel>\n  </diagram>\n</mxfile>\n')
open('mapletrust-sentinel-hybrid-lld.drawio','w').write(xml)
print(f'wrote mapletrust-sentinel-hybrid-lld.drawio ({len(cells)} cells)')
