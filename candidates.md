# Candidates — The Daily Solana Research Formula

Mission: u-cukimbekk-the-daily-solana-research-formula-6210d10f. Gate: 1-600 chars.
28 candidate formulas, each judged on the brief's criteria in order:
C1 ordered practical workflow steps; C2 named sources/models/tools with roles;
C3 daily loop in order (when, what it checks, trigger, afterwards);
C4 alerting (what, thresholds, routing, suppression); C5 real-world behaviour
(rate limits, cost, missing data, retries, fail safe and loud).

## The 28 candidates

### C01
07:00 UTC daily: 1) Helius webhooks stream new pairs, swaps and transfers over $50k into Postgres. 2) Birdeye pulls price, 24h volume and liquidity per token; DexScreener flags pairs under $100k liquidity. 3) GPT-4o scores each 0-100 on volume spike over 200%, holder growth over 20% and rug signals. 4) Score over 70 alerts Telegram; over 90 pages the desk. 5) One alert per token per 6h, digest 18:00 UTC. Missed run or empty feed pages oncall; 3 retries, backoff, $5/day API cap.

### C02
Every 6h: 1) DexScreener lists new Solana pairs; Jupiter gives price and route depth. 2) Solscan checks holder count and top-10 share. 3) Claude Sonnet reads X posts and scores hype 0-10. 4) Alert Discord when volume doubles and holders rise 15% in 6h. 5) Cooldown 12h per token, max 5 alerts a day. Helius RPC fallback if DexScreener stalls; retry twice; log every miss to a status page.

### C03
08:00 UTC: 1) Solscan ranks top movers by 24h volume. 2) X API pulls posts mentioning each ticker; GPT-4o mini scores sentiment. 3) Alert Telegram when volume is up 150% and sentiment turns positive. 4) Mute a token for 24h after one alert. 5) If X rate-limits, wait 15 min and retry once, then skip sentiment and alert on price alone.

### C04
Daily 09:00 UTC cron runs research.py: 1) Birdeye fetches top 100 tokens by volume. 2) Python flags 24h volume up over 100% and liquidity over $500k. 3) GPT-4o writes a 5-line brief per flag. 4) Email the brief; Telegram only for volume up over 300%. 5) SQLite dedupes alerts for 24h. On error retry 3 times, then email the failure.

### C05
Push, not poll: 1) Helius webhooks fire on new pairs and swaps over $25k. 2) A Python worker enriches each with Birdeye price, liquidity and holder count. 3) GPT-4o scores 0-100; over 75 goes to Telegram. 4) Same token suppressed 8h. 5) Webhook queue retries 5 times; dead-letter queue pages oncall after 10 failures; daily 07:00 UTC digest lists the top 5.

### C06
07:30 UTC: 1) Raydium API lists new pools; Birdeye adds price and volume. 2) Filter liquidity over $200k and 24h volume over $500k. 3) GPT-4o checks contract risk and holder spread. 4) Telegram alert on pass; 6h cooldown per token. 5) RPC errors retry with 30s backoff; if Birdeye is down, fall back to DexScreener; cost cap $3/day.

### C07
06:00 UTC: 1) Solana RPC reads new token mints and program logs. 2) Helius indexes transfers over $100k. 3) Python scores whale flow and new-holder rate. 4) Telegram alert when whale inflow tops $500k in 24h. 5) Dedup 12h; missed runs page oncall; retry RPC 3 times before failing loud.

### C08
Every 4h: 1) X API tracks Solana tickers; LunarCrush scores social volume. 2) Birdeye adds price and 24h change. 3) GPT-4o flags tickers where social volume triples and price rises 10%. 4) Discord alert; 8h cooldown. 5) X rate limit pauses social for 1h and alerts on price only; daily cost cap $4.

### C09
Daily 07:00 UTC, $2/day cap: 1) DexScreener free API lists new pairs. 2) Birdeye free tier adds volume and liquidity. 3) GPT-4o mini scores 0-100. 4) Telegram alert over 70; digest 19:00 UTC. 5) One alert per token per day; cache prices 15 min; on API error retry once, then skip the source and note it in the digest.

