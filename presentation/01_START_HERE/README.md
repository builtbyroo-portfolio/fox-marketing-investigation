# BUL Telemarketing Investigation
## Consumer Protection Case — bestusaleads.com / foxmarketing.cc

**Prepared:** 2026-04-11
**Audience:** Attorney / Non-technical reader
**Status:** Investigation complete — no background processes running

---

## ⚡ THE SHORT VERSION (READ THIS FIRST)

A Pakistani telemarketing company has been making illegal or abusive calls to US consumers for insurance leads. They operate under the name **Fox Marketing & Services** (website: foxmarketing.cc) and previously as **Best USA Leads** (bestusaleads.com).

**We know exactly who they are and where they are:**

> **Company:** PVT DOMAIN / Fox Marketing (subsidiary of "FM Service")
> **Physical Address:** PL-20 Siddiq Trade Center, Gulberg III, **Lahore, Pakistan**
> **Phone (Pakistan):** +92 42 35781666 (office), +92 312 4188424, +92 336 4475528
> **Phone (US front):** +1 314-834-4425 and +1 314-763-3511 (St. Louis, MO virtual numbers)
> **Email:** info@foxmarketing.cc, info@bestusaleads.com, sales@pvtdomain.com
> **LinkedIn:** linkedin.com/company/foxxmarketing → Karachi, Sindh 75950, PK · Founded 2018 · Partnership

They use US virtual phone numbers to hide that the calls are coming from Pakistan.

---

## 📂 HOW THIS FOLDER IS ORGANIZED

Start with the folders in number order. Each folder has a specific purpose:

```
01_START_HERE/           ← Begin here — master report and quick reference
02_physical_identity/    ← Proof of WHO they are and WHERE they are located
03_active_websites/      ← Screenshots of their live websites (timestamped)
04_historical_evidence/  ← Archived web pages proving past phone numbers and activity
05_infrastructure_network/ ← Technical proof linking all their companies together
06_social_profiles/      ← Their social media accounts (LinkedIn, Facebook, Instagram, Telegram)
07_raw_investigation_data/ ← All original investigation output files
08_visualizations/       ← Network graphs showing the web of connected entities
```

---

## 🗂️ WHERE TO BEGIN

### Step 1 — Read the Master Report
Open `07_raw_investigation_data/MASTER_INVESTIGATION_REPORT.txt`
This is a complete, structured summary of every finding with sources cited.

### Step 2 — View the Network Graph
Open `08_visualizations/operator_network_INTERACTIVE.html` **in a web browser**
→ This is a clickable, zoomable map of every connected website, company, server, phone number, and social profile. Click any node to see details.
→ For printing: use `08_visualizations/operator_network_graph.png`

### Step 3 — Review Key Physical Evidence
Go to `02_physical_identity/` and open:
- `pvtdomain_LAHORE_ADDRESS_phone_numbers.png` — **The physical address and phone numbers, directly from their own website**
- `bestusaleads_contact_PAKISTAN_PHONE_2023_archived.png` — **The Pakistani phone number on bestusaleads.com, archived by the Wayback Machine**

### Step 4 — Review the Live Websites
Go to `03_active_websites/` and open:
- `foxmarketing_cc_FULL_SITE_timestamped.pdf` — **The entire foxmarketing.cc website captured as a timestamped PDF on 4/11/26**
- The individual page screenshots show what the site currently says

### Step 5 — Review Social Media
Go to `06_social_profiles/` — screenshots of their LinkedIn (showing Pakistan location), Instagram (showing Islamic holiday posts = Pakistan), Telegram, and Facebook

---

## 🔍 WHAT WE FOUND — PLAIN ENGLISH SUMMARY

### Who Is This?

A call center operation run out of **Lahore and Karachi, Pakistan** that:
1. Cold-calls Americans to sell insurance leads
2. Disguises its Pakistani origin using US virtual phone numbers
3. Claims to be "100% TCPA compliant" on their website — while using fake US numbers to hide their true location

### The Two Websites

| Website | Status | Purpose |
|---------|--------|---------|
| **bestusaleads.com** | Legacy — ~2013 to present | Original brand. Pakistani phone +92 347 0592035 on contact page (archived 2023) |
| **foxmarketing.cc** | Active — August 2024 to present | Current brand. Targets USA, Canada, UK, Australia for insurance telemarketing |

### The Company Structure

The operator runs **multiple businesses** from the same technical infrastructure:

```
FM Service  (parent company — named on LinkedIn)
    └── Fox Marketing (foxmarketing.cc) — the active telemarketer
    └── pvtdomain.com — their web hosting company in Lahore
    └── privatesever.com — their nameserver/DNS infrastructure
    └── infiniteetech.com — their IT/development company
```

**Key proof all these are the same operator:**
The website `infiniteetech.com` (which built foxmarketing.cc) uses the **exact same nameservers** as foxmarketing.cc — both run through `privatesever.com`. This is not a coincidence; it means InfiniteeTech is an in-house company, not a third-party developer.

Additionally, `cp.pvtdomain.com` (the control panel for their Pakistani hosting company) **resolves to the same IP address** as foxmarketing.cc's server — the same physical machine.

