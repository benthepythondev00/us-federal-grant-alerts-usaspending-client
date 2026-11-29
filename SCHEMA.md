# GrantPulse — Output Schema Reference

All opportunities are ingested daily from Grants.gov (`search2` + `fetchOpportunity`) and enriched with agency-level historical funding benchmarks from USAspending.gov (`toptier_agencies`).

| Field | Type | Description |
| --- | --- | --- |
| `opportunity_id` | `string` | Official Grants.gov opportunity ID |
| `opportunity_number` | `string` | Notice of Funding Opportunity (NOFO) number |
| `title` | `string` | Solicitation title |
| `agency_name` | `string` | Awarding federal agency |
| `category_name` | `string` | Funding activity category (e.g., Health, Science & Technology, Energy) |
| `eligibility_tags` | `string` | Semicolon-delimited normalized tags (`nonprofit-501c3`, `small-business-sbir`, `state-local-gov`, `higher-ed`, `healthcare`, `tribal`) |
| `award_ceiling_usd` | `number` | Maximum award ceiling in USD |
| `award_floor_usd` | `number` | Minimum award floor in USD |
| `agency_historical_median_usd` | `number` | Historical agency funding benchmark from USAspending.gov |
| `open_date` | `YYYY-MM-DD` | Posting date |
| `close_date` | `YYYY-MM-DD` | Application deadline (blank if rolling) |
| `official_url` | `URL` | Direct link to the official Grants.gov NOFO |

Live explorer & daily alert plans: [https://grants.listingrail.com](https://grants.listingrail.com)
