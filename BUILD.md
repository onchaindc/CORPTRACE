# CORPTRACE — live registration manifest and operations runbook

**Last captured status: 2 December 2026.** CORPTRACE has 18 registered miners serving 22 intents, plus ten implemented, validated and live-verified specialists (config ids 914019-914028) whose node registration is pending; do not treat the specialist YAML config ids as registration ids — the node rejects the 914xxx namespace outright. The registry receipt snapshot records all 18 as `active`. This document is now an operations and verification runbook; the initial registration checklist is historical and is not a pending task.

## Important: two different ID namespaces

- **YAML config ID:** `914001`–`914018`, stored in each `miners/<slug>/miner.yaml`.
- **Live Telegraph registration ID:** assigned by the network, shown in the table below.

Do not call the YAML config ID the on-chain registration ID. Do not submit a second registration just because the two numbers differ.

## Live registration manifest

| Miner | Live registration ID | YAML config ID | Intent(s) | Latest captured score |
|---|---:|---:|---|---|
| nightshift-fx | 6226 | 914001 | FX_NOW_EUR, FX_NOW_CAD, FX_NOW_SEK | EUR 0.77; SEK 1.00 |
| nightshift-cve | 6227 | 914002 | CVE_LOOKUP_CVSS | 0.133025 |
| nightshift-stock | 6228 | 914003 | STOCK_PRICE_US_EQUITY | Active; no score in snapshot |
| nightshift-crypto | 6236 | 914004 | CRYPTO_PRICE_USD | 0.9775 |
| nightshift-fx-convert | 6237 | 914005 | CURRENCY_EXCHANGE_CONVERT | 1.00 |
| nightshift-weather | 6239 | 914006 | WEATHER_CHECK_TEMPERATURE | 0.9375 |
| nightshift-ssl | 6241 | 914007 | SSL_VERIFICATION_CERT | 1.00 |
| nightshift-threat | 6243 | 914008 | THREAT_INTELLIGENCE_INDICATOR | Active; no score in snapshot |
| nightshift-sports | 6244 | 914009 | SPORTS_SCORE_GENERAL, GAME_RESULT_GENERAL | 0.0597; 0.0001 |
| nightshift-ipgeo | 6246 | 914010 | IP_GEOLOCATION_GENERAL | 0.209 |
| nightshift-grammar | 6247 | 914011 | GRAMMAR_SPELL_CHECK_GENERAL | 0.0634 |
| nightshift-academic | 6248 | 914012 | ACADEMIC_SEARCH_GENERAL | 0.9719 |
| nightshift-tvl | 6249 | 914013 | TVL_LOOKUP_GENERAL | 0.0402 |
| nightshift-gas | 6250 | 914014 | GAS_PRICE_GENERAL | 0.0504 |
| nightshift-dns | 6253 | 914015 | DNS_RECORD_LOOKUP_GENERAL | 0.084 |
| nightshift-research | 6302 | 914016 | RESEARCH_QUERY_GENERAL, RESEARCH_SYNTHESIS_GENERAL | 0.0731; 0.0787 |
| nightshift-netmonitor | 6272 | 914017 | SERVER_UPTIME_MONITOR_GENERAL | Active; no score in snapshot |
| nightshift-validator | 6270 | 914018 | VALIDATOR_PERFORMANCE_VERIFY_GENERAL | 0.0791 |

The score values are per-intent receipts from different epochs; they are not a common cross-intent measure. See [scores/SCORE_RECEIPTS.md](scores/SCORE_RECEIPTS.md) for epoch, rank, pool size, scored timestamp and request count. Machine-readable data: [scores/score_receipts.json](scores/score_receipts.json).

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

Before any on-chain update:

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

Implemented, YAML-validated and verified live at production on 3 December 2026. Registration assigns the live ids. Three of the ten are re-pointed to the network's canonical intents so registration validation can pass — nightshift-wallet serves `SANCTIONS_SCREENING_MATCH_GENERAL`, nightshift-filing serves `REGULATORY_FILING_MONITOR_GENERAL`, nightshift-domain serves `URL_SAFE_GENERAL` — with their serving routes deployed on NIGHTSHIFT at `c86264b` + `a93519f` (the SDN.CSV column-2 name fix, verified against the live file). One upstream caveat: SEC currently rate-blocks datacenter egress for EDGAR reads, so nightshift-filing fails closed with `upstream_error` until that window clears. The seven genuinely-new families below still go through governance and keep their declared intent names.

| Miner | Live registration ID | YAML config ID | Intent(s) |
|---|---:|---:|---|
| nightshift-package | pending | 914019 | PACKAGE_SUPPLY_RISK_CHECK |
| nightshift-domain | pending | 914020 | URL_SAFE_GENERAL |
| nightshift-wallet | pending | 914021 | SANCTIONS_SCREENING_MATCH_GENERAL |
| nightshift-site | pending | 914022 | SITE_STRUCTURE_VERIFY |
| nightshift-event | pending | 914023 | EVENT_HAZARD_VERIFY |
| nightshift-fleet | pending | 914024 | AIRCRAFT_MOVEMENT_CHECK |
| nightshift-filing | pending | 914025 | REGULATORY_FILING_MONITOR_GENERAL |
| nightshift-recall | pending | 914026 | PRODUCT_RECALL_CHECK |
| nightshift-review | pending | 914027 | APP_REVIEW_SIGNAL_CHECK |
| nightshift-patent | pending | 914028 | PATENT_STATUS_VERIFY |
