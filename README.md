# Fox Marketing Lead Theft Investigation

> **Status**: Active investigation — operator identified  
> **Updated**: 2026-04-21  
> **Investigators**: Independent OSINT research

## Summary

A Pakistan-based operation identified as **Fox Marketing** (operating under **Muhammad Umair**, username `myteka`) has been collecting US consumer insurance leads through fraudulent means and selling them since at least 2013. A buyer of these stolen leads used the victim PII to access US life insurance accounts without authorization in April 2026.

This repository documents the full network map, supporting evidence, and abuse report templates.

---

## Identified Operator

| Field | Value |
|---|---|
| **Real Name** | Muhammad Umair |
| **Username** | `myteka` |
| **Address (WHOIS)** | Office #107, Sajjad Center, H3 Block, Johar Town, Lahore, Punjab 54000, PK |
| **Address (Business)** | PL-20 Siddiq Trade Center, Gulberg III, Lahore, PK |
| **Address (LinkedIn/FB)** | Sector 15-A/5 Buffer Zone, Karachi, Sindh 75950, PK |
| **Phone (Landline)** | +92 42 35781666 |
| **Phone (Cell 1)** | +92 312 4188424 |
| **Phone (Cell 2)** | +92 336 4475528 ← *shared with winshosting.pk* |
| **Phone (Cell 3)** | +92 313 8884422 ← *from privatesever.com WHOIS* |
| **Email** | info@foxmarketing.cc |
| **Email (infra)** | verify@privatesever.com / sales@privatesever.com |
| **Parent Company** | FM Service (Karachi) |

**Name confirmed via**: privatesever.com WHOIS — two independent sources (viewdns.info + whois.com)

---

## Criminal Network

```
Muhammad Umair (myteka)
├── foxmarketing.cc          ← active fraud front (GoDaddy, OVH 51.79.230.235)
├── bestusaleads.com         ← legacy stolen-lead sales site (OVH 51.161.209.19)
├── pvtdomain.com            ← Pakistan hosting reseller (OrderBox, slug 'pvt')
├── privatesever.com         ← nameserver infrastructure (Spaceship.com)
│   ├── ns9/ns10.privatesever.com  → serves all operator domains
│   └── ns19/ns20.privatesever.com → serves winshosting.pk, mojaz.org
├── infiniteetech.com        ← IT company (footer credit on foxmarketing.cc)
├── winshosting.pk           ← CONFIRMED same operator (shared +92 336 4475528)
└── FM Service               ← parent company (LinkedIn bio)
```

---

## Network Visualization

| File | Description |
|---|---|
| [`visualizations/network_interactive.html`](visualizations/network_interactive.html) | **Open this in browser** — drag/zoom force graph, 50+ nodes |
| [`visualizations/network.png`](visualizations/network.png) | Static PNG — print-ready |
| [`visualizations/network.svg`](visualizations/network.svg) | Scalable vector — high quality |
| [`visualizations/build_graph.py`](visualizations/build_graph.py) | Regenerate graphs after updates |

---

## Key Evidence

### Phone Number Crosslink (Critical)
`+92 336 4475528` appears on **both** pvtdomain.com contact page AND winshosting.pk live website — definitively linking both to the same operator.

### WHOIS Identity Confirmation (2026-04-21)
`privatesever.com` was registered without WHOIS privacy. Registrar: Spaceship.com.  
Registrant: **Muhammad Umair**, Office #107 Sajjad Center H3 Block Johar Town Lahore 54000 PK.  
Confirmed by viewdns.info and whois.com independently.

### Infostealer Infrastructure Cluster
April 2026 Saudi Arabia infostealer device (5.244.65.199) browsed domain lists ("Slow-dom") containing `pvtdomain.com`, `privatesever.com`, AND `winshosting.pk` — all three in the same campaign. Confirms single operator cluster.

