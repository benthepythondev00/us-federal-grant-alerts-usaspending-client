# US Federal Grant Alerts & USAspending Client (Python + Grants.gov Guide)

[![Live Explorer](https://img.shields.io/badge/Live_Explorer-grants.listingrail.com-10b981)](https://grants.listingrail.com)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Zero-dependency Python 3 client, `curl` recipes, and eligibility guide for querying **open US federal grants** from **Grants.gov** (`search2`), enriching them with historical agency funding benchmarks from **USAspending.gov** (`toptier_agencies`), and exporting structured CSV/JSON feeds via **GrantPulse**.

- **Live Grant Explorer & Directory:** [https://grants.listingrail.com](https://grants.listingrail.com)
- **Free 25-Row Live CSV Export (no signup):** [https://grants.listingrail.com/api/grants/export.csv](https://grants.listingrail.com/api/grants/export.csv)
- **Detailed Comparison (vs Instrumentl & HigherGov):** [https://grants.listingrail.com/vs/instrumentl-highergov-alternative](https://grants.listingrail.com/vs/instrumentl-highergov-alternative)

---

## Eligibility Reference

| Applicant Type | GrantPulse Directory | Eligibility Filter Tag |
| --- | --- | --- |
| **501(c)(3) Nonprofits** | [/grants/501c3-nonprofits](https://grants.listingrail.com/grants/501c3-nonprofits) | `nonprofit-501c3` |
| **Small Business & SBIR/STTR** | [/grants/small-business-sbir](https://grants.listingrail.com/grants/small-business-sbir) | `small-business-sbir` |
| **State & Local Gov (SLED)** | [/grants/state-local-government](https://grants.listingrail.com/grants/state-local-government) | `state-local-gov` |
| **Higher Education / Universities** | [/grants/higher-education](https://grants.listingrail.com/grants/higher-education) | `higher-ed` |
| **Healthcare & Clinical Orgs** | [/grants/healthcare-organizations](https://grants.listingrail.com/grants/healthcare-organizations) | `healthcare` |

---

## Quick Start (Python 3 — Zero External Dependencies)

```bash
# 1. Query Grants.gov search2 API directly for posted grants
python3 grant_client.py grants-gov --keyword "clean energy" --rows 10

# 2. Query USAspending.gov top-tier agency funding benchmarks directly
python3 grant_client.py usaspending --limit 10

# 3. Query GrantPulse enriched live search API (Grants.gov + USAspending medians)
python3 grant_client.py search --eligibility nonprofit-501c3 --limit 15

# 4. Export live CSV (25 rows free; up to 5,000 rows with GRANTPULSE_API_KEY)
python3 grant_client.py export-csv --eligibility small-business-sbir --out sbir_grants.csv
```

## Quick Start (`curl`)

```bash
# Live enriched JSON search (closing soonest first)
curl -s "https://grants.listingrail.com/api/grants?eligibility=nonprofit-501c3&sort=close_date&limit=10" | python3 -m json.tool

# Free 25-row CSV export (unlimited up to 5,000 rows with X-API-Key header)
curl -sL "https://grants.listingrail.com/api/grants/export.csv?eligibility=small-business-sbir" -o sbir-grants.csv
```

See [`examples/curl_examples.sh`](examples/curl_examples.sh) and [`SCHEMA.md`](SCHEMA.md) for full details.

---

## Factual Comparison: GrantPulse vs Instrumentl vs HigherGov

| Feature | [GrantPulse](https://grants.listingrail.com) | Instrumentl | HigherGov |
| --- | --- | --- | --- |
| **Starting Price** | **$79/mo** Solo / **$149/mo** Team (5 seats) | $349/mo monthly ($299/mo billed annually) | $500–$2,500+/yr annual contract |
| **Contract Lock-In** | **Month-to-month** via Stripe; cancel anytime | Discounted rate requires annual commitment | Annual lock-in |
| **CSV / JSON / API Exports** | **Unlimited exports** + REST API + webhooks | UI-first grant tracker & reports | Export tiers vary by plan |
| **Data Sources** | Daily Grants.gov + USAspending.gov agency medians | Private foundations (990s) + federal/state | SAM.gov federal contracts + grants |
| **Free Live Sample** | [Instant 25-row CSV](https://grants.listingrail.com/api/grants/export.csv) + live public search | 14-day trial | Limited preview / demo |

Read the full comparison and FAQ: [GrantPulse vs Instrumentl vs HigherGov](https://grants.listingrail.com/vs/instrumentl-highergov-alternative).

---

## License

MIT
