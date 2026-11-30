# CORPTRACE — Telegraph Miner Track

**Telegraph Protocol Hackathon Season II — Miner Track submission.**
Fifteen miners / sixteen intents serving live, sourced intelligence on the
Telegraph network. Every answer is read from a named public API at
question time — no model emissions, no invented numbers, honest "not found"
when the source has nothing.

| Miner | Registration id | Intents served | Upstream | Why this intent |
|---|---|---|---|---|
| `nightshift-fx` | 914001 | FX_NOW_EUR, FX_NOW_CAD, FX_NOW_SEK | [Frankfurter (ECB)](https://frankfurter.dev) | Proven ground truth: current top FX miners score 0.997–1.0 mapping exactly this source. One registration, three intents. Scored **1.0 on all three** (epoch 77). |
| `nightshift-cve` | 914002 | CVE_LOOKUP_CVSS | [NVD API 2.0](https://services.nvd.nist.gov) | 27 registered miners, best honest scores ~0.17 — a correct, shaped NVD mapping is the edge. |
| `nightshift-stock` | 914003 | STOCK_PRICE_US_EQUITY | Yahoo → Nasdaq → Stooq | 30 miners, best score 0.795 from a stale epoch; Yahoo is keyless and the common ground-truth source. |
| `nightshift-crypto` | 914004 | CRYPTO_PRICE_USD | Yahoo → Coinbase → Binance.US | Biggest intent on the network (61 miners); 24/7 markets, triple keyless reads. |
| `nightshift-fx-convert` | 914005 | CURRENCY_EXCHANGE_CONVERT | Frankfurter (ECB) | Amount-preserving conversion; scored-1.0 lane, natural sibling of 914001. |
| `nightshift-weather` | 914006 | WEATHER_CHECK_TEMPERATURE | [Open-Meteo](https://open-meteo.com) + Nominatim/Photon | Deterministic lane untouched by us; 36 miners, field average 0.16. |
| `nightshift-ssl` | 914007 | SSL_VERIFICATION_CERT | direct TLS handshake | Zero third parties — the answer IS the certificate; field average 0.43. |
| `nightshift-threat` | 914008 | THREAT_INTELLIGENCE_INDICATOR | [GreyNoise community](https://greynoise.io) + DNS + RDAP | Hybrid lane, only 5 miners ever scored; young-domain RDAP age is a real phishing signal. |
| `nightshift-sports` | 914009 | SPORTS_SCORE_GENERAL + GAME_RESULT_GENERAL | [ESPN public scoreboard](https://site.api.espn.com) | 8 leagues, one endpoint, two intents; both fields' best scores are 0.15–0.16. |
| `nightshift-ipgeo` | 914010 | IP_GEOLOCATION_GENERAL | ipwho.is → geojs → ip-api | Triple keyless fallback; judgment field average 0.07. |
| `nightshift-grammar` | 914011 | GRAMMAR_SPELL_CHECK_GENERAL | [LanguageTool](https://languagetool.org) | Real rule engine, not an LLM guess; 19 miners, best 0.18. |
| `nightshift-academic` | 914012 | ACADEMIC_SEARCH_GENERAL | Crossref → DBLP → Europe PMC | Real indexed records with DOIs — the miner cannot invent a reference. |
| `nightshift-tvl` | 914013 | TVL_LOOKUP_GENERAL | [DefiLlama](https://defillama.com) | The number the whole industry quotes; 25 miners, no leader above 0.3. |
| `nightshift-gas` | 914014 | GAS_PRICE_GENERAL | chain RPCs (publicnode), 8 chains | eth_gasPrice + EIP-1559 fee breakdown in gwei; crypto-DNA lane. |
| `nightshift-dns` | 914015 | DNS_RECORD_LOOKUP_GENERAL | node:dns (system resolvers) | Zero external API, fully deterministic; 29 miners, judgment-scored. |

**Status:** 914001–914003 registered 29 Nov 2026 and `active` (anjoman Reg
#6226–#6228); `nightshift-fx` scored **1.0 on all three intents** in epoch 77.
914004–914015 are built, deployed, upstream-verified (HTTP 200 with real
values, evidence in `fixtures/`) and ready to register — YAML raw links and
SHA256 hashes for the wizard are in [BUILD.md](BUILD.md). All fifteen YAMLs
declare `input_schema` (the request-builder field list) alongside
`output_schema`, so the node sees both directions of the contract.

Intent selection is data-driven: the live devnode catalog (136 intents,
2,210 miners) was mined for per-intent demand, score histories and incumbent
upstreams before a single line was written. The ten new intents are the ones
we had zero presence on with the weakest incumbent fields.

## Architecture

Two patterns, chosen per intent from what actually scores on the network:

1. **Pure proxy** (`nightshift-fx`): `base_url` IS the upstream API. The
   node's request builder calls `api.frankfurter.dev/v1/latest` directly with
   mapped params; the evaluator reads the raw response. This is the exact
   shape of the current rank-1 FX miners — mirrored, not reinvented.

2. **Self-hosted resolver** (`nightshift-cve`, `nightshift-stock`): the miner
   points at our deployed endpoints, which take the question verbatim,
   recover the identifier (CVE regex; ticker via `$CASHTAG`, ALL-CAPS with a
   non-ticker stop-list, or company-name aliases on word boundaries), fetch
   the upstream, and return a shaped answer: score/price plus aliases,
   `confidence`, `verdict`, `reason` — the fields the node's signal mapping
   reads. Honest `available: false` when there is nothing to find. This is
   the pattern the current top-ranked multi-intent miner uses (~1.0 scores at
   the current epoch), and it fixes exactly what makes the NVD proxy miners
   score 0.17.

The resolver implementations (TypeScript, deployed inside the
[NIGHTSHIFT](https://github.com/onchaindc/NIGHTSHIFT) production app) are
included here for review: [`resolver/`](resolver/).

## Repo layout

```
miners/<slug>/miner.yaml   # the registration artifact — V2 closed-set schema
resolver/                  # the two self-hosted endpoint implementations (TypeScript)
tools/validate_yaml.py     # static V2 closed-set checks (run before any registration)
tools/verify_upstream.py   # live endpoint checks, saves fixtures/ evidence
fixtures/                  # saved live responses as submission evidence
BUILD.md                   # the 10-minute registration runbook (wizard, costs, checks)
X_POSTS.md                 # engagement drafts for the 25-point transparency score
```

## Pre-flight

```bash
python3 tools/validate_yaml.py miners/*/miner.yaml    # static, must print OK
python3 tools/verify_upstream.py miners/*/miner.yaml  # live, every endpoint HTTP 200
```

Every endpoint must answer 200 with the documented output paths resolving —
a field path that resolves empty scores ~0 under deterministic evaluators.
Current evidence: all five endpoints verified live, responses in `fixtures/`.

Live endpoints (resolver-backed):
- `https://nightshift-telegraph.vercel.app/api/miner/cve?cve_id=CVE-2021-44228` → `score: 10, severity: CRITICAL`
- `https://nightshift-telegraph.vercel.app/api/miner/stock?symbol=AAPL` → `price: 358.54, NasdaqGS`

Registration steps, exact ids/slugs/costs and post-registration checks are in
[BUILD.md](BUILD.md).

## License

MIT — see [LICENSE](LICENSE).