### Morocco Credential Trafficking
Three Morocco-based devices (Maroc Telecom / IAM residential) active in the same criminal ecosystem:
- `41.248.145.181` [n7] — Rabat — has winshosting.com credentials
- `41.248.133.202` [n5] — Tangier — Telegram credential bundle with leaddev29@gmail.com  
- `105.159.229.221` — Casablanca — has americoagent.com credentials

### April 2026 Insurance Fraud Event
IP `107.200.147.244` (AT&T residential, Troy MI 48085) accessed a victim's Americo life insurance account (`account.americoagent.com`) on April 20, 2026 using Windows 11 / Chrome. The credentials originated from the Fox Marketing lead theft pipeline.

---

## Entry Points

- [`OPEN_ME.html`](OPEN_ME.html) — current interactive network graph (50+ nodes, force-directed)
- [`OPEN_THIS_GRAPH.html`](OPEN_THIS_GRAPH.html) — attorney-facing operator network graph
- [`presentation/01_START_HERE/`](presentation/01_START_HERE/) — start here for attorney/non-technical review

## Repository Layout

```
presentation/             # Attorney-facing numbered folders (non-technical audience)
├── 01_START_HERE/        #   Master report + quick reference
├── 02_physical_identity/ #   Physical address & ID proof
├── 03_active_websites/   #   Timestamped screenshots of live sites
├── 04_historical_evidence/ # Wayback Machine archives
├── 05_infrastructure_network/ # Technical pivot evidence
├── 06_social_profiles/   #   LinkedIn, Facebook, Instagram, Telegram
└── 08_visualizations/    #   Network graph (PNG/SVG/interactive HTML)
visualizations/           # Current network graphs (rebuild with build_graph.py)
evidence/
├── screenshots/          # All evidence screenshots
├── screenshots_original/ # Numbered originals from initial investigation
├── raw_data/             # DNS recon, WHOIS, holehe, spiderfoot, theharvester, etc.
└── intelx/               # IntelligenceX search results (JSON) for all domains/IPs
reports/
├── MASTER_INVESTIGATION_REPORT.txt   # Full chronological dossier (most recent)
├── INVESTIGATION_OUTLINE.txt         # Stage 4 IntelX findings + next steps
└── ABUSE_REPORT_TEMPLATE.txt         # Ready-to-send reports for 7 agencies
maltego/
├── entities.csv                      # Import into Maltego (50+ entities)
├── IMPORT_GUIDE.md                   # Step-by-step Maltego import instructions
└── ZACH_original_20260420.mtgl       # Original Maltego graph (pre-Stage 4)
burp/
├── scope.json                        # Burp Suite target scope (all operator domains)
└── target_list.txt                   # URL list for Site Map import
```

---

## Abuse Reports (Ready to Send)

See [`reports/ABUSE_REPORT_TEMPLATE.txt`](reports/ABUSE_REPORT_TEMPLATE.txt) for ready-to-send text for:

1. **FBI IC3** — https://www.ic3.gov
2. **OVHcloud** — noc@ovh.net (servers 51.79.230.235 + 51.161.209.19)
3. **GoDaddy** — abuse@godaddy.com (foxmarketing.cc registrar)
4. **Spaceship.com** — abuse@spaceship.com (privatesever.com registrar)
5. **Pakistan FIA Cybercrime Wing** — https://fia.gov.pk/cybercrime
6. **AT&T** — abuse@att.net (preservation letter for Troy MI subscriber)
7. **Americo Fraud Team** — via americoagent.com contact

---

## Investigation Timeline

