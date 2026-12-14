# X / Twitter Caller Discovery (`research/x_callers.md`)

**Date:** 2026-12-14  
**Method:** Agent Reach `twitter` CLI check + `search_web` across `x.com` and Solana caller research.

---

## 1. Agent Reach / `twitter-cli` Status
- `C:\Users\USER\.agent-reach-venv\Scripts\twitter.exe` is installed, but **unauthenticated** (`error.code: not_authenticated`).
- Reason: Windows DPAPI cookie extraction failed while Chrome was running (`browser_cookie3` could not decrypt Chrome cookies).
- **What is needed to enable live X timeline/CA monitoring inside TrenchLab:**  
  Provide `TWITTER_AUTH_TOKEN` and `TWITTER_CT0` (from an `x.com` browser session) as environment variables or GitHub Secrets, **or** close Chrome once so `twitter.exe` can read cookies directly. Until then, real-time tweet-timestamp verification (checking whether an X handle posted *before* vs. *after* a pump) cannot be automated via `twitter-cli`.

---

## 2. Exact CA Search on Public Search Index (Top CoreSight Winners)
Searched `site:x.com` for exact contract addresses of our top CoreSight winners:
- `4CHAN` (`DVdWuNK8ncn79B6z8nCiwcNAiwyFcmBPfChgxJGTpump`, 70.3x peak): indexed on Pump.fun / GMGN; individual early X caller tweets were not exposed in public search index.
- `SNUT` (`48UW5PSMpaN1x2YW3ArY4xEiKyP8bJTFfednCHMG3Jcx`, 38.4x peak): indexed via Pump.fun / Binance Square mentions.
- `HOGE` (`FVzqGqRmr4UH1Fif6dewmwbJ1p4YUZCu8dcw4Efopump`, 24.6x peak): indexed via Pump.fun / Binance Square mentions.
- `TWO`, `TANGYUAN`, `SOLBULL`, `BROK`, `SWORDCAT`, `BONK (pump)`: no public tweets returned by web index for raw CAs (most micro-cap CA calls happen inside X search/lists or Telegram/Discord channels gated behind X login).

---

## 3. Widely Tracked Solana Memecoin Callers on X (for `twitter-cli` Watchlist Once Authenticated)
**Warning:** Public X callers frequently tweet *after* they or their private groups have already entered. Never auto-buy an X tweet blindly — only treat X caller mentions as a **secondary confluence signal** paired with TrenchLab's anti-rug/bundler gates, or verify `tweet_ts < pump_peak` forward in paper mode first.

| Handle | Focus / Style | Risk Caveat |
|---|---|---|
| `@blknoiz06` (Ansem) | Large narrative/momentum plays | Massive follower spike -> instant exit liquidity if entered >10s late |
| `@LarpVonTrier` | Low-cap Solana cult/meme hunting | Needs on-chain liquidity/bundler check |
| `@artsch00lreject` | Early cultural/community tokens | High volatility / micro-cap |
| `@CrashiusClay69` | High-conviction PnL & wallet tracking | Verify post-time vs on-chain entry |
| `@thecexoffender` | Sub-\$10M pump.fun rotations | Fast-moving; high rug rate without bundler filter |
| `@arrogantfrfr` | Micro-cap Solana runners | Fast-moving; high slippage |
| `@0xVonGogh` | AI-agent & automated Solana plays | Check liquidity floor before entry |

---

## 4. Recommended Integration Path
1. **Option A (Free, automated):** Set `TWITTER_AUTH_TOKEN` and `TWITTER_CT0` so `twitter -c search "<CA_OR_HANDLE>"` can run in scheduled scans and log **forward** caller timestamps (`caller_signals` vs actual `+15m / +1h / +4h` returns).
2. **Option B (On-chain first):** Use `trenchlab/walletfinder.py` v2 on our refreshed CoreSight `>= 5x` winners (`research/coresight_winners.json`) via Helius RPC, which directly inspects on-chain wallet entries without relying on X cookie auth.
