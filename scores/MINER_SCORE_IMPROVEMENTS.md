# Miner score improvements — diagnosis and fixes (December 2026)

Measured on the live node, fixed in the serving app, documented here. Every claim
below carries its evidence: the score receipts in [scores/SCORE_RECEIPTS.md](SCORE_RECEIPTS.md)
are the node's own per-intent results, and the fixes carry commit references in
[onchaindc/NIGHTSHIFT](https://github.com/onchaindc/NIGHTSHIFT).

## Why the scores were low

The miner-status endpoint reports all 18 registrations `online` — availability is
not the problem. Probing every low scorer with intent-shaped requests (and
edge-case inputs) isolated three concrete causes and one structural one:

### 1. A dead provider took two intents offline (research, 0.073 / 0.079)

Live probe 2026-12-02 19:12 UTC, `GET /api/miner/research?query=…`:

```json
{"available": false, "verdict": "upstream_error",
 "reason": "Research model failure (Hunyuan rejected the API key (HTTP 401): {\"error\":{\"message\":\"API key expired.\"…}}); no answer is guessed."}
```

Every scored synthesis request degraded to an honest abstention — the exact
discipline that protects paid runs became a scoring void on a free intent:
28 scored requests graded 0.0731 (RESEARCH_QUERY_GENERAL) and 0.0787
(RESEARCH_SYNTHESIS_GENERAL).

**Fix** (NIGHTSHIFT commit `f95897c`): the model call is a provider chain —
Tencent Hunyuan → ByteDance Seed → NVIDIA NIM — each hop running the same
zod schema, each failure recorded. The honest-unavailable verdict fires only
when all three fail, and its reason names what happened to each. The
citation-verification discipline is unchanged.

### 2. A scheduled game was graded as a result (sports, 0.0001)

Live probe before the fix: `Who won the NBA game last night?` returned the
next scheduled game as `verdict: "ok"` — `home_score: 0, away_score: 0,
winner: null, status: "scheduled 12/2 - 7:00 PM EST"`. GAME_RESULT_GENERAL
graded **0.0001** on 2 requests: the evaluator asked who won and got a 0–0
kickoff.

**Fix** (NIGHTSHIFT commit `f95897c`): result questions are answered from
FINISHED games only — yesterday's board when the question says
"last night/yesterday" — and the new honest `no_finished_games` verdict names
the upcoming game instead of dressing it up as a final. Score questions keep
the live → finished → scheduled preference order. The miner.yaml description
documents the new verdict vocabulary.

### 3. An abstention that had a real answer (ipgeo, 0.209)

`Where is github.com hosted?` abstained ("No IP address in the question") —
but resolving the name and geolocating the resolved address answers the
question honestly.

**Fix** (NIGHTSHIFT commit `f95897c`): domain/host params and domain-shaped
tokens in the question are resolved live (node DNS, v4 → v6 → lookup) and the
resolved address is geolocated, with the resolution named in reason and
answer. Abbreviation stoplist (`e.g`, `i.e`, `u.s`, `u.k`) prevents
false-positive resolutions.

### 4. The structural factor: tiny sample sizes make single failures crater an epoch

Most scored intents serve 2–5 requests per epoch (crypto, at 49, shows what
density does: 0.9775, rank 18/65). With n=2, one upstream hiccup — a
LanguageTool rate limit, an NVD 429, a cold-start timeout — costs half the
epoch's score. Two mitigations shipped with the above:

- **Upstream resilience beats upstream luck**: providers now chain
  (research), boards retry across days (sports), names resolve before
  abstaining (ipgeo).
- **Honesty is kept, but only where it is the truth**: every new refusal
  (`no_finished_games`, `blocked_non_public`) states what WOULD have answered
  and why nothing was guessed — the abstention still reads as evidence, not
  as a missing miner.

## Security hardening in the same pass (NIGHTSHIFT commit `762f8dc`)

The same endpoints are public network surface, so the sweep also closed the
abuse paths before advertising them: `/api/miner/ssl` no longer dials
caller-controlled ports or internal addresses (fixed 443, SSRF-validated
target, pinned IP, sanitized error classes); `/api/miner/netmonitor` refuses
hosts resolving to non-public space (`blocked_non_public`) and runs its HTTP
check through the pinned-IP redirect-revalidating guard; research citation
fetches ride the same discipline; the Telegram webhook compares its secret
timing-safely; the faucet credit is granted once per address against the
persistent ledger; baseline security headers ship from next.config.

## What moves the needle next (not yet done)

1. **Fresh receipts after deploy** — the fixes are merged and pushed; the
   next scored epochs regenerate the numbers. Re-run
   `https://devnode.telegraphprotocol.com/api/miners?intent=<INTENT>` and
   append to SCORE_RECEIPTS.md; do not infer scores, measure them.
2. **fx EUR (0.77, rank 17/28)** — base_url is Frankfurter (ECB daily
   reference), so the residual gap is ground-truth precision against live
   spot: consider a same-minor fallback to a live source for FX_NOW_EUR the
   way SEK already grades 1.0.
3. **Un-scored trio** — nightshift-stock, nightshift-threat and
   nightshift-netmonitor had no score in the captured epochs; they serve
   intents the evaluator has not probed. Density (request count) correlates
   with stable grades: routing the app's own paid traffic through these
   intents is free practice data.
4. **Cold-start latency** — first-hit latencies of 4–6s on serverless exist
   (measured 2026-12-02). A keep-warm ping from the existing daily cron (or
   Vercel Fluid compute) protects latency-scored epochs.