| Date | Event |
|---|---|
| ~2013 | bestusaleads.com registered — lead theft operation begins |
| 2014-08-28 | privatesever.com registered by Muhammad Umair (Spaceship.com) |
| 2018 | Fox Marketing LLC founded (LinkedIn) — Karachi subsidiary of FM Service |
| 2021 | Epik.com breach — sales@privatesever.com appears in registrar records |
| 2022 | Victim's credentials stolen in Nigeria/UAE infostealer campaigns |
| 2024-08 | foxmarketing.cc domain registered (GoDaddy) |
| 2025 | Victim's credentials appear in Colombian IP autofill theft |
| 2026-04-11 | Initial Fox Marketing dossier compiled |
| 2026-04-20 | Troy MI actor accesses victim's Americo account (unauthorized login) |
| 2026-04-21 | **Muhammad Umair** confirmed as operator via WHOIS |
| 2026-04-21 | IntelX Stage 4 complete — winshosting.pk + Morocco cluster confirmed |

---

## Stage 5 Findings (2026-04-22)

### Global Hosting Empire — 1,000+ Domains
Reverse NS lookup on `ns9/ns10/ns19/ns20.privatesever.com` revealed Muhammad Umair operates a **global web hosting reseller business** serving 1,000+ customer domains across 8+ server IPs (OVHcloud + WorldStream NL):

**Operator-owned hosting brands:**
- `islamabadwebhosting.com`, `webhostinglahore.com`, `pkniccard.pk` — Pakistan
- `ksahosting.com` — Saudi Arabia  
- `hostinaustralia.com`, `hostinturkey.com`, `hostingbangla.com`, `malaysianhost.com` — international
- `argentinavpsserver.com`, `egyptvpsserver.com`, `hongkongvpsserver.com`, `vpsserveruae.com`, `serverslot.com` — country VPS brands

All of these brands' domains appear in the same Feb 2026 Slow-dom infostealer campaigns targeting the operator's infrastructure.

**Server IPs (WorldStream NL):** 89.38.98.88, 185.177.125.110, 45.14.135.55, 89.39.104.95/97/94, 51.68.204.165  
**Customer domain lists:** `evidence/raw_data/ns9_customer_domains.txt` (500), `ns19_customer_domains.txt` (500)

### New Infostealer Activity
- `USWEOPSJPWGX.rar` (Feb 7, 2026) and `d7PMGSPNFMGN.rar` (Feb 6, 2026): Two additional Slow-dom archives targeting `islamabadwebhosting.com`, `ksahosting.com`, `hostinaustralia.com`
- Myanmar device `203.81.89.135` browsed ns9-hosted domains (2023)
- Côte d'Ivoire device `41.207.10.128` accessed WorldStream IP directly
- Two Saudi Arabia infostealer devices browsed `ksahosting.com` (Dec 2025, Apr 2025)
- `leaddev29@gmail.com` has its own infostealer log (`leaddev29@gmail.com.rar`) — Morocco Tangier actor's own device was compromised

### pkniccard.pk — Identity Infrastructure Concern
Pakistan national ID card domain-registration service hosted on Muhammad Umair's infrastructure. Claims to be "located in Lahore" — consistent with operator's business address.

---

## Stage 6 Searches (IntelX credits reset 2026-04-24)

- `worldstream.nl` + operator IP ranges — more WorldStream-hosted infrastructure
- `pkniccard.pk` contact — identity documents on fraud operator's servers?
- `leaddev29` — deeper Morocco actor pivot (their own device was compromised)
- `203.81.89.135` (Myanmar) — other operator domains browsed
- `israelvpsserver.com`, `southkoreavpsserver.com` — remaining hosting brands
- WorldStream NL abuse: abuse@worldstream.nl (IPs 89.38.98.88, 185.177.125.110, 45.14.135.55, 89.39.104.95/97/94)

---

## Methodology

All investigation conducted using open-source intelligence (OSINT) only:
- DNS enumeration, WHOIS, RDAP
- IntelligenceX breach intelligence (free tier)
- Holehe email-to-platform checker
- CriminalIP threat scoring
- theHarvester, subfinder, httpx
- Wayback Machine historical snapshots
- Public social media profiles

No unauthorized access, hacking, or illegal activity was performed.
