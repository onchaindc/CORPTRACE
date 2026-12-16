# CORPTRACE — miner fleet contracts, fixtures and receipts

**Telegraph Protocol Hackathon Season II · Miner / Provider Track**

CORPTRACE is the contract-and-evidence repository for the `nightshift-*` miner fleet: **18 registered miners serving 22 intents** on the Telegraph testnet, each returning sourced intelligence from a named upstream API or a direct protocol read. Every service is deterministic — no model-generated facts, no invented values, an explicit unavailable result when a source cannot answer.

This repository holds the artifacts the network registry is built from. The serving code lives in, and deploys from, the [NIGHTSHIFT repository](https://github.com/onchaindc/NIGHTSHIFT) at `https://nightshift-telegraph.vercel.app/api/miner/<route>`.

| Artifact | Path | What it proves |
|---|---|---|
| **Contract** | `miners/<slug>/miner.yaml` | The registration manifest the node validates: endpoint, params, `param_map`, signal mapping, output schema with the intent's scored fields, limits, cache |
| **Fixture** | `fixtures/<slug>___api_miner_<route>__<n>.json` | A captured live response from production: `{url, status, at, response}` |
| **Receipt** | `scores/raw_intent_<INTENT>.json`, `scores/SCORE_RECEIPTS.md` | The node's measured epoch results: score, rank, pool size, timestamp |

**ID namespaces (do not mix them).** The `914001`–`914018` values inside the YAML files are configuration ids. The live registration ids (`6226`–`6302`) were assigned by the node at registration and are the only ids it accepts — it rejects the `914xxx` namespace outright.

## Try it — three live reads

```bash
# 1. The fleet on the live node catalogue
curl -s "https://devnode.telegraphprotocol.com/api/miners" | python3 -m json.tool | head -40

# 2. Gas on a non-EVM chain — the 2026-12-16 coverage upgrade, native units
curl -s "https://nightshift-telegraph.vercel.app/api/miner/gas?query=What%20is%20the%20gas%20price%20on%20tron%20right%20now%3F"

# 3. Live FX — Coinbase feed, not the once-per-business-day ECB table
curl -s "https://nightshift-telegraph.vercel.app/api/miner/fx?base=USD&symbols=EUR"
```

Call 2 returns `verdict: ok`, `native_fee_value` / `native_fee_unit` (`100 SUN per energy unit`, read live from the chain parameters) and a null `gas_price_gwei` — a TRON fee is not a gwei number and the miner says so rather than inventing one. Call 3 returns `rates.EUR`, `live: true`, the source and the rate date; the contract is the same `rates.<quote>` shape the node scores.

Offline artifact checks:

```bash
python3 tools/validate_yaml.py miners/*/miner.yaml     # V2 closed-set schema checks
python3 tools/verify_upstream.py miners/*/miner.yaml   # named upstreams reachable
```

## Fleet manifest — 18 registered miners, 22 intents

| Miner | Reg. ID | Intent(s) | Scored field(s) | Upstream and fallback chain | Cache |
|---|---:|---|---|---|---|
| `nightshift-fx` | 6226 | `FX_NOW_EUR`, `FX_NOW_CAD`, `FX_NOW_SEK` | `rates.<quote>` | Coinbase exchange-rates (live) → open.er-api.com → Frankfurter/ECB | 30 s |
| `nightshift-cve` | 6227 | `CVE_LOOKUP_CVSS` | `score` (+`base_score`, `cvss_score`) | NVD API 2.0, CIRCL mirror fallback; retry ×2 | 1 h + 24 h SWR |
| `nightshift-stock` | 6228 | `STOCK_PRICE_US_EQUITY` | `price_usd`, `price` | Yahoo → Stooq → Nasdaq | 10 s + 60 s SWR |
| `nightshift-crypto` | 6236 | `CRYPTO_PRICE_USD` | `price` | Yahoo → Coinbase → Binance.US | 10 s |
| `nightshift-fx-convert` | 6237 | `CURRENCY_EXCHANGE_CONVERT` | `converted_amount` (+3 mirrors) | Frankfurter (ECB) | 10 s |
| `nightshift-weather` | 6239 | `WEATHER_CHECK_TEMPERATURE` | `temperature_c` | Open-Meteo + geocoding | 10 min |
| `nightshift-ssl` | 6241 | `SSL_VERIFICATION_CERT` | `verdict`, `chain_valid` | Direct `node:tls` handshake, no library proxy | 2 min |
| `nightshift-threat` | 6243 | `THREAT_INTELLIGENCE_INDICATOR` | `verdict` | GreyNoise community + DNS/RDAP context | 5 min |
| `nightshift-sports` | 6244 | `SPORTS_SCORE_GENERAL`, `GAME_RESULT_GENERAL` | `home_score`, `away_score` | ESPN public scoreboard, day walk-back ≤7 d | 15 s |
| `nightshift-ipgeo` | 6246 | `IP_GEOLOCATION_GENERAL` | `latitude`, `longitude` | ipwho.is → geojs → ip-api | 1 h |
| `nightshift-grammar` | 6247 | `GRAMMAR_SPELL_CHECK_GENERAL` | `corrections` | LanguageTool public API | 10 s |
| `nightshift-academic` | 6248 | `ACADEMIC_SEARCH_GENERAL` | `results[]` | OpenAlex (relevance, `type:article`) → Crossref → DBLP → Europe PMC | 10 min |
| `nightshift-tvl` | 6249 | `TVL_LOOKUP_GENERAL` | `tvl_usd` | DefiLlama pools/protocols API | 2 min |
| `nightshift-gas` | 6250 | `GAS_PRICE_GENERAL` | `gas_price_gwei` / `native_fee_value` | 22 EVM chains via `eth_gasPrice`+`eth_feeHistory`; Solana, TRON, Bitcoin native adapters — all via publicnode RPCs | 10 s |
| `nightshift-dns` | 6253 | `DNS_RECORD_LOOKUP_GENERAL` | `records` | Node resolver against system resolvers | 60 s |
| `nightshift-validator` | 6270 | `VALIDATOR_PERFORMANCE_VERIFY_GENERAL` | `effective_balance_eth` | Beacon-chain API (keyless, direct) | 2 min |
| `nightshift-netmonitor` | 6272 | `SERVER_UPTIME_MONITOR_GENERAL` | `state` | Timed DNS + HTTPS + certificate probe, root-cause hints | 20 s |
| `nightshift-research` | 6302 | `RESEARCH_QUERY_GENERAL`, `RESEARCH_SYNTHESIS_GENERAL` | `summary`, `findings[]` | Source-backed research pipeline, citation-verified (Hunyuan-assisted synthesis on a verified evidence ledger) | 60 s |

## Scoring snapshot — 2026-12-16, measured on the node

Latest score receipt per intent, as committed in [scores/score_receipts.json](scores/score_receipts.json) and summarized in [scores/SCORE_RECEIPTS.md](scores/SCORE_RECEIPTS.md):

| Intent | Miner | Score | Rank / pool | Epoch | Note |
|---|---|---:|---|---:|---|
| `CURRENCY_EXCHANGE_CONVERT` | `nightshift-fx-convert` | 1.0000 | 6 / 28 | 201 | |
| `SSL_VERIFICATION_CERT` | `nightshift-ssl` | 1.0000 | 7 / 30 | 201 | |
| `VALIDATOR_PERFORMANCE_VERIFY_GENERAL` | `nightshift-validator` | 1.0000 | 2 / 29 | 200 | |
| `DNS_RECORD_LOOKUP_GENERAL` | `nightshift-dns` | 1.0000 | 13 / 32 | 200 | rank reflects recency, not accuracy — the record is a perfect score |
| `RESEARCH_SYNTHESIS_GENERAL` | `nightshift-research` | 0.9957 | 1 / 22 | 201 | intent leader |
| `SERVER_UPTIME_MONITOR_GENERAL` | `nightshift-netmonitor` | 0.9965 | 5 / 24 | 200 | |
| `GAME_RESULT_GENERAL` | `nightshift-sports` | 0.9947 | 6 / 20 | 201 | |
| `IP_GEOLOCATION_GENERAL` | `nightshift-ipgeo` | 0.9920 | 2 / 19 | 200 | |
| `TVL_LOOKUP_GENERAL` | `nightshift-tvl` | 0.9766 | 1 / 29 | 200 | intent leader |
| `WEATHER_CHECK_TEMPERATURE` | `nightshift-weather` | 0.9375 | 3 / 40 | 201 | |
| `FX_NOW_EUR` | `nightshift-fx` | 0.9400 | 10 / 28 | 201 | pre-upgrade contract (Frankfurter still routed) |
| `CRYPTO_PRICE_USD` | `nightshift-crypto` | 0.9000 | 10 / 65 | 201 | |
| `RESEARCH_QUERY_GENERAL` | `nightshift-research` | 0.8894 | 5 / 35 | 201 | epoch-200 receipt was 0.9859 — inter-epoch judge variance |
| `GRAMMAR_SPELL_CHECK_GENERAL` | `nightshift-grammar` | 0.8066 | 4 / 20 | 200 | |
| `FX_NOW_SEK` | `nightshift-fx` | 0.7100 | 16 / 29 | 201 | pre-upgrade contract |
| `ACADEMIC_SEARCH_GENERAL` | `nightshift-academic` | 0.4484 | 12 / 22 | 200 | pre-upgrade contract |
| `CVE_LOOKUP_CVSS` | `nightshift-cve` | 0.2734 | 15 / 29 | 200 | pre-upgrade contract |
| `GAS_PRICE_GENERAL` | `nightshift-gas` | 0.0189 | 14 / 37 | 200 | pre-upgrade contract |
| `FX_NOW_CAD` | `nightshift-fx` | — | — | — | last receipt 0.87 (epoch 200); not re-scored in the latest window |
| `SPORTS_SCORE_GENERAL` | `nightshift-sports` | — | — | — | last receipt 0.0016 (epoch 200) — the receipt that triggered the fix; not re-scored since the upgrade |
| `STOCK_PRICE_US_EQUITY` | `nightshift-stock` | — | — | — | registered, active, 44 requests served; no spot-check epoch has scored this intent since registration |
| `THREAT_INTELLIGENCE_INDICATOR` | `nightshift-threat` | — | — | — | registered, active, 3 requests served; no score receipt yet |

Scores are per-intent receipts from different epochs — not a common cross-intent measure, and not stable across epochs: the same miner scores differently in epoch 200 vs 201 (research query 0.9859 → 0.8894) because spot-check questions and judge sampling vary. The intents marked "pre-upgrade contract" were last scored **before** the 2026-12-16 changes below reached production; the next scoring epochs are the measurement of those changes. The committed receipts files are the canonical snapshot; this table summarizes them.

## The 2026-12-16 upgrade — evidence, then fixes

The deployment's activity log (`GET /api/miners/activity`) records every spot-check question the node's evaluators asked. Reading that log against the epoch scores identified five measurable mismatches between what the judge asks and what the miners answered; each was fixed on evidence, not guesswork.

**`nightshift-gas` — 0.0189.** The evaluator's bank asks *"What is the gas price on tron right now?"* and *"…on solana…"*; the old 8-chain map answered `chain_not_supported` on both, and word-substring matching made chain detection fragile. Now: 22 EVM chains (every new RPC verified live before being added) plus three honest non-EVM adapters — Solana (protocol-fixed 5000 lamports/signature + live median prioritization fee), TRON (`getEnergyFee` in SUN from the chain parameters), Bitcoin (`estimatesmartfee` in sat/vB) — with `native_fee_value`/`native_fee_unit` on the record and `gas_price_gwei` left null for non-EVM chains. Chain names match on word boundaries.

**`nightshift-sports` — 0.0016 on `SPORTS_SCORE_GENERAL`** (while `GAME_RESULT_GENERAL` scored 0.9998). The judge asked *"current score in the Manchester United vs. Liverpool match"*; only the first keyword (`liverpool`) was used for matching, so the scheduled *Tottenham @ Liverpool* game was returned as the answer to a question about a different fixture. Now: a question naming two teams matches only head-to-head games covering **both**; when nothing is live or upcoming, the most recent finished meeting within 7 days is answered and labelled as such; a no-match refusal now names the next fixture involving either team instead of returning an empty verdict.

**`nightshift-cve` — 0.2734.** The judge's template is *"What is the CVSS v3 base score of CVE-…? Also supply the affected products and a short description."* The score, vector and description were exact, but NVD's CPE configurations were never read — the affected-products half of every question was silently unmet. Now the same NVD record is parsed for `affected_products` (deduped vendor-product pairs), `cwe_ids`, `references` and `last_modified`, and the answer sentence carries them.

**`nightshift-academic` — 0.4484.** The answer named one paper; the reference answers list several. Crossref's relevance ranking is weak for "find papers about X" queries, and judge phrasings carry recency noise (*"right now (2026)"*) straight into the search. Now: OpenAlex first (relevance-ranked, `type:article` as the peer-reviewed proxy), Crossref/DBLP/Europe PMC fallbacks retained, noise stripped before search, and the answer lists all five returned papers with venue, year and DOI.

**`nightshift-fx` — 0.92 / 0.87 / 0.71.** The registration pointed at `api.frankfurter.dev` directly, so "right now" questions were answered from the ECB reference table, published once per business day — a Monday-morning question was answered with a weekend-stale fix. A new live route (`/api/miner/fx`) serves the same `rates.<quote>` contract from continuously-updated keyless feeds (Coinbase first, open.er-api.com second, Frankfurter as the dated last resort), with `source`, `rate_date` and `live` always on the record. **The contract re-point is prepared here but requires re-registration through the node's console** — the node does not re-fetch the GitHub YAML on change (verified: `updated_at` unchanged, no update endpoint); until then the node still routes to Frankfurter.

Serving-code commits: [`e0d4bf3`](https://github.com/onchaindc/NIGHTSHIFT/commit/e0d4bf3) + [`8d9abb1`](https://github.com/onchaindc/NIGHTSHIFT/commit/8d9abb1) (typecheck clean, test suite 1067 passed / 8 skipped, deployed and verified live per route). Contract commits in this repository: `2142c51…506caed` (all five YAMLs pass `tools/validate_yaml.py` V2 checks). Fixtures and score receipts committed here are captured from production post-upgrade.

## Contract format

Each `miners/<slug>/miner.yaml` is the registration artifact the node validates:

- `endpoints[]` — path, method, `external_path`, and `params` grouped by location (`query` → `required` / `optional`), with `param_map` naming which declared parameter the node sends for each intent slot. A verbatim-question parameter is declared where the intent's evaluator passes one.
- `semantics.signal_mapping` — which response fields carry `confidence`, the verdict label and the reason.
- `output_schema` — every response field with its type; the intent's **scored fields** are called out in their descriptions (`SCORED FIELD:`). The evaluator grades these fields against its reference answers.
- `limitations` — machine-readable request constraints (max value lengths, rate windows).
- `cache_ttl_sec`, `rate_limit_per_sec`, `circuit_threshold`, `circuit_cooldown_seconds` — the node's routing guarantees.

`tools/validate_yaml.py` enforces the V2 closed-set schema (every value must be one the node accepts); `tools/gen_miner_yamls.py` regenerates the fleet YAMLs from the endpoint implementations; `tools/verify_upstream.py` checks each named upstream is reachable.

## Honesty discipline

The fleet's contract with consumers is that a wrong answer costs more than an absent one:

- An unavailable source returns HTTP 200 with `available: false` and a typed verdict (`upstream_error`, `chain_not_supported`, `team_not_playing`, `not_found_in_nvd`) — never a guessed value dressed as a success.
- Honest negatives are part of the surface: a fabricated CVE id returns `not_found_in_nvd`; a score question about a sport with no game returns a refusal that names the next fixture, not a 0-0.
- Every record carries its source and its read time (`source`, `retrieved_at`, `rate_date`, `as_of`), so staleness is visible on the response, not hidden behind it.
- Non-metric answers are not converted to make a field non-null: a TRON fee is reported in SUN with `gas_price_gwei: null`.

Weak scores are published alongside strong ones — the receipts in [scores/](scores/) include every intent, including the 0.0016 that triggered the sports fix.

## Verify locally

```bash
python3 tools/validate_yaml.py miners/*/miner.yaml
python3 tools/verify_upstream.py miners/*/miner.yaml
```

These validate the repository artifacts and their upstreams. They do not replace checking live activation and scoring on the node — the network is authoritative.

## Live network endpoints

- `GET https://devnode.telegraphprotocol.com/api/miners` — live miner catalogue.
- `GET https://devnode.telegraphprotocol.com/api/miners?intent=<INTENT>` — per-intent roster with `scores[]`.
- `GET https://devnode.telegraphprotocol.com/api/miners/<registration-id>` — per-miner record (`yaml_url`, `yaml_hash`, validation states).
- `GET https://devnode.telegraphprotocol.com/epochs` — scoring epochs (epoch id, score counts, miner counts).
- `GET https://devnode.telegraphprotocol.com/engine/v1/intents/<INTENT>/miners` — per-intent miner list and ranking.
- `GET https://nightshift-telegraph.vercel.app/api/miners/activity` — the deployment's execution log: what the evaluators asked and what the fleet answered.

Treat committed receipts as timestamped evidence, not a guarantee that future epochs will match.

## Additional implemented services (contracts defined here, not registered)

Ten further specialists are implemented, YAML-validated and verified live at their production endpoints. Their contracts are in `miners/` and their serving routes are deployed; they hold no node registration — registration is a separate governance action, and the node rejects YAML config ids, so no registration id is quoted for them.

| Miner | YAML config ID | Intent | Upstream |
|---|---:|---|---|
| `nightshift-package` | 914019 | `PACKAGE_SUPPLY_RISK_CHECK` | npm/PyPI registries + OSV.dev |
| `nightshift-domain` | 914020 | `URL_SAFE_GENERAL` | RDAP + OpenPhish + URLhaus |
| `nightshift-wallet` | 914021 | `SANCTIONS_SCREENING_MATCH_GENERAL` | OFAC SDN list (SDN.CSV + ALT.CSV aliases) |
| `nightshift-site` | 914022 | `SITE_STRUCTURE_VERIFY` | OpenStreetMap via Nominatim |
| `nightshift-event` | 914023 | `EVENT_HAZARD_VERIFY` | USGS + Open-Meteo archive + NASA EONET |
| `nightshift-fleet` | 914024 | `AIRCRAFT_MOVEMENT_CHECK` | adsb.lol community network |
| `nightshift-filing` | 914025 | `REGULATORY_FILING_MONITOR_GENERAL` | SEC EDGAR (currently rate-blocks datacenter egress; fails closed with `upstream_error`) |
| `nightshift-recall` | 914026 | `PRODUCT_RECALL_CHECK` | openFDA + CPSC |
| `nightshift-review` | 914027 | `APP_REVIEW_SIGNAL_CHECK` | Apple iTunes Search API |
| `nightshift-patent` | 914028 | `PATENT_STATUS_VERIFY` | PatentsView (honest refusal until a key is configured) |

## Repository layout

```
miners/<slug>/miner.yaml   # registration artifact: endpoint, params, schemas, limits
resolver/                  # self-hosted resolver pattern (TypeScript), cve + stock reference
tools/                     # gen_miner_yamls.py, validate_yaml.py, verify_upstream.py, patch_legacy_yamls.py
fixtures/                  # captured live production responses, {url, status, at, response}
scores/                    # node-measured receipts: SCORE_RECEIPTS.md, score_receipts.json, raw_intent_*.json
BUILD.md                   # registration manifest, id namespaces, operations runbook
X_POSTS.md                 # public update drafts
```

## License

MIT — see [LICENSE](LICENSE).
