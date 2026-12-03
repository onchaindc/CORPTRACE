# CORPTRACE — Telegraph Miner Track

**Telegraph Protocol Hackathon Season II · Miner / Provider Track**

CORPTRACE operates **18 registered, active miners serving 22 intents** on the Telegraph testnet, plus a ten-specialist expansion (config ids 914019-914028) whose YAML manifests, endpoint routes and live endpoint verification are shipped and whose node registration is pending — the fleet's code is 28 miners; the on-chain registry still shows 18. Each miner returns sourced intelligence from a named upstream API or direct protocol source. The services are deterministic: no model-generated facts, no invented values, and explicit unavailable results when a source has no answer.

The registry identifiers below are the live Telegraph registration IDs. The `914001`–`914018` values inside the YAML files are configuration IDs, not on-chain registration IDs.

## Try it in 60 seconds

No key, no install — two live reads against production:

```bash
# 1. The fleet on the live node catalogue (18 registered miners):
curl -s https://devnode.telegraphprotocol.com/api/miners | python3 -m json.tool | head -40

# 2. A live specialist screen — canonical SANCTIONS_SCREENING_MATCH_GENERAL:
curl -s "https://nightshift-telegraph.vercel.app/api/miner/wallet?name=LAZARUS%20GROUP"
```

The second call returns the verdict (`verdict: sanctions_match`, `matched: true`, `match_score: 1`), the named upstream (`sources: ["OFAC SDN list (SDN.CSV + ALT.CSV aliases, treasury.gov, keyless)"]`), and the answer time (`as_of`) — the shape every CORPTRACE answer ships: named source, timestamp, scored fields, no invented values.

Repo-side checks (artifacts and their upstreams, offline):

```bash
python3 tools/validate_yaml.py miners/*/miner.yaml
python3 tools/verify_upstream.py miners/*/miner.yaml
```

## Live network footprint

Status and scoring snapshot: **2 December 2026**. The captured registry receipts identify all 18 registrations as `active`. Fifteen miners had at least one score receipt in the captured epochs; three were active but had not yet appeared in a scored epoch.

| Miner | Live registration ID | YAML config ID | Intent(s) |
|---|---:|---:|---|
| `nightshift-fx` | 6226 | 914001 | `FX_NOW_EUR`, `FX_NOW_CAD`, `FX_NOW_SEK` |
| `nightshift-cve` | 6227 | 914002 | `CVE_LOOKUP_CVSS` |
| `nightshift-stock` | 6228 | 914003 | `STOCK_PRICE_US_EQUITY` |
| `nightshift-crypto` | 6236 | 914004 | `CRYPTO_PRICE_USD` |
| `nightshift-fx-convert` | 6237 | 914005 | `CURRENCY_EXCHANGE_CONVERT` |
| `nightshift-weather` | 6239 | 914006 | `WEATHER_CHECK_TEMPERATURE` |
| `nightshift-ssl` | 6241 | 914007 | `SSL_VERIFICATION_CERT` |
| `nightshift-threat` | 6243 | 914008 | `THREAT_INTELLIGENCE_INDICATOR` |
| `nightshift-sports` | 6244 | 914009 | `SPORTS_SCORE_GENERAL`, `GAME_RESULT_GENERAL` |
| `nightshift-ipgeo` | 6246 | 914010 | `IP_GEOLOCATION_GENERAL` |
| `nightshift-grammar` | 6247 | 914011 | `GRAMMAR_SPELL_CHECK_GENERAL` |
| `nightshift-academic` | 6248 | 914012 | `ACADEMIC_SEARCH_GENERAL` |
| `nightshift-tvl` | 6249 | 914013 | `TVL_LOOKUP_GENERAL` |
| `nightshift-gas` | 6250 | 914014 | `GAS_PRICE_GENERAL` |
| `nightshift-dns` | 6253 | 914015 | `DNS_RECORD_LOOKUP_GENERAL` |
| `nightshift-research` | 6302 | 914016 | `RESEARCH_QUERY_GENERAL`, `RESEARCH_SYNTHESIS_GENERAL` |
| `nightshift-netmonitor` | 6272 | 914017 | `SERVER_UPTIME_MONITOR_GENERAL` |
| `nightshift-validator` | 6270 | 914018 | `VALIDATOR_PERFORMANCE_VERIFY_GENERAL` |

