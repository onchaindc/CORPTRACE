# CORPTRACE — public update drafts

Use the live catalogue and committed score receipts as the source of truth. Keep all performance claims tied to a specific intent, epoch and timestamp. Do not describe a miner as top-ranked overall based on a single intent score.

---

## Network footprint

CORPTRACE now operates 18 registered miners serving 22 intents on Telegraph. The captured 2 December registry snapshot records all 18 registrations as active.

The fleet covers FX, conversion, CVE/CVSS, equities, crypto, weather, TLS certificates, threat intelligence, sports, IP geolocation, grammar, academic search, TVL, gas, DNS, research, uptime monitoring and validator performance.

Repository: https://github.com/onchaindc/CORPTRACE

## Measured results

The latest committed receipts include:

- ACADEMIC_SEARCH_GENERAL: 0.9719, rank 2/21, epoch 102.
- CRYPTO_PRICE_USD: 0.9775, rank 18/65, epoch 102.
- CURRENCY_EXCHANGE_CONVERT: 1.0000, rank 5/28, epoch 101.
- FX_NOW_SEK: 1.0000, rank 7/28, epoch 102.
- SSL_VERIFICATION_CERT: 1.0000, rank 9/29, epoch 102.
- WEATHER_CHECK_TEMPERATURE: 0.9375, rank 10/39, epoch 102.

Other intents currently score lower. The full receipt table, including those results and three active miners without a score in the captured snapshot, is published in the repository.

## Engineering approach

Each miner is built around a declared Telegraph Intent and a source-backed response contract. Depending on the intent, it proxies a public data source directly or uses a resolver to normalize and validate upstream data. Missing data is returned as missing rather than fabricated.

YAMLs, fixtures, validation tools, resolver code and timestamped score receipts are public:
https://github.com/onchaindc/CORPTRACE

## Update cadence

When posting a score, include the exact intent, epoch, rank/pool, score and scored_at timestamp from `scores/SCORE_RECEIPTS.md`. Refresh from the live Telegraph catalogue before claiming current activation status.