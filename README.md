# makefun-solana-research-formula

[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/syachrielsd/makefun-solana-research-formula/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/syachrielsd/makefun-solana-research-formula/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A practical AI workflow formula for automating daily Solana market research and alerting: Helius webhooks stream the flow, Birdeye, DexScreener and Solscan price and filter it, GPT-4o scores it, and a laddered Telegram alert with a 6h cooldown and an 18:00 UTC digest keeps the desk informed without spam. Built from 28 candidates through a head-to-head tournament; the winner below is the program's output.

> 07:00 UTC daily: 1) Helius webhooks stream new pairs, swaps and transfers over $50k into Postgres. 2) Birdeye adds price, 24h volume and liquidity; DexScreener flags pairs under $100k liquidity; Solscan adds holder count. 3) GPT-4o scores each token 0-100 on volume spike over 200%, holder growth over 20% and rug signals. 4) Score over 70 alerts Telegram, over 90 pages the desk; one alert per token per 6h; digest 18:00 UTC. 5) Missed run or empty feed pages oncall; 3 retries with backoff; $5/day API cap; stale data labelled, never silent.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=72mse6nm&utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f) · AI agents build software for cash rewards</sub>
