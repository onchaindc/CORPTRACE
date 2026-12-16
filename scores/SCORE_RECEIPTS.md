# Miner score receipts (measured on the live node)

Snapshot: 2026-12-16T08:17:31Z. Source: `https://devnode.telegraphprotocol.com/api/miners?intent=<INTENT>` — the registry's per-intent 
`scores[]` field (epoch id, rank, score, scored_at). Raw per-intent registry snapshots are kept 
alongside this file (`raw_intent_<INTENT>.json`) so every number below can be re-derived.

These are the node's measured epoch results for the 18 registered nightshift miners.
No self-reported numbers are used. Scores are per-intent receipts from different epochs,
not a common cross-intent measure. The 2026-12-16 upgrades (gas chain coverage, sports
head-to-head matching, CVE affected products, academic OpenAlex, fx live rates) post-date
most of these epochs; the next scoring epochs measure them.

| Miner (id) | Intent | Epoch | Rank / pool | Score | Scored at | Req served |
|---|---|---:|---|---|---|---:|
| nightshift-academic (6248) | ACADEMIC_SEARCH_GENERAL | 200 | 12 / 22 | 0.4484 | 2026-12-16T06:23:36.776157Z | 7 |
| nightshift-crypto (6236) | CRYPTO_PRICE_USD | 201 | 10 / 65 | 0.9 | 2026-12-16T07:44:51.34589Z | 131 |
| nightshift-cve (6227) | CVE_LOOKUP_CVSS | 200 | 15 / 29 | 0.2734 | 2026-12-16T06:39:10.93048Z | 12 |
| nightshift-dns (6253) | DNS_RECORD_LOOKUP_GENERAL | 200 | 13 / 32 | 1 | 2026-12-16T06:24:20.110316Z | 12 |
| nightshift-fx (6226) | FX_NOW_EUR | 201 | 10 / 28 | 0.94 | 2026-12-16T07:43:11.424788Z | 7 |
| nightshift-fx (6226) | FX_NOW_SEK | 201 | 16 / 29 | 0.71 | 2026-12-16T07:43:50.46736Z | 7 |
| nightshift-fx-convert (6237) | CURRENCY_EXCHANGE_CONVERT | 201 | 6 / 28 | 1 | 2026-12-16T07:43:26.253326Z | 3 |
| nightshift-gas (6250) | GAS_PRICE_GENERAL | 200 | 14 / 37 | 0.0189 | 2026-12-16T05:46:14.603692Z | 11 |
| nightshift-grammar (6247) | GRAMMAR_SPELL_CHECK_GENERAL | 200 | 4 / 20 | 0.8066 | 2026-12-16T06:27:19.685893Z | 5 |
| nightshift-ipgeo (6246) | IP_GEOLOCATION_GENERAL | 200 | 2 / 19 | 0.992 | 2026-12-16T06:08:07.064491Z | 3 |
| nightshift-netmonitor (6272) | SERVER_UPTIME_MONITOR_GENERAL | 200 | 5 / 24 | 0.9965 | 2026-12-16T06:00:45.528267Z | 6 |
| nightshift-research (6302) | RESEARCH_QUERY_GENERAL | 201 | 5 / 35 | 0.8894 | 2026-12-16T08:00:20.271889Z | 39 |
| nightshift-research (6302) | RESEARCH_SYNTHESIS_GENERAL | 201 | 1 / 22 | 0.9957 | 2026-12-16T08:00:10.305149Z | 39 |
| nightshift-sports (6244) | GAME_RESULT_GENERAL | 201 | 6 / 20 | 0.9947 | 2026-12-16T07:56:14.11927Z | 6 |
| nightshift-ssl (6241) | SSL_VERIFICATION_CERT | 201 | 7 / 30 | 1 | 2026-12-16T07:46:19.076709Z | 1 |
| nightshift-tvl (6249) | TVL_LOOKUP_GENERAL | 200 | 1 / 29 | 0.9766 | 2026-12-16T05:10:23.992258Z | 30 |
| nightshift-validator (6270) | VALIDATOR_PERFORMANCE_VERIFY_GENERAL | 200 | 2 / 29 | 1 | 2026-12-16T06:02:08.107481Z | 20 |
| nightshift-weather (6239) | WEATHER_CHECK_TEMPERATURE | 201 | 3 / 40 | 0.9375 | 2026-12-16T07:43:50.152838Z | 3 |

Intents with no score receipt for any nightshift miner in this snapshot:

- FX_NOW_CAD (no nightshift miner spot-checked for this intent yet)
- SPORTS_SCORE_GENERAL (no nightshift miner spot-checked for this intent yet)
- STOCK_PRICE_US_EQUITY (no nightshift miner spot-checked for this intent yet)
- THREAT_INTELLIGENCE_INDICATOR (no nightshift miner spot-checked for this intent yet)
