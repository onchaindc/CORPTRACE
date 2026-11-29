# Resolver endpoints (self-hosted miner backends)

Two of the three miners (`nightshift-cve`, `nightshift-stock`) are
**self-hosted resolvers**: instead of forwarding the node straight to an
upstream API, the miner's `base_url` points at these deployed endpoints,
which do the work a proxy can't:

- take the question **verbatim** (`query`) and recover the identifier from
  it — the node's request builder passes the full question; an explicit
  `cve_id` / `symbol` / `ticker` param wins when present;
- fetch the upstream live (NVD API 2.0 / Yahoo Finance chart API) with
  timeouts, user-agent headers and edge caching tuned to each upstream's
  rate limits (NVD keyless: 5 requests per rolling 30 s — hence
  `s-maxage=600` + stale-while-revalidate);
- return a **shaped answer** the node's signal mapping reads
  (`confidence` / `verdict` / `reason` fields) with the score/price under
  every alias an evaluator plausibly reads;
- answer **honestly** when there is nothing: `available: false` with a
  verdict naming why (`not_found_in_nvd`, `symbol_not_identified`, …) —
  never a guess, and upstream failures never become fabricated numbers.

## Files

| file | intent | upstream |
|---|---|---|
| [`miner-cve.route.ts`](miner-cve.route.ts) | CVE_LOOKUP_CVSS | NVD API 2.0 |
| [`miner-stock.route.ts`](miner-stock.route.ts) | STOCK_PRICE_US_EQUITY | Yahoo Finance chart API |

## Deployment

These routes deploy inside the
[NIGHTSHIFT](https://github.com/onchaindc/NIGHTSHIFT) production Next.js app
at `src/app/api/miner/{cve,stock}/route.ts` — live at
`https://nightshift-telegraph.vercel.app/api/miner/{cve,stock}`. That repo's
CI covers them with route-level tests (`tests/miner-endpoints.test.ts`):
identifier recovery, alias completeness, honest not-found answers, and
upstream-failure honesty. The copies here are for submission review; the
source of truth is the NIGHTSHIFT repo.
