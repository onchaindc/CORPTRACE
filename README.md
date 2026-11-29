# telegraph-miners

**Telegraph Protocol Hackathon Season II — Miner Track submission.**
Three deterministic, fully-mapped miners serving live, sourced intelligence on
the Telegraph network. Every answer is read from a named public API at
question time — no model emissions, no invented numbers, honest "not found"
when the source has nothing.

| Miner | Registration id | Intents served | Upstream | Why this intent |
|---|---|---|---|---|
| `nightshift-fx` | 914001 | FX_NOW_EUR, FX_NOW_CAD, FX_NOW_SEK | [Frankfurter (ECB)](https://frankfurter.dev) | Proven ground truth: current top FX miners score 0.997–1.0 mapping exactly this source. One registration, three intents. |
| `nightshift-cve` | 914002 | CVE_LOOKUP_CVSS | [NVD API 2.0](https://services.nvd.nist.gov) | The intent is served badly: 26 registered miners, only 12 ever scored, best canonical score 0.75 (stale epoch), the NVD-based ones sit at 0.17 with broken mappings — while it carries ~14k real requests. A correct, shaped NVD mapping is the edge. |
| `nightshift-stock` | 914003 | STOCK_PRICE_US_EQUITY | [Yahoo Finance chart API](https://query1.finance.yahoo.com) | 29 miners, best score 0.795 from a stale epoch via an Akamai-fragile upstream. Yahoo is keyless, reliable, and the most common ground-truth source for "current price". |

**Status (registered 29 Nov 2026):** all three miners are live in the public
catalog (`active`, $0.01 floor). First scored epoch: `nightshift-fx` scored
**1.0 on all three intents** in epoch 77 (FX_NOW_SEK rank 2, FX_NOW_EUR rank 9,
FX_NOW_CAD rank 13). `nightshift-cve` and `nightshift-stock` are active and
await their first spot-check cycle.

Intent selection is data-driven: the live devnode catalog (136 intents,
2,204 miners) was mined for per-intent demand, score histories and incumbent
upstreams before a single line was written.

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
