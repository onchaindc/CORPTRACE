# CORPTRACE — live registration manifest and operations runbook

**Last captured status: 19 December 2026.** CORPTRACE has 20 registered miners, all `active` in the registry receipts: the original 18 plus nightshift-filing (id 6325) and nightshift-domain (id 6326), which passed node registration on 2026-12-19 and already carry epoch-229 leaderboard receipts (filing: REGULATORY_FILING_MONITOR_GENERAL rank 2, score 0.5003; domain: URL_SAFE_GENERAL rank 5, score 0.8408 — see [scores/leaderboard-epoch229-19dec2026.json](scores/leaderboard-epoch229-19dec2026.json)). On 2026-12-16 five miners were upgraded on evidence from the node's own spot-check questions (gas chain coverage 8→25, sports head-to-head matching, CVE affected products, academic OpenAlex-first, fx live-rate contract; serving code in onchaindc/NIGHTSHIFT at `e0d4bf3` + `8d9abb1`, contracts in this repo at `2142c51…506caed`). On 2026-12-19 the NIGHTSHIFT serving deployment was unblocked after the Vercel Pro trial lapse rejected every build (`*/15` cron on the Hobby plan — NIGHTSHIFT commit `496027d4` made all crons daily), and the fleet expansion of three further specialists merged to NIGHTSHIFT `main` at `37f9fa2` (PR #8). Eight specialist contracts (914019–914028) and the three new ones (914029–914031, section at the end) remain implemented, validated and live-verified with serving routes in production; they are not registered on the node — registration is a separate governance action, and the node rejects the 914xxx namespace, so those config ids are never quoted as registration ids.

## Important: two different ID namespaces

- **YAML config ID:** `914001`–`914031`, stored in each `miners/<slug>/miner.yaml`.
- **Live Telegraph registration ID:** assigned by the network, shown in the table below.

Do not call the YAML config ID the on-chain registration ID. Do not submit a second registration just because the two numbers differ.

## Live registration manifest

| Miner | Live registration ID | YAML config ID | Intent(s) | Latest captured score |
|---|---:|---:|---|---|
| nightshift-fx | 6226 | 914001 | FX_NOW_EUR, FX_NOW_CAD, FX_NOW_SEK | EUR 0.92; CAD 0.87; SEK 0.71 (epoch 200, pre-upgrade contract) |
| nightshift-cve | 6227 | 914002 | CVE_LOOKUP_CVSS | 0.2734 (epoch 200, pre-upgrade contract) |
| nightshift-stock | 6228 | 914003 | STOCK_PRICE_US_EQUITY | Active; no score in snapshot |
| nightshift-crypto | 6236 | 914004 | CRYPTO_PRICE_USD | 0.9975 (epoch 200) |
| nightshift-fx-convert | 6237 | 914005 | CURRENCY_EXCHANGE_CONVERT | 0.97 (epoch 200) |
| nightshift-weather | 6239 | 914006 | WEATHER_CHECK_TEMPERATURE | 0.90 (epoch 200) |
| nightshift-ssl | 6241 | 914007 | SSL_VERIFICATION_CERT | 1.00 |
| nightshift-threat | 6243 | 914008 | THREAT_INTELLIGENCE_INDICATOR | Active; no score in snapshot |
| nightshift-sports | 6244 | 914009 | SPORTS_SCORE_GENERAL, GAME_RESULT_GENERAL | 0.0016; 0.9998 (epoch 200, score path pre-upgrade contract) |
| nightshift-ipgeo | 6246 | 914010 | IP_GEOLOCATION_GENERAL | 0.992 (epoch 200) |
| nightshift-grammar | 6247 | 914011 | GRAMMAR_SPELL_CHECK_GENERAL | 0.8066 (epoch 200) |
| nightshift-academic | 6248 | 914012 | ACADEMIC_SEARCH_GENERAL | 0.4484 (epoch 200, pre-upgrade contract) |
| nightshift-tvl | 6249 | 914013 | TVL_LOOKUP_GENERAL | 0.9766 (epoch 200) |
| nightshift-gas | 6250 | 914014 | GAS_PRICE_GENERAL | 0.0189 (epoch 200, pre-upgrade contract) |
| nightshift-dns | 6253 | 914015 | DNS_RECORD_LOOKUP_GENERAL | 1.00 (epoch 200) |
| nightshift-research | 6302 | 914016 | RESEARCH_QUERY_GENERAL, RESEARCH_SYNTHESIS_GENERAL | 0.9859; 0.9953 (epoch 200) |
| nightshift-netmonitor | 6272 | 914017 | SERVER_UPTIME_MONITOR_GENERAL | 0.9965 (epoch 200) |
| nightshift-validator | 6270 | 914018 | VALIDATOR_PERFORMANCE_VERIFY_GENERAL | 1.00 (epoch 200) |
| nightshift-filing | 6325 | 914025 | REGULATORY_FILING_MONITOR_GENERAL | 0.5003, rank 2 (epoch 229) |
| nightshift-domain | 6326 | 914020 | URL_SAFE_GENERAL | 0.8408, rank 5 (epoch 229) |