## Pending registration — the specialist expansion (28-miner fleet)

The ten specialists below are implemented, YAML-validated and verified live at their production endpoints on 3 December 2026; the node assigns their registration ids at registration. Do not quote a registration id for them until the registry receipt exists. Three of them are re-pointed to the network's canonical intents so registration validation can pass — `nightshift-wallet` → `SANCTIONS_SCREENING_MATCH_GENERAL`, `nightshift-filing` → `REGULATORY_FILING_MONITOR_GENERAL`, `nightshift-domain` → `URL_SAFE_GENERAL` — and their serving routes are deployed on NIGHTSHIFT at `c86264b` + `a93519f` (the SDN.CSV column-2 name fix, verified against the live file). One upstream caveat: SEC currently rate-blocks datacenter egress for EDGAR reads, so `nightshift-filing` fails closed with `upstream_error` until that window clears.

| Miner | Live registration ID | YAML config ID | Intent(s) | Upstream |
|---|---:|---:|---|---|
| `nightshift-package` | pending | 914019 | `PACKAGE_SUPPLY_RISK_CHECK` | npm/PyPI registries + OSV.dev |
| `nightshift-domain` | pending | 914020 | `URL_SAFE_GENERAL` | RDAP + OpenPhish + URLhaus |
| `nightshift-wallet` | pending | 914021 | `SANCTIONS_SCREENING_MATCH_GENERAL` | OFAC SDN list |
| `nightshift-site` | pending | 914022 | `SITE_STRUCTURE_VERIFY` | OpenStreetMap via Nominatim |
| `nightshift-event` | pending | 914023 | `EVENT_HAZARD_VERIFY` | USGS + Open-Meteo archive + NASA EONET |
| `nightshift-fleet` | pending | 914024 | `AIRCRAFT_MOVEMENT_CHECK` | adsb.lol community network |
| `nightshift-filing` | pending | 914025 | `REGULATORY_FILING_MONITOR_GENERAL` | SEC EDGAR |
| `nightshift-recall` | pending | 914026 | `PRODUCT_RECALL_CHECK` | openFDA + CPSC |
| `nightshift-review` | pending | 914027 | `APP_REVIEW_SIGNAL_CHECK` | Apple iTunes Search API |
| `nightshift-patent` | pending | 914028 | `PATENT_STATUS_VERIFY` | PatentsView (free key; honest refusal until configured) |

The exact score receipts, epochs, ranks, pool sizes, timestamps and request counts are in [scores/SCORE_RECEIPTS.md](scores/SCORE_RECEIPTS.md), with the machine-readable snapshot in [scores/score_receipts.json](scores/score_receipts.json). Three active miners had no score in that snapshot: `nightshift-stock`, `nightshift-threat` and `nightshift-netmonitor`. No score is inferred for them.

### Selected measured results

| Miner / intent | Epoch | Score | Rank / pool |
|---|---:|---:|---:|
| `nightshift-academic` / `ACADEMIC_SEARCH_GENERAL` | 102 | 0.9719 | 2 / 21 |
| `nightshift-crypto` / `CRYPTO_PRICE_USD` | 102 | 0.9775 | 18 / 65 |
| `nightshift-fx-convert` / `CURRENCY_EXCHANGE_CONVERT` | 101 | 1.0000 | 5 / 28 |
| `nightshift-fx` / `FX_NOW_SEK` | 102 | 1.0000 | 7 / 28 |
| `nightshift-ssl` / `SSL_VERIFICATION_CERT` | 102 | 1.0000 | 9 / 29 |
| `nightshift-weather` / `WEATHER_CHECK_TEMPERATURE` | 102 | 0.9375 | 10 / 39 |

These are per-intent network scores, not a combined CORPTRACE score. Several other intents currently score materially lower; the complete receipt table is published rather than selectively presenting only strong results.

## Receipts and sources