### The US Virtual Numbers

In 2021, bestusaleads.com displayed:
- **+1 314-834-4425** (St. Louis, MO)
- **+1 314-763-3511** (St. Louis, MO)

These are **VoIP virtual numbers** — phone numbers that ring to Pakistan. This is a common technique used by offshore operations to appear domestic.

### The Operator's Online Identity

- **Username `myteka`** — used on their WordPress site (kb.pvtdomain.com)
- Active on **Telegram** (@myteka), **Facebook**, **Instagram**
- LinkedIn shows company based in **Karachi, Sindh 75950, Pakistan**
- Founded **2018**, registered as a **Partnership**
- **11–50 employees** (per LinkedIn)
- Instagram posts show **Eid Mubarak** greetings — confirms Islamic/Pakistani context

---

## 📸 KEY EVIDENCE SCREENSHOTS — QUICK REFERENCE

| File | What it proves |
|------|----------------|
| `02_physical_identity/pvtdomain_LAHORE_ADDRESS_phone_numbers.png` | Physical street address in Lahore, Pakistan + 3 phone numbers |
| `02_physical_identity/bestusaleads_contact_PAKISTAN_PHONE_2023_archived.png` | +92 Pakistani number on bestusaleads.com (Wayback Machine, Sept 2023) |
| `06_social_profiles/linkedin_KARACHI_PAKISTAN_founded_2018.png` | LinkedIn confirms Pakistan location, 2018 founding |
| `06_social_profiles/linkedin_about_FM_SERVICE_parent_company.png` | "Fox Marketing, a subsidiary of FM Service" — parent company named |
| `03_active_websites/foxmarketing_cc_footer_INFINITEETECH_credit.png` | Footer shows "Designed & Developed by InfiniteeTech" |
| `05_infrastructure_network/PROOF_same_nameservers_foxmarketing_infiniteetech.png` | WHOIS proof: InfiniteeTech uses same nameservers as foxmarketing.cc |
| `04_historical_evidence/bestusaleads_homepage_2021_US_VOIP_numbers_wayback.png` | 2021 archive showing fake US (St. Louis) phone numbers |

---

## 📋 WHAT TO GIVE THE LAWYER

### Priority Documents (Hand These Over First)

1. **This README** — plain-English case overview
2. **`03_active_websites/foxmarketing_cc_FULL_SITE_timestamped.pdf`** — timestamped evidence of the live operation
3. **`02_physical_identity/pvtdomain_LAHORE_ADDRESS_phone_numbers.png`** — physical address and phones
4. **`02_physical_identity/bestusaleads_contact_PAKISTAN_PHONE_2023_archived.png`** — archived Pakistani phone number
5. **`06_social_profiles/linkedin_KARACHI_PAKISTAN_founded_2018.png`** — LinkedIn Pakistan confirmation
6. **`07_raw_investigation_data/MASTER_INVESTIGATION_REPORT.txt`** — complete technical findings

### For Technical Expert Witness
7. **`07_raw_investigation_data/`** — full folder of raw DNS, WHOIS, certificate transparency, and recon data
8. **`08_visualizations/operator_network_graph.png`** — printable network diagram for court display
9. **`05_infrastructure_network/`** — DNS records, WHOIS printouts, NS link proof

### For Demonstrating Scale (Pattern of Conduct)
10. **`04_historical_evidence/`** — shows operation running since at least 2013, continuous through 2026
11. LinkedIn "11–50 employees" + "7+ years experience" claim on foxmarketing.cc = deliberate, sustained operation

---

## ⚖️ LEGAL CONSIDERATIONS (Not Legal Advice)

The following laws may be relevant — confirm with your attorney:

| Law | Issue |
|-----|-------|
| **TCPA** (Telephone Consumer Protection Act) | Unsolicited telemarketing calls, using automated systems |
| **FTC Telemarketing Sales Rule** | Misrepresentation, offshore call centers fronting as US companies |
| **Do Not Call Registry** | foxmarketing.cc claims "100% DNC compliance" but should be verified |
| **State consumer protection laws** | Most states have their own telemarketing laws in addition to federal |

**Enforcement contacts to include in complaint:**
- **FTC**: ftc.gov/complaint
- **FCC**: fcc.gov/consumers/guides/filing-informal-complaint
- **State AG**: File in the state where calls were received
- **GoDaddy abuse** (foxmarketing.cc registrar): abuse@godaddy.com / 480-624-2505
- **OVHcloud abuse** (server host): abuse@ovh.net

---

## 🗺️ VISUALIZATION FILES

| File | Use |
|------|-----|
| `08_visualizations/operator_network_INTERACTIVE.html` | Open in any web browser — interactive, clickable, zoomable map |
| `08_visualizations/operator_network_graph.png` | Print-quality static image (1.2MB) |
| `08_visualizations/operator_network_graph.svg` | Vector format — scalable to any size, ideal for presentations |

---

*Investigation conducted using open-source intelligence (OSINT) tools: theHarvester, holehe, SpiderFoot, FinalRecon, DNS/WHOIS lookups, Certificate Transparency logs (crt.sh), and Internet Archive (Wayback Machine). All sources are publicly available records.*