### C10
07:00 UTC: 1) Helius streams swaps; Birdeye adds price and volume. 2) GPT-4o and Claude both score each token 0-100; average them. 3) Alert Telegram when the average tops 75 and both models agree. 4) Cooldown 6h; max 10 alerts a day. 5) If one model fails, use the other and flag it; retry 3 times; empty feed pages oncall.

### C11
Daily 07:00 UTC: 1) Helius pulls swaps and new pairs. 2) Birdeye adds volume; compare against the 7-day median, not yesterday, so quiet Sundays do not fake a spike. 3) GPT-4o scores 0-100; Telegram over 70. 4) Cooldown 6h per token. 5) On missing data, reuse the last good snapshot and mark it stale; 3 retries; page oncall after 2 missed runs.

### C12
Every 2h: 1) Helius tracks transfers over $250k. 2) Solscan links wallets to known funds. 3) GPT-4o scores flow direction; Telegram when net inflow tops $1M in 24h. 4) One alert per wallet per day. 5) RPC lag over 5 min switches to a backup endpoint; retry 3 times; log gaps in the digest.

### C13
Every 30 min: 1) DexScreener lists pairs under 1h old. 2) Birdeye adds liquidity; drop pairs under $50k. 3) GPT-4o checks mint authority and holder spread. 4) Telegram on pass; cooldown 4h. 5) Rate-limit pauses 10 min; retry twice; daily digest 18:00 UTC lists every pair checked.

### C14
07:00 UTC: 1) Birdeye lists top volume gainers. 2) GoPlus checks honeypot, mint and freeze authority. 3) GPT-4o scores risk; Telegram only tokens that pass all checks and gain over 100%. 4) Cooldown 12h. 5) If GoPlus times out, hold the token and retry once; never alert an unchecked token; page oncall on 3 failed runs.

### C15
Daily 07:00 UTC: 1) Helius and Birdeye pull volume, liquidity, holders. 2) GPT-4o ranks the top 10 movers and writes a digest. 3) Telegram gets the digest at 08:00 UTC; live alerts only for volume up over 500% or liquidity down 50%. 4) One live alert per token per day. 5) Missing data marks the digest stale; retry 3 times; cost cap $5/day.

### C16
07:00 UTC: 1) Birdeye pulls price, volume, liquidity. 2) GPT-4o scores 0-100. 3) Ladder: over 60 posts to a channel, over 80 Telegram alert, over 95 page the desk. 4) Cooldown 6h per token per rung. 5) API errors retry 3 times with backoff; empty feed pages oncall; $5/day cap.

### C17
Daily 07:00 UTC cron: 1) Helius streams swaps; Birdeye adds volume. 2) GPT-4o scores tokens 0-100. 3) Telegram over 70; digest 18:00 UTC. 4) Cooldown 6h. 5) A watchdog pings every 15 min; if 2 runs miss, it pages oncall and posts a public status note; retries 3 times; cost cap $4/day.

### C18
Every 6h: 1) DexScreener and Birdeye pull pairs, price, volume. 2) Python flags volume up over 200%. 3) GPT-4o writes the brief. 4) Telegram alert; 6h cooldown. 5) Every call retries 5 times with exponential backoff to 5 min; circuit breaker opens after 10 failures and pages oncall; stale data is labelled, never silently used.

### C19
Daily 07:00 UTC: 1) A 50-token watchlist from Birdeye top volume. 2) Helius tracks swaps on those tokens only. 3) GPT-4o scores moves; Telegram when a watched token moves over 20% in 24h. 4) One alert per token per 8h. 5) Watchlist refreshes weekly; on data miss, reuse yesterday and mark stale; retry 3 times.

### C20
Daily: 1) Birdeye pulls volume. 2) Flag tokens up over 200% in 24h. 3) Alert Telegram. 4) Repeat tomorrow.

### C21
07:00 UTC: 1) Solscan pulls holder counts for the top 200 tokens. 2) Flag growth over 25% in 24h. 3) Birdeye adds price; GPT-4o scores. 4) Telegram over 70; cooldown 8h. 5) Solscan errors retry twice; missing counts mark the token skipped in the digest.

