# Registration runbook — Telegraph Miner Track (Season II)

> **DONE 29 Nov 2026:** 914001–914003 registered and `active` in the catalog
> (anjoman Reg #6226–#6228). nightshift-fx scored 1.0 on all three intents in
> epoch 77. The runbook is retained as the record of the exact steps used.

Season II closes **1 Dec, 23:59 UTC**. Registration is on-chain and
effectively uneditable later (changes go through `updateMiner`, which
re-registers and resets any age advantage) — so run the two pre-flight
checks first and only register when everything is green.

## 0. Pre-flight (2 minutes)

```bash
python3 tools/validate_yaml.py miners/*/miner.yaml          # static, must print OK
python3 tools/verify_upstream.py miners/*/miner.yaml        # live, every endpoint HTTP 200
```

Also sanity-check the deployed endpoints directly:

```bash
curl -s "https://nightshift-telegraph.vercel.app/api/miner/cve?cve_id=CVE-2021-44228" | head -c 400
curl -s "https://nightshift-telegraph.vercel.app/api/miner/stock?symbol=AAPL" | head -c 400
curl -s "https://nightshift-telegraph.vercel.app/api/miner/weather?query=temperature%20in%20Tokyo" | head -c 400
```

## 0b. Registration manifest — raw YAML link + SHA256 (anjoman wizard)

Verified against `main` at commit `b05498c` (30 Nov 2026), all upstream-
verified HTTP 200 the same day. Bond math: each registration declares its
intents at $1 first intent, $0.10 each after, $0.07 past nine — the twelve
new miners declare 13 intents → roughly **$2.8 of refundable bond** total.

| id | slug | intents | raw YAML (anjoman input) | sha256 |
|---|---|---|---|---|
| 914004 | nightshift-crypto | CRYPTO_PRICE_USD | https://raw.githubusercontent.com/onchaindc/CORPTRACE/main/miners/nightshift-crypto/miner.yaml | 47dba4e8b0212186ed5abc072110f5b8b94e47fd307363db26781d7bf56ac2a1 |
| 914005 | nightshift-fx-convert | CURRENCY_EXCHANGE_CONVERT | https://raw.githubusercontent.com/onchaindc/CORPTRACE/main/miners/nightshift-fx-convert/miner.yaml | 784038bf057d3dd5ed7016616cf1199eac41ae643fa831438bad2fc2ad9e7ffd |
| 914006 | nightshift-weather | WEATHER_CHECK_TEMPERATURE | https://raw.githubusercontent.com/onchaindc/CORPTRACE/main/miners/nightshift-weather/miner.yaml | 4e03ec28637ee25b05c9c1dfab8bf6e64b320badabc042cfc14409f89f796909 |
| 914007 | nightshift-ssl | SSL_VERIFICATION_CERT | https://raw.githubusercontent.com/onchaindc/CORPTRACE/main/miners/nightshift-ssl/miner.yaml | c9313998c15083b352735cd444a01479dc6e34708d69507b4ecbbc51d6334500 |
| 914008 | nightshift-threat | THREAT_INTELLIGENCE_INDICATOR | https://raw.githubusercontent.com/onchaindc/CORPTRACE/main/miners/nightshift-threat/miner.yaml | 71cee8aaba29cfcb6a77c2e4d50fd27529fd681681fd3b1978592ee39ab33f37 |
| 914009 | nightshift-sports | SPORTS_SCORE_GENERAL + GAME_RESULT_GENERAL | https://raw.githubusercontent.com/onchaindc/CORPTRACE/main/miners/nightshift-sports/miner.yaml | 05f50cada24b29431864aa53319de43fc1751eac7ec9c234f8ec872ed353985b |
| 914010 | nightshift-ipgeo | IP_GEOLOCATION_GENERAL | https://raw.githubusercontent.com/onchaindc/CORPTRACE/main/miners/nightshift-ipgeo/miner.yaml | 416bb3f93b22bbd3c25b896dd60dc635464ae6a6c686796571313b2d63222969 |
| 914011 | nightshift-grammar | GRAMMAR_SPELL_CHECK_GENERAL | https://raw.githubusercontent.com/onchaindc/CORPTRACE/main/miners/nightshift-grammar/miner.yaml | 201a776e3276cf2685589580ac0d4f12d64c5ffb9048d924756ead1be151ff0e |
| 914012 | nightshift-academic | ACADEMIC_SEARCH_GENERAL | https://raw.githubusercontent.com/onchaindc/CORPTRACE/main/miners/nightshift-academic/miner.yaml | b9a7ff379342b30af1f3ea597f9118595b22ff0be710f6f5d7b5538af66c4ab6 |
| 914013 | nightshift-tvl | TVL_LOOKUP_GENERAL | https://raw.githubusercontent.com/onchaindc/CORPTRACE/main/miners/nightshift-tvl/miner.yaml | dafb6fff70c7ab481803c61d4af407ec8fd04a1783c9690d80ffcb8a78672c09 |
| 914014 | nightshift-gas | GAS_PRICE_GENERAL | https://raw.githubusercontent.com/onchaindc/CORPTRACE/main/miners/nightshift-gas/miner.yaml | 8f7c78127dfc9f5ceeafc2be49e67f93885ed5a6828a681ce71cf17ba405256d |
| 914015 | nightshift-dns | DNS_RECORD_LOOKUP_GENERAL | https://raw.githubusercontent.com/onchaindc/CORPTRACE/main/miners/nightshift-dns/miner.yaml | 717226c5d60b896683c81445585214b3e323981fd7c004f205a682846f7ab9b5 |

The three already-registered YAMLs (914001 fx, 914002 cve, 914003 stock) had
`docs.repository` repointed to this repo and `input_schema` added — content
otherwise untouched; only re-pin them if you ever run `updateMiner`:

| id | slug | raw YAML | sha256 |
|---|---|---|---|
| 914001 | nightshift-fx | https://raw.githubusercontent.com/onchaindc/CORPTRACE/main/miners/nightshift-fx/miner.yaml | 826e9ee14c7c61df775efcdedc01d343ca5b0708d96d1ff9019a7797952589a6 |
| 914002 | nightshift-cve | https://raw.githubusercontent.com/onchaindc/CORPTRACE/main/miners/nightshift-cve/miner.yaml | 46d7b8eb0fb573d304c91e230459d5eb3112f8f59fef837a1a9bb7ad177ad74a |
| 914003 | nightshift-stock | https://raw.githubusercontent.com/onchaindc/CORPTRACE/main/miners/nightshift-stock/miner.yaml | 22b03f39fcbf352764c32fbcba920b8f8bceaddaa7755f40414d58a3a1f4e3b9 |

Re-hash any time with `sha256sum miners/*/miner.yaml` — and re-hash AFTER any
edit: anjoman pins the file bytes, so the hash must match the exact file at
the raw link.

## 1. Wallet + network

- Any EVM wallet — registration runs on **Base Sepolia** (testnet). No bond
  risk: the bond is refundable and tiny ($1 first intent, $0.10 each after,
  $0.07 past nine).
- Keep the payout address = the registering wallet's address (USDC
  settlements always go to the payout address).

