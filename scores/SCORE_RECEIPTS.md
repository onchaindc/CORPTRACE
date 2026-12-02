# Miner score receipts (measured on the live node)

Source: `https://devnode.telegraphprotocol.com/api/miners?intent=<INTENT>` — the registry's per-intent `scores[]` field 
(epoch id, rank, score, scored_at). Raw per-intent registry snapshots are kept alongside 
this file (`raw_intent_<INTENT>.json`) so every number below can be re-derived.

These are the node's measured epoch results for the 18 registered nightshift miners.
No self-reported numbers are used.

| Miner (id) | Intent | Epoch | Rank / pool | Score | Scored at | Req served |
|---|---|---|---|---|---|---|
| nightshift-academic (6248) | ACADEMIC_SEARCH_GENERAL | 102 | 2 / 21 | 0.9719 | 2026-12-02T15:24:21.439838Z | 7 |
| nightshift-crypto (6236) | CRYPTO_PRICE_USD | 102 | 18 / 65 | 0.9775 | 2026-12-02T14:27:00.009853Z | 49 |
| nightshift-cve (6227) | CVE_LOOKUP_CVSS | 100 | 10 / 26 | 0.133025 | 2026-12-02T10:14:05.941435Z | 4 |
| nightshift-dns (6253) | DNS_RECORD_LOOKUP_GENERAL | 102 | 6 / 30 | 0.084 | 2026-12-02T14:41:19.195477Z | 12 |
| nightshift-fx (6226) | FX_NOW_EUR | 102 | 17 / 28 | 0.77 | 2026-12-02T14:24:25.347396Z | 3 |
| nightshift-fx (6226) | FX_NOW_SEK | 102 | 7 / 28 | 1 | 2026-12-02T14:24:25.000875Z | 3 |
| nightshift-fx-convert (6237) | CURRENCY_EXCHANGE_CONVERT | 101 | 5 / 28 | 1 | 2026-12-02T11:25:23.270993Z | None |
| nightshift-gas (6250) | GAS_PRICE_GENERAL | 102 | 13 / 36 | 0.0504 | 2026-12-02T14:33:29.375052Z | 3 |
| nightshift-grammar (6247) | GRAMMAR_SPELL_CHECK_GENERAL | 102 | 10 / 20 | 0.0634 | 2026-12-02T15:17:26.102372Z | 5 |
| nightshift-ipgeo (6246) | IP_GEOLOCATION_GENERAL | 102 | 6 / 19 | 0.209 | 2026-12-02T14:37:14.084262Z | 3 |
| nightshift-research (6302) | RESEARCH_QUERY_GENERAL | 102 | 9 / 33 | 0.0731 | 2026-12-02T15:01:38.544316Z | 14 |
| nightshift-research (6302) | RESEARCH_SYNTHESIS_GENERAL | 102 | 9 / 21 | 0.0787 | 2026-12-02T15:09:58.707992Z | 14 |
| nightshift-sports (6244) | GAME_RESULT_GENERAL | 102 | 6 / 19 | 0.0001 | 2026-12-02T14:57:05.626059Z | 2 |
| nightshift-sports (6244) | SPORTS_SCORE_GENERAL | 102 | 10 / 17 | 0.0597 | 2026-12-02T15:47:01.453525Z | 2 |
| nightshift-ssl (6241) | SSL_VERIFICATION_CERT | 102 | 9 / 29 | 1 | 2026-12-02T14:26:40.903802Z | 1 |
| nightshift-tvl (6249) | TVL_LOOKUP_GENERAL | 102 | 12 / 28 | 0.0402 | 2026-12-02T15:21:11.044Z | 2 |
| nightshift-validator (6270) | VALIDATOR_PERFORMANCE_VERIFY_GENERAL | 102 | 10 / 27 | 0.0791 | 2026-12-02T15:48:03.111721Z | 13 |
| nightshift-weather (6239) | WEATHER_CHECK_TEMPERATURE | 102 | 10 / 39 | 0.9375 | 2026-12-02T14:26:11.011658Z | 2 |

Miners registered but not yet scored in any fetched epoch:

- nightshift-stock (6228) — intents: STOCK_PRICE_US_EQUITY
- nightshift-threat (6243) — intents: THREAT_INTELLIGENCE_INDICATOR
- nightshift-netmonitor (6272) — intents: SERVER_UPTIME_MONITOR