### C22
Every 3h: 1) Birdeye tracks liquidity on the top 100 pairs. 2) Alert Telegram when liquidity falls 30% in 3h. 3) GPT-4o checks if the drop is a rug or a migration. 4) Cooldown 4h per pair. 5) RPC errors retry 3 times; backup RPC on second failure; digest 18:00 UTC.

### C23
07:00 UTC: 1) Birdeye pulls 1h, 24h and 7d volume. 2) GPT-4o scores momentum on all three; alert Telegram when all three rise. 3) Cooldown 6h. 4) Digest 18:00 UTC. 5) Missing timeframe falls back to the next longest; retry 3 times; page oncall on empty feed.

### C24
Daily 07:00 UTC: 1) Helius and Birdeye pull movers. 2) GPT-4o picks 3 candidates; paper-trade them at 07:30 UTC. 3) Telegram logs entries; next day scores the picks. 4) Alert only picks that beat the market twice in a row. 5) Paper ledger in Postgres; on error retry 3 times; digest 18:00 UTC.

### C25
Weekdays 07:00 UTC, weekends 10:00 UTC: 1) Helius pulls swaps; Birdeye adds volume. 2) GPT-4o scores 0-100. 3) Telegram over 70; digest 18:00 UTC. 4) Cooldown 6h. 5) Retry 3 times; page oncall on 2 missed runs; cost cap $5/day.

### C26
07:00 UTC: 1) DexScreener lists movers; Birdeye adds price. 2) GPT-4o and Claude score independently; alert Telegram only when both top 75. 3) Cooldown 6h. 4) Digest 18:00 UTC. 5) One model down means hold alerts and note it; retry 3 times; $6/day cap.

### C27
Every 6h: 1) Pyth gives SOL price; Birdeye gives token prices. 2) GPT-4o flags tokens beating SOL by 20% in 24h. 3) Telegram alert; cooldown 8h. 4) Digest 18:00 UTC. 5) Pyth stale over 60s falls back to Jupiter price; retry 3 times; page oncall on 2 missed runs.

### C28
07:00 UTC daily: 1) Helius webhooks stream new pairs, swaps and transfers over $50k into Postgres. 2) Birdeye adds price, 24h volume and liquidity; DexScreener flags pairs under $100k liquidity; Solscan adds holder count. 3) GPT-4o scores each token 0-100 on volume spike over 200%, holder growth over 20% and rug signals. 4) Score over 70 alerts Telegram, over 90 pages the desk; one alert per token per 6h; digest 18:00 UTC. 5) Missed run or empty feed pages oncall; 3 retries with backoff; $5/day API cap; stale data labelled, never silent.

## Char counts (verified)

All 28 candidates fit the 1-600 gate: C01 482, C02 388, C03 335, C04 332,
C05 357, C06 332, C07 286, C08 298, C09 317, C10 323, C11 344, C12 289,
C13 280, C14 320, C15 341, C16 277, C17 285, C18 328, C19 310, C20 106,
C21 253, C22 265, C23 258, C24 293, C25 227, C26 252, C27 262, C28 543.

## Scorecard (quick read, criteria in order)

- Strongest on C2/C4/C5: C28 (4 named sources with roles, ladder routing, digest, stale rule, cap).
- Strong on C2: C10, C26 (two named models + agreement rule); C14 (GoPlus risk checks).
- Strong on C5: C18 (circuit breaker, 5 retries), C17 (watchdog), C05 (dead-letter queue).
- Strong on C3: C11 (7-day median baseline, quiet-Sunday proof).
- Thin: C20 (no named tools beyond Birdeye, no thresholds detail, no C5 at all),
  C25 (schedule nuance only), C07/C12 (narrow single-signal scope).

## Tournament bracket (single elimination, head-to-head on C1-C5 in order)

Byes to round 2: C28, C01, C11, C05.

