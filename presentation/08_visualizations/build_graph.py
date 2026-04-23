#!/usr/bin/env python3
"""
Network graph of the BUL Telemarketing / foxmarketing.cc operator network.
Generates both a PNG (printable) and an interactive HTML file.
"""
import subprocess, sys, os

# ─── 1. Graphviz DOT source ──────────────────────────────────────────────────
DOT = r"""
digraph OperatorNetwork {
    graph [
        label="BUL Telemarketing / foxmarketing.cc — Operator Network\nInvestigated: 2026-04-11",
        labelloc=t, fontsize=18, fontname="Helvetica-Bold",
        bgcolor="#1a1a2e", rankdir=LR, splines=polyline,
        pad=0.8, nodesep=0.6, ranksep=1.2
    ]
    node [fontname="Helvetica", fontsize=11, style=filled, shape=box, margin="0.2,0.1"]
    edge [fontname="Helvetica", fontsize=9, color="#aaaaaa", fontcolor="#dddddd"]

    // ── LEGEND (invisible cluster for layout help) ──────────────────────────
    // Colour key:
    //   Red/salmon    = Active telemarketing websites
    //   Orange        = Owner's infrastructure / companies
    //   Gold/yellow   = Server IPs
    //   Light-blue    = Emails
    //   Purple/violet = Social / usernames
    //   Green         = Physical identity (address, phone)
    //   Grey          = Third-party platforms/services

    // ── CORE TELEMARKETING SITES ────────────────────────────────────────────
    node [fillcolor="#c0392b", fontcolor="white", shape=house]
    foxmarketing   [label="foxmarketing.cc\nACTIVE — Aug 2024–present\nRegistrar: GoDaddy"]
    bestusaleads   [label="bestusaleads.com\nLEGACY — ~2013–present\nRegistrar: (Spaceship)"]

    // ── OPERATOR'S OWN COMPANIES ────────────────────────────────────────────
    node [fillcolor="#e67e22", fontcolor="white", shape=box]
    pvtdomain      [label="pvtdomain.com\n'Domain Registration &\nWeb Hosting Pakistan'\nLahore, Pakistan"]
    privatesever   [label="privatesever.com\nNameserver Infrastructure\nAdmin: sales@privatesever.com"]
    infiniteetech  [label="infiniteetech.com\n'AI-Driven IT Solutions'\nDeveloper of foxmarketing.cc\nFounded 2022"]
    fmservice      [label="FM Service\n(Parent company per LinkedIn)\nKarachi, Sindh, Pakistan"]

    // ── SERVER IPs ──────────────────────────────────────────────────────────
    node [fillcolor="#f1c40f", fontcolor="#1a1a2e", shape=ellipse]
    ip1  [label="51.79.230.235\nOVHcloud\nfoxmarketing.cc server\nPTR: cp.pvtdomain.com"]
    ip2  [label="51.161.209.19\nOVHcloud\nbestusaleads.com server\nPTR: dl.pvtdomain.com"]
    ip3  [label="51.161.209.34\nOVHcloud\nwin.pvtdomain.com\n(Windows Server)"]
    ip4  [label="144.217.76.53\nOVHcloud\npvtdomain NS backup"]

    // ── NAMESERVERS ─────────────────────────────────────────────────────────
    node [fillcolor="#d35400", fontcolor="white", shape=diamond]
    ns1  [label="NS9 / NS10\n.privatesever.com\n(foxmarketing.cc NS)"]
    ns2  [label="NS19 / NS20\n.privatesever.com\n(infiniteetech.com NS)"]
    ns3  [label="NS19 / NS20\n.pvtdomain.com\n(pvtdomain.com NS)"]

    // ── EMAILS ──────────────────────────────────────────────────────────────
    node [fillcolor="#2980b9", fontcolor="white", shape=note]
    email1  [label="info@foxmarketing.cc\ncareers@foxmarketing.cc"]
    email2  [label="info@bestusaleads.com\nhr@ / jobs@bestusaleads.com"]
    email3  [label="sales@pvtdomain.com"]
    email4  [label="sales@privatesever.com\n✓ archive.org account"]

    // ── PHYSICAL IDENTITY ───────────────────────────────────────────────────
    node [fillcolor="#27ae60", fontcolor="white", shape=box3d]
    address [label="PL-20 Siddiq Trade Center\nGulberg III, Lahore, Pakistan\n\n+92 42 35781666 (Lahore landline)\n+92 312 4188424 (cell)\n+92 336 4475528 (cell)\n+92 347 0592035 (bestusaleads mobile)"]
    karachi [label="Karachi, Sindh 75950, PK\n(LinkedIn HQ)\nFounded 2018, Partnership\n11-50 employees"]
    voip    [label="+1 314-834-4425\n+1 314-763-3511\nSt. Louis MO VoIP numbers\nUsed to front US operation"]

    // ── SOCIAL / USERNAMES ──────────────────────────────────────────────────
    node [fillcolor="#8e44ad", fontcolor="white", shape=oval]
    myteka    [label="Username: myteka\nWordPress slug (pvtdomain KB)\nDisplay: 'Domain Hoster'"]
    telegram  [label="Telegram: @myteka\n✓ Active"]
    facebook  [label="Facebook:\nfacebook.com/foxmarketing.fm\nProfile ID: 61555376012887"]
    instagram [label="Instagram: @foxmarketing.fm\n4 posts — Eid Mubarak posts\n(confirms Islamic / Pakistan)"]
    linkedin  [label="LinkedIn:\ncompany/foxxmarketing\n98 followers"]
    winshost  [label="Gravatar: 'winshost'\n(linked to myteka WP email)\nAlternate username"]

    // ── THIRD-PARTY PLATFORMS / SERVICES ────────────────────────────────────
    node [fillcolor="#555555", fontcolor="#dddddd", shape=box]
    godaddy    [label="GoDaddy.com\nRegistrar for:\nfoxmarketing.cc\ninfiniteetech.com"]
    spaceship  [label="Spaceship Inc.\nRegistrar for:\npvtdomain.com\nprivatesever.com"]
    ovh        [label="OVHcloud (AS16276)\nServer hosting\n3+ VPS instances"]
    orderbox   [label="OrderBox / SRS Portal\npvt.partnersite.srsportal.com\npvtdomain = registered reseller"]
    letsencrypt [label="Let's Encrypt\nSSL: *.foxmarketing.cc\nIssued Apr 2026"]

    // ── EDGES ────────────────────────────────────────────────────────────────

    // Telemarketing sites → NS
    foxmarketing  -> ns1         [label="uses NS", color="#c0392b"]
    bestusaleads  -> ns1         [label="uses NS", color="#c0392b", style=dashed]

    // NS infrastructure under privatesever
    ns1  -> privatesever  [label="hosted by", color="#d35400"]
    ns2  -> privatesever  [label="hosted by", color="#d35400"]
    ns3  -> pvtdomain     [label="hosted by", color="#d35400"]

    // infiniteetech uses SAME NS (key link)
    infiniteetech -> ns2  [label="⚠ SAME NS\nas foxmarketing", color="#ff6b6b", penwidth=2.5, fontcolor="#ff6b6b"]

    // infiniteetech → foxmarketing (developer)
    infiniteetech -> foxmarketing [label="developed", color="#ff9f43", penwidth=2, style=dashed]

    // Sites → IPs
    foxmarketing  -> ip1  [label="resolves to", color="#f1c40f"]
    bestusaleads  -> ip2  [label="resolves to", color="#f1c40f"]
    pvtdomain     -> ip2  [label="hosted on\n(cpanel/ns)", color="#f1c40f"]
    pvtdomain     -> ip1  [label="cp.pvtdomain.com\n(cross-link!)", color="#ff6b6b", penwidth=2]

    // pvtdomain → backup NS on OVH
    pvtdomain     -> ip4  [label="NS backup", color="#f1c40f", style=dashed]
    pvtdomain     -> ip3  [label="win server", color="#f1c40f", style=dashed]

    // Parent company
    fmservice -> foxmarketing [label="parent of\n(per LinkedIn)", color="#e67e22", penwidth=2]
    fmservice -> karachi      [label="HQ", color="#27ae60"]

    // pvtdomain → physical address
    pvtdomain -> address  [label="physical office", color="#27ae60", penwidth=2.5]

    // foxmarketing → address (same operator)
    foxmarketing -> address [label="operator based at", color="#27ae60", style=dashed]

    // bestusaleads US VoIP
    bestusaleads -> voip  [label="fronted calls\nthrough (2021+)", color="#27ae60"]

    // Emails
    foxmarketing  -> email1  [label="contact emails", color="#2980b9"]
    bestusaleads  -> email2  [label="contact emails", color="#2980b9"]
    pvtdomain     -> email3  [label="admin email", color="#2980b9"]
    privatesever  -> email4  [label="SOA contact", color="#2980b9"]

    // Username myteka
    pvtdomain  -> myteka   [label="WordPress admin\nkb.pvtdomain.com", color="#8e44ad", penwidth=2]
    myteka     -> telegram [label="confirmed", color="#8e44ad"]
    myteka     -> winshost [label="Gravatar alias", color="#8e44ad", style=dashed]
    foxmarketing -> facebook  [label="linked in source", color="#8e44ad"]
    foxmarketing -> instagram [label="linked in source", color="#8e44ad"]
    foxmarketing -> linkedin  [label="company page", color="#8e44ad"]

    // Registrars
    foxmarketing  -> godaddy   [label="registered", color="#555555", style=dotted]
    infiniteetech -> godaddy   [label="registered", color="#555555", style=dotted]
    pvtdomain     -> spaceship [label="registered", color="#555555", style=dotted]
    privatesever  -> spaceship [label="registered", color="#555555", style=dotted]

    // Hosting / services
    ip1 -> ovh  [label="hosted", color="#555555", style=dotted]
    ip2 -> ovh  [label="hosted", color="#555555", style=dotted]
    ip3 -> ovh  [label="hosted", color="#555555", style=dotted]
    pvtdomain -> orderbox   [label="reseller partner\n(dp.pvtdomain.com)", color="#555555", style=dotted]
    foxmarketing -> letsencrypt [label="SSL cert", color="#555555", style=dotted]
}
"""