The score values are per-intent receipts from different epochs; they are not a common cross-intent measure. See [scores/SCORE_RECEIPTS.md](scores/SCORE_RECEIPTS.md) for epoch, rank, pool size, scored timestamp and request count. Machine-readable data: [scores/score_receipts.json](scores/score_receipts.json) and [scores/leaderboard-epoch229-19dec2026.json](scores/leaderboard-epoch229-19dec2026.json).

## Verify current activation and scores

The network is authoritative. Query the catalogue rather than relying on this committed snapshot:

```bash
curl -fsS https://devnode.telegraphprotocol.com/api/miners > /tmp/telegraph-miners.json
python3 - <<'PY'
import json
rows = json.load(open("/tmp/telegraph-miners.json"))
for miner in rows:
    slug = str(miner.get("slug", ""))
    if slug.startswith("nightshift-"):
        print(
            slug,
            "registration_id=", miner.get("id"),
            "status=", miner.get("activation_status"),
            "intents=", miner.get("intents"),
        )
PY
```

Per-intent ranking:

```bash
curl -fsS https://devnode.telegraphprotocol.com/engine/v1/intents/FX_NOW_EUR/miners
curl -fsS https://devnode.telegraphprotocol.com/leaderboard/miners
```

Per-miner epoch status:

```bash
curl -fsS "https://devnode.telegraphprotocol.com/miner-status?miner=nightshift-fx"
```

## Validate repository artifacts and upstreams

```bash
python3 tools/validate_yaml.py miners/*/miner.yaml
python3 tools/verify_upstream.py miners/*/miner.yaml
```

These checks validate the local YAML and upstream endpoint behavior. They do not prove live registration, activation, rank or score.

## Updating a miner

Two layers change independently:

1. **Serving code** (route logic, upstream fallbacks, response shaping) — edited in the [NIGHTSHIFT repository](https://github.com/onchaindc/NIGHTSHIFT); merges to its `main` deploy to production (verified per route after each push). The node needs no notification: spot-checks hit `https://nightshift-telegraph.vercel.app/api/miner/<route>` directly.
2. **Registration contract** (`miners/<slug>/miner.yaml` here: scored fields, param map, limits, and the endpoint a `base_url` change re-points) — validated with `tools/validate_yaml.py` and committed here. The node fetched each YAML once at registration and does **not** re-fetch GitHub on change (verified 2026-12-16: registry `updated_at` and `yaml_hash` unchanged after contract commits; no update endpoint exists). Contract changes that alter what the node routes — a `base_url` change, new intents, new params — therefore require re-registration through the node's console (a governance action). Schema-side edits that only document what a route already returns keep the committed contract accurate for the next registration touch.

After any change: refresh `fixtures/` from production and `scores/` from the node registry so the committed evidence matches the deployed fleet.

## Registration and update workflow (before signing)

1. Confirm the exact miner slug and live registration ID from `/api/miners`.
2. Inspect its current YAML and the corresponding intent-specific score receipts.
3. Change only the fields required to fix the measured issue.
4. Run both validation commands above and inspect the live upstream response.
5. Review the registration/update transaction and its bond implications before signing.
6. After the update, verify the same live registration and wait for fresh per-intent scoring. Do not carry old score receipts forward as if they were new.

Never submit a duplicate registration to correct a documentation or ID-mapping error.

## Production resolver endpoints

The CVE and stock resolvers are deployed with NIGHTSHIFT:

- `https://nightshift-telegraph.vercel.app/api/miner/cve?cve_id=CVE-2021-44228`
- `https://nightshift-telegraph.vercel.app/api/miner/stock?symbol=AAPL`

Check the actual response before diagnosing a score mismatch. A successful HTTP response alone does not establish evaluator agreement; the mapped output fields must match the intent's evaluation contract.

## Evidence policy

- Keep upstream fixtures in `fixtures/`.
- Keep raw intent snapshots and normalized receipts in `scores/`.
- Record the source endpoint, epoch, rank, score and timestamp for every claimed result.
- Mark active-but-unscored miners as unscored; never fill in a guessed score.
- Distinguish YAML config IDs from live registration IDs in all public material.

### Pending registration — the specialist expansion

Implemented, YAML-validated and verified live at production on 3 December 2026. Registration assigns the live ids. Three of the ten are re-pointed to the network's canonical intents so registration validation can pass — nightshift-wallet serves `SANCTIONS_SCREENING_MATCH_GENERAL`, nightshift-filing serves `REGULATORY_FILING_MONITOR_GENERAL`, nightshift-domain serves `URL_SAFE_GENERAL` — with their serving routes deployed on NIGHTSHIFT at `c86264b` + `a93519f` (the SDN.CSV column-2 name fix, verified against the live file). One upstream caveat: SEC currently rate-blocks datacenter egress for EDGAR reads, so nightshift-filing fails closed with `upstream_error` until that window clears. The seven genuinely-new families below still go through governance and keep their declared intent names. Status per the 2026-12-19 registry check: nightshift-filing (id 6325) and nightshift-domain (id 6326) are now registered; the other eight remain pending.

| Miner | Live registration ID | YAML config ID | Intent(s) |
|---|---:|---:|---|
| nightshift-package | pending | 914019 | PACKAGE_SUPPLY_RISK_CHECK |
| nightshift-domain | 6326 (registered 2026-12-19) | 914020 | URL_SAFE_GENERAL |
| nightshift-wallet | pending | 914021 | SANCTIONS_SCREENING_MATCH_GENERAL |
| nightshift-site | pending | 914022 | SITE_STRUCTURE_VERIFY |
| nightshift-event | pending | 914023 | EVENT_HAZARD_VERIFY |
| nightshift-fleet | pending | 914024 | AIRCRAFT_MOVEMENT_CHECK |
| nightshift-filing | 6325 (registered 2026-12-19) | 914025 | REGULATORY_FILING_MONITOR_GENERAL |
| nightshift-recall | pending | 914026 | PRODUCT_RECALL_CHECK |
| nightshift-review | pending | 914027 | APP_REVIEW_SIGNAL_CHECK |
| nightshift-patent | pending | 914028 | PATENT_STATUS_VERIFY |

### Pending registration — the fleet expansion (19 December 2026)

Three keyless specialists for canonical intents the fleet did not cover, merged to NIGHTSHIFT `main` at `37f9fa2` (PR #8) and serving at production once that deployment goes green. Pool sizes at epoch 229 and their scoreboard state are recorded in [scores/leaderboard-epoch229-19dec2026.json](scores/leaderboard-epoch229-19dec2026.json): MINING_HASHPRICE_VERIFY_GENERAL (34 miners in pool, none scored yet) and LIQUIDITY_DEPTH_VERIFY_GENERAL (48 in pool, none scored yet) have no published scores at all, and WEATHER_FORECAST_VERIFY_GENERAL's published top score is 0.8066. Per the organizer guidance these pools were chosen for competition, not avoidance — the differential is the evidence-first, fail-closed contract: every number measured from a named keyless upstream, and an honest `pool_not_found` / `no_observation_for_date` / `upstream_error` when a read fails, never a guessed figure.

| Miner | Live registration ID | YAML config ID | Intent(s) |
|---|---:|---:|---|
| nightshift-hashprice | pending | 914029 | MINING_HASHPRICE_VERIFY_GENERAL |
| nightshift-liquidity | pending | 914030 | LIQUIDITY_DEPTH_VERIFY_GENERAL |
| nightshift-forecast | pending | 914031 | WEATHER_FORECAST_VERIFY_GENERAL |

All three YAMLs pass `tools/validate_yaml.py` (V2 closed-set checks) as of this commit.