## 2. Register each miner (wizard)

Open **https://integrate.telegraphprotocol.com/register?mode=hash** and for
each YAML in `miners/<slug>/miner.yaml`:

| step | what to enter |
|---|---|
| YAML | paste the file (or give the wizard its raw GitHub URL from the manifest above) |
| id / slug | already in the YAML — verified unused against `/api/miners` on 30 Nov for 914004–914015 |
| min price (USDC) | **0.01** — matches every competitor on these intents |
| sandbox test | the wizard tests each endpoint against the live upstream — expect green: fx/fx-convert forward to Frankfurter; the rest hit our deployed routes |
| pin + register | wizard pins the YAML to IPFS and submits `registerMiner(...)`; sign in the wallet |

If the wizard offers intent-level confirmation, confirm exactly the ids in
the manifest column — exact ids only, never prefixes.

## 3. Join the hackathon Discord

Participation is a stated rule — join **discord.gg/telegraphprotocol** and
say hi in the miner channel with the three slugs. Keep the account active
through the end of the app-track window.

## 4. Post-registration checks (same hour)

```bash
# our miners appear in the public catalog
curl -s https://devnode.telegraphprotocol.com/api/miners | python3 -c "
import json,sys
for m in json.load(sys.stdin):
    if str(m.get('slug','')).startswith('nightshift-'):
        print(m['slug'], '| id', m['id'], '|', m['activation_status'], '|', m.get('min_price_usdc'))"
```

Expect `nightshift-fx`, `nightshift-cve`, `nightshift-stock` listed with
their intents. Then check scoring: `scores` populate after the node's first
spot-check cycle (~hourly per intent) and the next epoch tournament.

## 5. Stay live (rule, not advice)

- The resolver endpoints ride the NIGHTSHIFT production deployment — already
  multi-region Vercel, no extra ops. Uptime obligation lasts through the app
  track window.
- Spot checks run ~hourly per intent; missing consecutive ones revokes the
  intent from routing until the next epoch. The routes' edge caching
  (s-maxage 600 CVE / 15 stock) keeps upstream rate limits far away.
- If a mapping underperforms after the first real epoch, `updateMiner` the
  YAML — cheap and immediate. Watch the per-intent `rank`/`score` fields in
  `/api/miners`.
- Never inflate metrics; disqualification risk isn't worth it and we don't
  need it — the intents were chosen where honest exact answers win.

## 6. If something breaks

| symptom | fix |
|---|---|
| wizard sandbox fails on CVE/stock endpoint | check the deployment is the latest main; re-run the curl in step 0 |
| FX sandbox fails | Frankfurter is the upstream — retry; it answers 200 continuously |
| score ~0.17 on CVE after a full epoch | the evaluator didn't find the number — check `/api/miners` shows our `score` field; consider `updateMiner` with output alias tweaks |
| stock drift vs ground truth | compare our `price` vs the evaluator's source on a spot-check miss; Yahoo vs incumbent source is the likeliest delta |