Round 1:
- M1: C02 vs C20 — C02 wins. C20 has no C4/C5 detail and one named tool; C02 has a full loop, thresholds, cooldown and a fallback.
- M2: C03 vs C07 — C03 wins on C2: X + GPT-4o mini + Solscan with roles beats RPC-only plus Helius.
- M3: C04 vs C08 — C08 wins on C3/C5: fixed 4h loop, rate-limit plan, cost cap; C04 is a thin cron with email fallback only.
- M4: C06 vs C09 — C06 wins on C2/C4: Raydium pools plus fallback source and 6h cooldown beat a free-tier-only sketch.
- M5: C10 vs C13 — C10 wins on C2: two named models with an agreement rule beat a single-model new-pair scan.
- M6: C12 vs C15 — C15 wins on C4: digest plus live-alert tiers beat whale-only alerting.
- M7: C14 vs C17 — C14 wins on C2: GoPlus honeypot/mint/freeze checks plus a never-alert-unchecked rule beat the watchdog alone.
- M8: C16 vs C19 — C16 wins on C4: the 60/80/95 ladder beats watchlist-only alerting.
- M9: C18 vs C21 — C18 wins on C5: circuit breaker and 5 retries beat two retries and a skipped-token note.
- M10: C22 vs C24 — C22 wins on C1: a direct liquidity-drop loop beats paper-trading, which is off-brief for a research/alerting formula.
- M11: C23 vs C25 — C23 wins on C3: multi-timeframe momentum beats a weekday/weekend schedule tweak.
- M12: C26 vs C27 — C26 wins on C2: two independent models beat a Pyth-only price feed.

Round 2:
- M13: C28 vs C02 — C28 wins. Denser on every criterion: 4 sources with roles, scored thresholds, ladder routing, digest, cap, stale rule.
- M14: C01 vs C03 — C01 wins on C5: paging, backoff and a cost cap beat retry-once-then-skip.
- M15: C11 vs C08 — C11 wins on C3/C5: the 7-day median baseline survives quiet Sundays and stale snapshots are labelled.
- M16: C05 vs C06 — C05 wins on C5: push webhooks plus dead-letter queue beat a single fallback source.
- M17: C10 vs C15 — C10 wins on C2: two named models with an agreement rule beat one model plus a digest.
- M18: C14 vs C16 — C16 wins on C4: ladder routing (channel/Telegram/page) beats single-channel Telegram.
- M19: C18 vs C22 — C18 wins on C5: circuit breaker and exponential backoff beat a backup RPC alone.
- M20: C23 vs C26 — C26 wins on C2: two independent models beat multi-timeframe from one source.

Quarter-finals:
- M21: C28 vs C01 — C28 wins. C01 is a subset: C28 adds Solscan holders, the 90-page rung, a digest and the stale-data rule.
- M22: C11 vs C05 — C11 wins on C3: the 7-day median baseline is the brief's own quiet-Sunday test; C05's push design has no baseline.
- M23: C10 vs C16 — C10 wins on C2: the two-model agreement rule is a stronger signal design than a single-model ladder.
- M24: C18 vs C26 — C26 wins on C5: holding alerts when a model is down plus a cost cap beats retry-heavy single-model scoring.

Semi-finals:
- M25: C28 vs C11 — C28 wins on C2/C4: webhook streaming, 4 sources with roles and ladder routing beat one median-baseline trick.
- M26: C10 vs C26 — C26 wins on C5: hold-alerts-when-a-model-is-down plus a $6/day cap beats use-the-other-and-flag.

Final:
- M27: C28 vs C26 — C28 wins on C2 and C3/C4: Helius webhooks plus Birdeye, DexScreener and Solscan each with a stated role, scored thresholds (200% volume, 20% holders, 70/90 ladder), 6h cooldown, digest and full failure handling beat a two-model score over two sources with no streaming, no holder data and no whale flow.

## Winner: C28 (543 chars)

Passes all 5 judge criteria: ordered steps (C1); Helius, Birdeye, DexScreener,
Solscan, GPT-4o and Postgres each named with a role (C2); daily loop with
time, checks, triggers and afterwards (C3); ladder routing, thresholds,
6h cooldown, digest (C4); retries, paging, cost cap, stale labelling (C5).
Carries 8+ concrete specifics with digits/names: 07:00 UTC, $50k, $100k,
0-100, 200%, 20%, 70, 90, 6h, 18:00 UTC, 3 retries, $5/day.