Every answer and every score can be re-checked without trusting CORPTRACE:

- **Per answer.** Each miner response names its upstream (`sources`), carries the read/snapshot time (`as_of`, `retrieved_at`, `list_checked_at`) and the canonical scored fields (`matched`, `match_score`, `summary`). When a source cannot answer, the miner returns an explicit unavailable result (`available: false`, `upstream_error`) — an honest abstention, never a guess.
- **Per fleet.** Captured score receipts — epoch, score, rank, pool size, request count, timestamp — are committed under [scores/](scores/) ([SCORE_RECEIPTS.md](scores/SCORE_RECEIPTS.md) and [score_receipts.json](scores/score_receipts.json)), including the weak scores, not just the flattering ones.
- **Per endpoint.** The serving routes live in the open [NIGHTSHIFT repository](https://github.com/onchaindc/NIGHTSHIFT); any answer above can be re-derived with the curl in [Try it in 60 seconds](#try-it-in-60-seconds) or the node's per-intent miner list.

## What the miners do

| Capability | Upstream / method |
|---|---|
| FX rates and conversion | [Frankfurter](https://frankfurter.dev), ECB reference data |
| CVE and CVSS | [NVD API 2.0](https://services.nvd.nist.gov) |
| US equities | Yahoo Finance, Nasdaq and Stooq fallbacks |
| Crypto prices | Yahoo Finance, Coinbase and Binance.US fallbacks |
| Weather | [Open-Meteo](https://open-meteo.com) with geocoding |
| TLS certificate verification | Direct TLS handshake |
| Threat intelligence | [GreyNoise](https://greynoise.io), DNS and RDAP |
| Sports scores and results | ESPN public scoreboard |
| IP geolocation | ipwho.is, geojs and ip-api fallbacks |
| Grammar and spelling | [LanguageTool](https://languagetool.org) |
| Academic search | Crossref, DBLP and Europe PMC |
| TVL | [DefiLlama](https://defillama.com) |
| Gas prices | Direct public chain RPCs |
| DNS records | Node DNS resolver |
| Research query and synthesis | Source-backed research pipeline |
| Server uptime | Direct endpoint availability checks |
| Validator performance | Network and validator performance sources |

## Architecture

Two implementation patterns are used, selected per intent:

1. **Direct upstream proxy.** Where the upstream response already matches the intent contract, the miner maps the request directly to that source.
2. **Self-hosted resolver.** Where extraction, normalization or fallback logic is required, the miner calls a deployed resolver that queries upstream sources and returns the declared response shape.

The resolver implementations for CVE and stock are included in [resolver/](resolver/) and deployed through the [NIGHTSHIFT](https://github.com/onchaindc/NIGHTSHIFT) production app.

## Repository layout

```
miners/<slug>/miner.yaml   # registration artifact and intent schemas
resolver/                  # self-hosted TypeScript resolver implementations
tools/                     # YAML validation and upstream verification
fixtures/                  # saved upstream responses
scores/                    # captured network scoring receipts and raw snapshots
BUILD.md                   # live registration manifest and operations runbook
X_POSTS.md                 # public update drafts
```

## Verify locally

```bash
python3 tools/validate_yaml.py miners/*/miner.yaml
python3 tools/verify_upstream.py miners/*/miner.yaml
```

These checks validate the repository artifacts and their upstreams. They do not replace checking live activation and scoring on Telegraph.

## Live network verification

The live miner catalogue is authoritative for current activation state. The Telegraph docs describe these read endpoints:

- `GET https://devnode.telegraphprotocol.com/api/miners` — live miner catalogue.
- `GET https://devnode.telegraphprotocol.com/engine/v1/intents/<INTENT>/miners` — per-intent miner list and ranking.
- `GET https://devnode.telegraphprotocol.com/leaderboard/miners` — miner leaderboard.
- `GET https://devnode.telegraphprotocol.com/miner-status?miner=<slug>` — per-miner epoch status.

Use the live catalogue for current status; treat committed score receipts as timestamped evidence, not a guarantee that future epochs will match.

## License

MIT — see [LICENSE](LICENSE).
