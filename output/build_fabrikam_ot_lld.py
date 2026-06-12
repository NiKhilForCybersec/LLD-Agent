#!/usr/bin/env python3
"""Generate the Fabrikam Manufacturing OT/ICS security monitoring LLD (.drawio).
Purdue-model left column (L0-L2 plant, L3 site ops, L3.5 OT DMZ) -> Azure (Defender
for IoT + Sentinel) -> SOC. Uses icons/icon_styles.py (latest official Azure icons)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'icons'))
from icon_styles import ICON_STYLES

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
    cells.append(
        f'        <mxCell id="{cid}" value="{value}" style="{st}" edge="1" parent="1" '
        f'source="{src}" target="{tgt}">\n          <mxGeometry relative="1"{lx} as="geometry">{wp}</mxGeometry>\n        </mxCell>')

ORANGE, ORANGE_F = '#404040', '#404040'   # OT / industrial protocols
BLUE  = '#1F4E79'                          # telemetry/API to cloud (accent 1)
PURP  = '#1F4E79'
GREEN, GREEN_F = '#548235', '#3F6428'      # response flow (accent 2)
GRAY  = '#8C8C8C'
ICON  = 'sketch=0;html=1;verticalLabelPosition=bottom;verticalAlign=top;align=center;outlineConnect=0;'
def az(key, fs=9, label_top=False):
    st = ICON_STYLES[key] + f'fontSize={fs};fontStyle=1;'
    if label_top:
        st = st.replace('verticalLabelPosition=bottom;verticalAlign=top',
                        'verticalLabelPosition=top;verticalAlign=bottom')
    return st
def box(fill, stroke, fc='#262626', fs=10):
    return (f'rounded=1;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#7F7F7F;'
            f'fontColor=#262626;fontSize={fs};fontStyle=1;')
def zone(border, fill, sw=3, start=28):
    lw = 2.5 if sw >= 4 else (1 if sw <= 2 else 1.5)
    return (f'swimlane;rounded=1;html=1;startSize={start};'
            f'fillColor=#ECECEC;swimlaneFillColor=#FFFFFF;strokeColor=#8C8C8C;'
            f'strokeWidth={lw};fontColor=#333333;fontSize=12;fontStyle=1;pointerEvents=0;')
CAP = lambda b,f: ('text;html=1;strokeColor=#BFBFBF;fillColor=#FAFAFA;align=center;'
                   'verticalAlign=middle;fontSize=10;fontStyle=1;rounded=1;fontColor=#595959;')

# ---------------- title ----------------
v('title', 'Fabrikam Manufacturing — OT/ICS Security Monitoring · Microsoft Defender for IoT + Sentinel — Low-Level Design  |  v1.0  |  2026-06-12  |  Draft — Internal',
  'text;html=1;strokeColor=none;fillColor=#FFFFFF;align=center;verticalAlign=middle;fontColor=#1F1F1F;fontSize=18;fontStyle=1;',
  40, 20, 2560, 50)
v('titlerule', '', 'fillColor=#1F4E79;strokeColor=none;', 40, 72, 2560, 3)

# ---------------- Z1: Plant floor (Purdue L0-L2) ----------------
v('z1', 'Plant Floor — Purdue L0–L2 · Site FAB-DE1  (10.64.0.0/16)', zone('#57A64A', '#F1FAF0'), 40, 90, 640, 700)
v('z1c', 'Process control &amp; supervisory — passive monitoring only, no inline devices', CAP('#57A64A','#D5E8D4'), 55, 745, 580, 22)
v('zl2', 'Purdue L2 — Supervisory  (VLAN 210 · 10.64.2.0/23)', zone('#65A637','#FFFFFF',2,24), 100, 140, 550, 310)
v('scada', 'scada-srv-0[1-2] (HA)&#xa;AVEVA System Platform&#xa;10.64.2.11-12', box('#2E6DB4','#1A4E8A'), 20, 50, 240, 70, parent='zl2')
v('eng', 'eng-ws-0[1-6] · jump-gated&#xa;TIA Portal / Studio 5000&#xa;10.64.3.0/26', box('#2E6DB4','#1A4E8A'), 290, 50, 240, 70, parent='zl2')
v('hmi', 'HMI ×28&#xa;10.64.3.128/25', ICON+'shape=mxgraph.cisco.computers_and_peripherals.pc;fillColor=#595959;strokeColor=#ffffff;fontSize=9;', 80, 185, 50, 50, parent='zl2')
v('l2sw', 'l2-sw-0[1-4] · Cat IE9300&#xa;SPAN source', ICON+'shape=mxgraph.cisco.switches.workgroup_switch;fillColor=#595959;strokeColor=#ffffff;fontSize=9;', 440, 180, 60, 60, parent='zl2')
v('zl01', 'Purdue L0/L1 — Process  (VLAN 110 · 10.64.1.0/24)', zone('#65A637','#FFFFFF',2,24), 100, 500, 550, 170)
v('plc', 'PLC / RTU ×340&#xa;Modbus·DNP3·Profinet&#xa;S7-1500 / ControlLogix', box('#505050','#333333'), 40, 40, 250, 70, parent='zl01')
v('sis', 'Safety Instrumented System&#xa;SIS — own isolated segment&#xa;NO telemetry (by design)', box('','')+'dashed=1;dashPattern=4 3;strokeColor=#C00000;fontColor=#C00000;', 310, 40, 220, 70, parent='zl01')

e('ep1', '1. master poll — Modbus TCP 502&#xa;DNP3 20000 · Profinet', ORANGE, 'scada','l2sw', (0.5,1),(0.5,0), [(210,300),(570,300)], font=ORANGE_F, lblx=-0.2)
e('ep1b', '', ORANGE, 'l2sw','plc', (0.5,1),(0.25,0), [(570,420),(202,420)], font=ORANGE_F)
e('ep3', 'HMI sessions', ORANGE, 'hmi','scada', (0.5,0),(0.75,1), font=ORANGE_F)
e('ep4', 'eng access (MOC)&#xa;S7comm 102 · ENIP 44818', GRAY, 'eng','l2sw', (0.5,1),(0.25,0), [(510,300)], font='#555555', dashed=True)

# ---------------- Z2: Site operations (Purdue L3) ----------------
v('z2', 'Site Operations — Purdue L3  (10.65.0.0/16)', zone('#2E6DB4', '#EEF4FB'), 40, 930, 640, 450)
v('z2c', 'Plant data services + passive OT network sensor', CAP('#2E6DB4','#DAE8FC'), 55, 1340, 420, 22)
v('otfwm', 'ot-fw-m-0[1-2]&#xa;L2 → L3', ICON+'shape=mxgraph.cisco.security.firewall;fillColor=#C0504D;strokeColor=#ffffff;fontSize=9;', 60, 965, 55, 55)
v('hist', 'pi-hist-0[1-2] (HA)&#xa;AVEVA PI historian&#xa;10.65.10.11-12 · Arc+AMA', box('#2E6DB4','#1A4E8A'), 140, 1000, 260, 70)
v('otad', 'ot-dc0[1-2] AD DS&#xa;10.65.1.10-11 · Arc + AMA', 'sketch=0;html=1;verticalLabelPosition=top;verticalAlign=bottom;align=center;outlineConnect=0;shape=mxgraph.office.servers.windows_server;fillColor=#505050;strokeColor=none;fontSize=9;fontStyle=1;', 480, 1010, 60, 60)
v('sensor', 'Defender for IoT Sensor (passive)&#xa;d4iot-sns-01 · HPE DL20 · 10.65.50.10&#xa;1.2k devices · 600 Mbps SPAN', box('#004E8C','#003765'), 140, 1150, 300, 80)
e('es2', '2. OPC-UA 4840 / PI 5450&#xa;(L2→L3 conduit)', ORANGE, 'scada','otfwm', (0,0.5),(0.5,0), [(80,225),(87,225)], font=ORANGE_F, lblx=-0.42)
e('es2b', '', ORANGE, 'otfwm','hist', (1,0.5),(0,0.5), font=ORANGE_F)
e('espan', '3. SPAN mirror — passive tap&#xa;(no IP, listen-only)', GRAY, 'l2sw','sensor', (1,0.5),(1,0.5), [(665,350),(665,1190)], font='#555555', dashed=True, lblx=-0.35)

# ---------------- Z3: OT DMZ (Purdue L3.5) ----------------
v('z3', 'OT DMZ — Purdue L3.5  (10.66.0.0/24)', zone('#E18A00', '#FFF7EC'), 40, 1410, 640, 330)
v('z3c', 'Brokered egress only — deny-by-default, change-controlled (MOC)', CAP('#E18A00','#FFE6CC'), 55, 1700, 580, 22)
v('otfws', 'ot-fw-s-0[1-2]&#xa;L3 → L3.5', ICON+'shape=mxgraph.cisco.security.firewall;fillColor=#C0504D;strokeColor=#ffffff;fontSize=9;', 80, 1480, 60, 60)
v('cef', 'sentinel-cef-ot-0[1-2] (HA)&#xa;Arc + AMA-CEF · 10.66.0.21-22&#xa;keepalived VIP .20', box('#2E6DB4','#1A4E8A'), 180, 1470, 280, 80)
v('proxy', 'd4iot-proxy-0[1-2] (HA, squid)&#xa;sensor → cloud TLS broker&#xa;10.66.0.31-32', box('#E18A00','#B26F00'), 180, 1600, 280, 60)
v('otfwn', 'ot-fw-n-0[1-2]&#xa;L3.5 → IT/Internet', ICON+'shape=mxgraph.cisco.security.firewall;fillColor=#C0504D;strokeColor=#ffffff;fontSize=9;', 540, 1540, 60, 60)
e('eh1', '5. Arc + AMA — TLS 443&#xa;(direct to DCE via fw chain)', BLUE, 'hist','otfws', (0.9,1),(0.3,0), [(505,1455),(98,1455)], lblx=-0.3)
e('eh2', '', BLUE, 'otad','otfws', (0.5,1),(0.7,0), [(510,1448),(122,1448)])
e('efw1', 'OT netdev syslog&#xa;→ CEF TLS 6514', ORANGE, 'otfws','cef', (1,0.5),(0,0.5), font=ORANGE_F)
e('e5b', 'AMA pass-through&#xa;TLS 443', BLUE, 'otfws','otfwn', (0.5,1),(0.5,1), [(110,1685),(570,1685)])
e('esen', '6. sensor telemetry&#xa;TLS 443 via proxy', BLUE, 'sensor','proxy', (0,0.5),(0,0.5), [(80,1190),(80,1630)], lblx=-0.42)
e('ecef', 'AMA fwd TLS 443', BLUE, 'cef','otfwn', (1,0.5),(0,0.25))
e('eprx', 'TLS 443', BLUE, 'proxy','otfwn', (1,0.5),(0,0.75))
v('inet', 'Internet&#xa;TLS 1.2+ (no inbound)', 'shape=cloud;whiteSpace=wrap;html=1;fillColor=#FFFFFF;strokeColor=#666666;fontSize=9;verticalLabelPosition=bottom;verticalAlign=top;', 710, 1480, 130, 80)
e('eout', '7. egress&#xa;TLS 443', PURP, 'otfwn','inet', (1,0.5),(0,0.5), width=3)

# ---------------- Z4: Azure ----------------
v('z4', 'Azure Platform — Tenant: fabrikam.onmicrosoft.com · Sub: OT-SEC-PROD-001 · West Europe', zone('#7030A0', '#F7F1FB', 4), 880, 390, 940, 860)
v('z4c', 'RG: rg-otsec-prod — Sentinel + ingestion (Defender for IoT plan: subscription-scoped)', CAP('#7030A0','#E1D5E7'), 895, 1210, 910, 22)
v('a1', 'Microsoft Entra ID&#xa;Arc managed identities&#xa;CA + PIM for admin', az('entra-id'), 1008, 460, 64, 64)
v('a2', 'Azure Key Vault&#xa;kv-otsec-prod&#xa;sensor activation · secrets', az('key-vault'), 1268, 460, 64, 64)
v('a9', 'Azure Monitor — Ingestion Health&#xa;DCE/DCR metrics&#xa;no-data watchdog → SOC', az('monitor', label_top=True), 1578, 470, 64, 64)
v('a3', 'Data Collection Endpoint&#xa;dce-otsec-prod-weu&#xa;AMPLS-ready', az('dce'), 998, 640, 64, 64)
v('a4', 'DCRs: dcr-otsyslog / dcr-otwin&#xa;transformKql → SecurityEvent /&#xa;CommonSecurityLog', az('dcr'), 1238, 640, 64, 64)
v('a5', 'Microsoft Defender for IoT (cloud)&#xa;site: FAB-DE1 · OT plan&#xa;behavioral analytics · ATT&amp;CK for ICS', az('defender-iot'), 1538, 640, 64, 64)
v('a6', 'Log Analytics Workspace&#xa;law-otsec-prod · West Europe&#xa;≈18 GB/day · 90 d hot / 1 y archive', az('log-analytics'), 1064, 800, 72, 72)
v('a7', 'Microsoft Sentinel&#xa;OT analytics (T0xxx mapped) · UEBA&#xa;Defender XDR correlation · D4IoT sync', az('sentinel', fs=11), 1516, 780, 88, 88)
e('ei1', '9. AMA / CEF ingest&#xa;TLS 443 · ≈18 GB/day', PURP, 'inet','a3', (1,0.5),(0,0.5), [(870,672)], width=3, lblx=0.3)
e('ei2', '8. Entra auth (Arc MI)&#xa;+ sensor activation', PURP, 'inet','a1', (0.5,0),(0,0.5), [(775,492)], lblx=-0.25)
e('ei3', 'sensor activation file&#xa;(admin download)', PURP, 'inet','a2', (0.75,0),(0.5,0), [(807,435),(1300,435)], dashed=True)
e('ei4', '7a. sensor → D4IoT cloud&#xa;TLS 443', BLUE, 'inet','a5', (1,0.25),(0.5,0), [(856,620),(1570,620)], lblx=0.3)
e('ea34', '10. route by stream', GRAY, 'a3','a4', (1,0.5),(0,0.5), font='#555555', dashed=True)
e('ea46', 'transform + ingest', GRAY, 'a4','a6', (0.5,1),(0.5,0), [(1270,760),(1100,760)], font='#555555', dashed=True)
e('ea56', '11. D4IoT alerts + incidents&#xa;(native connector)', GREEN, 'a5','a7', (0.5,1),(0.5,0), font=GREEN_F, lblx=0.5)
e('ea67', '12. KQL — OT analytics rules', GREEN, 'a6','a7', (1,0.5),(0,0.5), font=GREEN_F)
e('ea94', 'watch DCR/DCE metrics', GRAY, 'a9','a4', (0.5,1),(0.5,0), [(1610,600),(1270,600)], font='#555555', dashed=True)

# ---------------- Z5: SOC ----------------
v('z5', 'Global SOC &amp; Plant Response — Follow-the-sun', zone('#2E7D7B', '#EAF5F4'), 1880, 390, 720, 860)
v('z5c', 'IT SOC + OT engineering response — joint runbooks', CAP('#2E7D7B','#D5E8E6'), 1895, 1210, 690, 22)
v('o1', 'Sentinel Automation — Logic Apps&#xa;pb-ot-notify · pb-isolate-it-only&#xa;(no automated OT actions)', az('logic-apps', label_top=True), 1968, 480, 64, 64)
v('o2', 'ServiceNow SIR — OT queue&#xa;fabrikam.service-now.com&#xa;bi-directional sync', box('#62D84E','#3F8F33','#1A3315'), 2300, 470, 240, 80)
v('o4', 'SOC T1/T2/T3&#xa;PAW · VLAN 60', ICON+'shape=mxgraph.cisco.computers_and_peripherals.laptop;fillColor=#595959;strokeColor=#ffffff;fontSize=9;', 2150, 950, 70, 50)
v('o5', 'OT Plant Engineer&#xa;on-call · approves any&#xa;plant-side action', ICON+'shape=mxgraph.cisco.computers_and_peripherals.pc;fillColor=#595959;strokeColor=#ffffff;fontSize=9;', 1970, 1050, 55, 55)
e('eo1', '13. incidents → automation rules', GREEN, 'a7','o1', (1,0.5),(0,0.5), [(1848,512)], font=GREEN_F)
e('eo2', '14. create / update INC&#xa;REST 443', GREEN, 'o1','o2', (1,0.5),(0,0.5), font=GREEN_F)
e('eo3', 'assignment / notify', GREEN, 'o2','o4', (0.5,1),(1,0.5), [(2420,975)], font=GREEN_F, dashed=True)
e('eo4', 'notify / approve&#xa;plant action', GREEN, 'o1','o5', (0.5,1),(0.5,0), font=GREEN_F, dashed=True)
e('eo5', '15. portal · KQL&#xa;TLS 443', PURP, 'o4','a7', (0,0.5),(1,0.25), [(1864,975),(1864,802)])

# ---------------- Legend ----------------
v('leg', 'Legend', 'swimlane;startSize=30;html=1;fillColor=#FFFFFF;strokeColor=#666666;fontSize=12;fontStyle=1;', 40, 1780, 560, 300)
LROW = [('#404040', 0, 'OT / industrial protocols (Modbus, DNP3, OPC-UA, PI)'),
        ('#1F4E79', 0, 'Telemetry / API / auth / portal to cloud (TLS 443)'),
        ('#548235', 0, 'Detection / incident / response flow'),
        ('#8C8C8C', 1, 'Passive SPAN tap / Azure-internal / eng access')]
for i,(col,dash,txt) in enumerate(LROW):
    y = 48+i*48
    st = f'rounded=1;html=1;fillColor={"none" if dash else col};strokeColor={col if dash else "none"};' + ('strokeWidth=2;dashed=1;' if dash else '')
    v(f'leg{i}s','',st,20,y+5,70,10,parent='leg')
    v(f'leg{i}t',txt,'text;html=1;align=left;verticalAlign=middle;fontSize=10;',110,y,430,20,parent='leg')

# ---------------- Port / Protocol matrix ----------------
v('pt', 'Port / Protocol Matrix', 'swimlane;startSize=30;html=1;fillColor=#FFFFFF;strokeColor=#666666;fontSize=12;fontStyle=1;', 640, 1780, 1180, 300)
COLS=[(10,170),(190,190),(370,420),(800,370)]
for j,h in enumerate(['Flow','Protocol / Port','Path','Purpose']):
    v(f'pth{j}',h,'text;html=1;align=center;verticalAlign=middle;fontSize=10;fontStyle=1;fillColor=#EEEEEE;strokeColor=#CCCCCC;',COLS[j][0],40,COLS[j][1],24,parent='pt')
ROWS=[
 ('1 — Process control','Modbus 502 · DNP3 20000 · Profinet','SCADA → L2 switch → PLC/RTU (master→outstation)','poll/control · eng: S7comm 102 / ENIP 44818'),
 ('2 — Supervisory','OPC-UA 4840 · PI 5450','SCADA → historian via ot-fw-m (L2→L3)','plant data to L3'),
 ('3 — SPAN','n/a (passive mirror)','l2-sw-0[1-4] → d4iot-sns-01','OT traffic analysis, listen-only'),
 ('5 — L3 agents','HTTPS / TCP 443 (AMA)','hist/ot-dc → ot-fw-s → ot-fw-n → DCE','Windows events direct to DCE; netdev syslog → CEF'),
 ('6, 7, 7a — Sensor','HTTPS / TCP 443','sensor → d4iot-proxy → D4IoT cloud endpoints','detections + device inventory'),
 ('8 — Identity','HTTPS / TCP 443','login.microsoftonline.com · {vault}.vault.azure.net','Arc MI auth (servers / collector)'),
 ('9 — Log ingest','HTTPS / TCP 443','cef/AMA → {dce}.ingest.monitor.azure.com','AMA + CEF to DCE'),
 ('14 — ITSM sync','HTTPS / TCP 443 (REST)','Logic Apps ↔ fabrikam.service-now.com','OT incident queue'),
 ('15 — Analyst access','HTTPS / TCP 443','PAW VLAN 60 → security.microsoft.com (CA + PIM)','Defender portal: triage, hunting, D4IoT'),
]
for i,row in enumerate(ROWS):
    y=64+i*24
    for j,(hx,hw) in enumerate(COLS):
        fill=';fillColor=#F5F5F5' if j==0 else ''
        v(f'ptr{i}_{j}',row[j],f'text;html=1;align=left;verticalAlign=middle;fontSize=9;strokeColor=#CCCCCC;spacingLeft=6{fill};',hx,y,hw,24,parent='pt')

# ---------------- Notes ----------------
v('nt', 'Implementation Notes', 'swimlane;startSize=30;html=1;fillColor=#FFFFFF;strokeColor=#666666;fontSize=12;fontStyle=1;', 1860, 1780, 740, 300)
notes=('&lt;ul&gt;'
 '&lt;li&gt;&lt;b&gt;Passive-only&lt;/b&gt;: sensor on SPAN, no IP on monitor port — zero impact on control traffic; no inline devices anywhere in L0–L2&lt;/li&gt;'
 '&lt;li&gt;SIS network fully isolated by design — &lt;b&gt;no telemetry, no exceptions&lt;/b&gt;&lt;/li&gt;'
 '&lt;li&gt;No automated response into OT: playbooks notify; &lt;b&gt;plant engineer approves&lt;/b&gt; any plant-side action (joint IT/OT runbooks)&lt;/li&gt;'
 '&lt;li&gt;OT firewalls deny-by-default; rule changes via &lt;b&gt;MOC&lt;/b&gt; only; no inbound from IT/Internet to L3.5 or below&lt;/li&gt;'
 '&lt;li&gt;Sizing: ≈18 GB/day (Windows + netdev CEF + D4IoT alerts — sensor sends detections, not raw traffic); sensor rated 1.2k devices / 600 Mbps&lt;/li&gt;'
 '&lt;li&gt;DCR transformKql normalizes OT syslog → CommonSecurityLog; drop chatty PI debug (−22% GB)&lt;/li&gt;'
 '&lt;li&gt;Phase 2: L3 SPAN coverage + sensor HA; data diode at L3→L3.5; AMPLS + Private Link on DCE&lt;/li&gt;&lt;li&gt;DNS / NTP / AD auth conduits (Kerberos 88, LDAP 636, NTP 123) enumerated in the firewall rule workbook — omitted from canvas for readability&lt;/li&gt;'
 '&lt;li&gt;Sentinel OT analytics mapped to &lt;b&gt;MITRE ATT&amp;amp;CK for ICS&lt;/b&gt; (T0xxx); D4IoT incidents synced → Sentinel (status writeback via API)&lt;/li&gt;'
 '&lt;li&gt;Egress allowlist: D4IoT cloud endpoints · *.ingest.monitor.azure.com · login.microsoftonline.com · {vault}.vault.azure.net · Arc control plane (management.azure.com, *.his.arc.azure.com)&lt;/li&gt;'
 '&lt;/ul&gt;')
v('nt1', notes, 'text;html=1;align=left;verticalAlign=top;fontSize=10;', 10, 38, 720, 255, parent='nt')

# ---------------- Document control ----------------
v('dc', 'Document Control', 'swimlane;startSize=26;html=1;fillColor=#FFFFFF;strokeColor=#666666;fontSize=12;fontStyle=1;', 40, 2120, 2560, 110)
DCC=[('Version',10,110),('Date',130,150),('Author',290,360),('Change Summary',660,1540),('Approver',2210,330)]
for name,x,w in DCC:
    v(f'dch_{name.split()[0].lower()}',name,'text;html=1;align=center;verticalAlign=middle;fontSize=10;fontStyle=1;fillColor=#EEEEEE;strokeColor=#CCCCCC;',x,34,w,22,parent='dc')
row=('1.0','2026-06-12','LLD-Agent (AI-assisted) / N. Reddy','Initial design — Purdue L0–L3.5 passive monitoring, D4IoT + Sentinel, OT DMZ brokered egress, joint IT/OT response','Pending — OT Security Board + Plant Manager')
for (name,x,w),val in zip(DCC,row):
    align='center' if w<200 else 'left'
    sp=';spacingLeft=6' if align=='left' else ''
    v(f'dcr0_{name.split()[0].lower()}',val,f'text;html=1;align={align};verticalAlign=middle;fontSize=10;strokeColor=#CCCCCC{sp};',x,56,w,22,parent='dc')

xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
 '<mxfile host="drawio" version="26.0.0">\n'
 '  <diagram name="Fabrikam OT Security Monitoring LLD">\n'
 '    <mxGraphModel dx="1600" dy="900" grid="1" gridSize="10" page="0" background="#FFFFFF">\n'
 '      <root>\n        <mxCell id="0" />\n        <mxCell id="1" parent="0" />\n'
 + '\n'.join(cells) + '\n'
 '      </root>\n    </mxGraphModel>\n  </diagram>\n</mxfile>\n')
open('fabrikam-ot-security-lld.drawio','w').write(xml)
print(f'wrote fabrikam-ot-security-lld.drawio ({len(cells)} cells)')