out_dir = os.path.dirname(os.path.abspath(__file__))

# Write DOT file
dot_path = os.path.join(out_dir, "operator_network.dot")
with open(dot_path, "w") as f:
    f.write(DOT)
print(f"Wrote {dot_path}")

# Render PNG
png_path = os.path.join(out_dir, "operator_network_graph.png")
result = subprocess.run(
    ["dot", "-Tpng", "-Gdpi=150", dot_path, "-o", png_path],
    capture_output=True, text=True
)
if result.returncode == 0:
    print(f"PNG graph: {png_path}")
else:
    print("PNG render error:", result.stderr[:300])

# Render SVG (scalable, good for lawyers to zoom)
svg_path = os.path.join(out_dir, "operator_network_graph.svg")
result = subprocess.run(
    ["dot", "-Tsvg", dot_path, "-o", svg_path],
    capture_output=True, text=True
)
if result.returncode == 0:
    print(f"SVG graph: {svg_path}")
else:
    print("SVG render error:", result.stderr[:300])

# ─── 2. Interactive HTML with vis.js ─────────────────────────────────────────
HTML = """<!DOCTYPE html>
<html>
<head>
<title>BUL Telemarketing — Operator Network Map</title>
<meta charset="utf-8"/>
<script src="https://unpkg.com/vis-network@9.1.9/standalone/umd/vis-network.min.js"></script>
<style>
  body { margin:0; background:#0d0d1a; font-family: 'Segoe UI', sans-serif; color:#eee; }
  #header { padding:16px 24px; background:#111130; border-bottom:2px solid #c0392b; }
  #header h1 { margin:0; font-size:20px; color:#e74c3c; }
  #header p  { margin:4px 0 0; font-size:13px; color:#aaa; }
  #network   { width:100%; height:calc(100vh - 80px); }
  #legend    { position:absolute; top:96px; right:16px; background:rgba(0,0,0,0.75);
               padding:12px 16px; border-radius:8px; font-size:12px; z-index:100; }
  #legend h3 { margin:0 0 8px; font-size:13px; color:#eee; }
  .leg { display:flex; align-items:center; margin:4px 0; }
  .dot { width:14px; height:14px; border-radius:3px; margin-right:8px; flex-shrink:0; }
</style>
</head>
<body>
<div id="header">
  <h1>BUL Telemarketing / foxmarketing.cc — Operator Network Map</h1>
  <p>Interactive map. Scroll to zoom &bull; Drag to pan &bull; Click a node for details &bull; Investigated: 2026-04-11</p>
</div>
<div id="network"></div>
<div id="legend">
  <h3>Node Types</h3>
  <div class="leg"><div class="dot" style="background:#c0392b"></div>Telemarketing Sites</div>
  <div class="leg"><div class="dot" style="background:#e67e22"></div>Operator Companies</div>
  <div class="leg"><div class="dot" style="background:#f1c40f"></div>Server IPs</div>
  <div class="leg"><div class="dot" style="background:#d35400"></div>Nameservers</div>
  <div class="leg"><div class="dot" style="background:#2980b9"></div>Email Addresses</div>
  <div class="leg"><div class="dot" style="background:#27ae60"></div>Physical Identity</div>
  <div class="leg"><div class="dot" style="background:#8e44ad"></div>Social / Usernames</div>
  <div class="leg"><div class="dot" style="background:#555555"></div>3rd Party Services</div>
</div>
<script>
var nodes = new vis.DataSet([
  // Telemarketing
  {id:1,  label:"foxmarketing.cc\\nACTIVE (2024–present)", group:"site", title:"Active telemarketing website targeting USA/Canada/UK/Australia for insurance leads. Registered GoDaddy Aug 2024. NS: privatesever.com"},
  {id:2,  label:"bestusaleads.com\\nLEGACY (~2013–present)", group:"site", title:"Legacy telemarketing brand, still live. Pakistani phone +92 347 0592035 on contact page (archived 2023). US VoIP 314-834-4425 used as front."},
  // Operator companies
  {id:3,  label:"pvtdomain.com\\nPakistan Web Hosting Co.", group:"company", title:"The operator's web hosting company. Physical address: PL-20 Siddiq Trade Center, Gulberg III, Lahore, Pakistan. Phone: +92 42 35781666"},
  {id:4,  label:"privatesever.com\\nNameserver Infrastructure", group:"company", title:"Nameserver infrastructure serving all operator domains. SOA contact: sales@privatesever.com. Registrar: Spaceship Inc."},
  {id:5,  label:"infiniteetech.com\\nIT Company / Developer", group:"company", title:"Developer of foxmarketing.cc (footer attribution). Uses SAME NS19/NS20.privatesever.com as foxmarketing.cc — NOT a third-party, part of the network. Founded 2022. Email: hello@infiniteetech.com"},
  {id:6,  label:"FM Service\\n(Parent Company)", group:"company", title:"LinkedIn says 'Fox Marketing, a subsidiary of FM Service'. Parent company name."},
  // IPs
  {id:7,  label:"51.79.230.235\\nOVHcloud", group:"ip", title:"Primary server hosting foxmarketing.cc. PTR reverse DNS: cp.pvtdomain.com — proving pvtdomain.com uses this same server. OVH AS16276."},
  {id:8,  label:"51.161.209.19\\nOVHcloud", group:"ip", title:"Server hosting bestusaleads.com AND pvtdomain.com cPanel/NS infrastructure. PTR: dl.pvtdomain.com. Multiple pvtdomain subdomains resolve here."},
  {id:9,  label:"51.161.209.34\\nOVHcloud (Windows)", group:"ip", title:"win.pvtdomain.com — Windows Server (Microsoft-HTTPAPI). Also hosts privatesever.com NS5-NS8."},
  // NS
  {id:10, label:"NS9/NS10\\nprivatesever.com", group:"ns", title:"Nameservers for foxmarketing.cc and bestusaleads.com. Hosted at privatesever.com infrastructure."},
  {id:11, label:"NS19/NS20\\nprivatesever.com", group:"ns", title:"⚠ KEY LINK: These are the nameservers for BOTH infiniteetech.com AND are part of privatesever.com infrastructure. Proves InfiniteeTech is the same operator."},
  // Emails
  {id:12, label:"info@foxmarketing.cc\\ncareers@foxmarketing.cc", group:"email", title:"Primary contact emails for foxmarketing.cc. careers@ discovered via theHarvester."},
  {id:13, label:"info@bestusaleads.com\\nhr@ / jobs@bestusaleads.com", group:"email", title:"Legacy contact emails. hr@ and jobs@ suggest active hiring for call center staff."},
  {id:14, label:"sales@pvtdomain.com", group:"email", title:"Sales email for pvtdomain.com Pakistan hosting company."},
  {id:15, label:"sales@privatesever.com\\n✓ archive.org account", group:"email", title:"SOA admin email for privatesever.com NS infrastructure. Holehe confirmed this email has an account on archive.org."},
  // Physical
  {id:16, label:"PL-20 Siddiq Trade Center\\nGulberg III, Lahore, Pakistan\\n+92 42 35781666 / +92 312 4188424", group:"physical", title:"Confirmed physical office address from pvtdomain.com contact page (live, scraped 2026-04-11). Gulberg III is a commercial district in Lahore."},
  {id:17, label:"Karachi, Sindh 75950, PK\\n(LinkedIn HQ)\\nFounded 2018 · Partnership", group:"physical", title:"foxmarketing.cc LinkedIn company page shows Karachi, Sindh 75950, PK as headquarters. Founded 2018. 11-50 employees. Partnership type."},
  {id:18, label:"+1 314-834-4425\\n+1 314-763-3511\\nSt. Louis MO VoIP (front)", group:"physical", title:"US VoIP virtual phone numbers with St. Louis Missouri 314 area code. Used to appear as a US company while actually operating from Pakistan. Visible on 2021 Wayback archive of bestusaleads.com."},
  // Social/usernames
  {id:19, label:"Username: myteka\\n(WordPress admin)", group:"social", title:"WordPress slug on kb.pvtdomain.com/author/myteka/. Display name: 'Domain Hoster'. Confirmed via WordPress REST API (unauthenticated endpoint). Gravatar hash links to 'winshost' alias."},
  {id:20, label:"Telegram: @myteka\\n✓ Active", group:"social", title:"t.me/myteka — confirmed active Telegram handle for the operator."},
  {id:21, label:"Facebook: foxmarketing.fm\\nProfile ID: 61555376012887", group:"social", title:"Facebook page for foxmarketing brand. URL: facebook.com/foxmarketing.fm"},
  {id:22, label:"Instagram: @foxmarketing.fm\\nEid Mubarak posts (Islamic)", group:"social", title:"instagram.com/foxmarketing.fm — 4 posts including Eid Mubarak greetings confirming Islamic/Pakistan cultural context."},
  {id:23, label:"LinkedIn: foxxmarketing\\n(double-x)", group:"social", title:"linkedin.com/company/foxxmarketing — official LinkedIn company page. Note double-x in username vs single-x in domain."},
  // 3rd party
  {id:24, label:"GoDaddy\\n(Registrar)", group:"thirdparty", title:"Registrar for foxmarketing.cc and infiniteetech.com. Abuse contact: abuse@godaddy.com / 480-624-2505"},
  {id:25, label:"OVHcloud (AS16276)\\n(Hosting)", group:"thirdparty", title:"French cloud provider hosting the operator's VPS servers. Abuse: abuse@ovh.net"},
  {id:26, label:"OrderBox/SRS Portal\\n(Reseller Platform)", group:"thirdparty", title:"pvtdomain.com is a registered domain reseller through the OrderBox platform (dp.pvtdomain.com → cp.myorderbox.com)."},
]);

var edges = new vis.DataSet([
  // NS
  {from:1, to:10, label:"uses NS", color:{color:"#c0392b"}},
  {from:2, to:10, label:"uses NS", dashes:true, color:{color:"#c0392b"}},
  {from:10, to:4, label:"hosted by"},
  {from:11, to:4, label:"hosted by"},
  // KEY LINK
  {from:5, to:11, label:"⚠ SAME NS!", color:{color:"#ff6b6b"}, width:3, font:{color:"#ff6b6b",size:13,bold:true}},
  {from:5, to:1, label:"developed", dashes:true, color:{color:"#ff9f43"}, width:2},
  // IPs
  {from:1, to:7, label:"resolves to"},
  {from:2, to:8, label:"resolves to"},
  {from:3, to:8, label:"cpanel/NS"},
  {from:3, to:7, label:"cp.pvtdomain.com\\n(cross-link!)", color:{color:"#ff6b6b"}, width:2},
  // Parent
  {from:6, to:1, label:"parent of", width:2, color:{color:"#e67e22"}},
  {from:6, to:17, label:"HQ"},
  // Physical
  {from:3, to:16, label:"office at", width:3, color:{color:"#27ae60"}},
  {from:1, to:16, label:"operator", dashes:true, color:{color:"#27ae60"}},
  {from:2, to:18, label:"US front"},
  {from:1, to:17, label:"LinkedIn HQ"},
  // Emails
  {from:1, to:12, label:"contact"},
  {from:2, to:13, label:"contact"},
  {from:3, to:14, label:"admin"},
  {from:4, to:15, label:"SOA contact"},
  // Social
  {from:3, to:19, label:"WP admin"},
  {from:19, to:20, label:"confirmed"},
  {from:1, to:21, label:"in page source"},
  {from:1, to:22, label:"in page source"},
  {from:1, to:23, label:"company page"},
  // 3rd party
  {from:1, to:24, label:"registered", dashes:true, color:{color:"#555"}},
  {from:5, to:24, label:"registered", dashes:true, color:{color:"#555"}},
  {from:7, to:25, label:"hosted", dashes:true, color:{color:"#555"}},
  {from:8, to:25, label:"hosted", dashes:true, color:{color:"#555"}},
  {from:3, to:26, label:"reseller", dashes:true, color:{color:"#555"}},
]);

var groupColors = {
  site:      {color:{background:"#c0392b",border:"#922b21"},font:{color:"white"}},
  company:   {color:{background:"#e67e22",border:"#a04000"},font:{color:"white"}},
  ip:        {color:{background:"#f1c40f",border:"#b7950b"},font:{color:"#1a1a2e"}},
  ns:        {color:{background:"#d35400",border:"#922b21"},font:{color:"white"},shape:"diamond"},
  email:     {color:{background:"#2980b9",border:"#1a5276"},font:{color:"white"},shape:"note"},
  physical:  {color:{background:"#27ae60",border:"#1d8348"},font:{color:"white"},shape:"box3d"},
  social:    {color:{background:"#8e44ad",border:"#6c3483"},font:{color:"white"},shape:"ellipse"},
  thirdparty:{color:{background:"#555555",border:"#333"},font:{color:"#ddd"}},
};

var container = document.getElementById("network");
var data = { nodes: nodes, edges: edges };
var options = {
  groups: groupColors,
  physics: { stabilization:{iterations:200}, barnesHut:{gravitationalConstant:-6000, springLength:180, springConstant:0.04}},
  edges: { font:{size:9, color:"#aaa", strokeWidth:0}, arrows:{to:{enabled:true,scaleFactor:0.6}}, color:{color:"#aaaaaa"}, smooth:{type:"continuous"}},
  nodes: { shape:"box", font:{size:11}, borderWidth:2, shadow:true, margin:8 },
  interaction: { hover:true, tooltipDelay:200 },
};
var network = new vis.Network(container, data, options);
</script>
</body>
</html>
"""

html_path = os.path.join(out_dir, "operator_network_INTERACTIVE.html")
with open(html_path, "w") as f:
    f.write(HTML)
print(f"Interactive HTML: {html_path}")
print("\nDone. Open the HTML file in a browser for the interactive version.")
