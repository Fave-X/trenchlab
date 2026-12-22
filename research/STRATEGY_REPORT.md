# TrenchLab Strategy Lab — Walk-Forward Audit

Generated from live `trenchlab.db` (777 CoreSight calls) and `backup-Thu.db` (39,798 Solana pools).
All trade simulations deduct **4.0% round-trip slippage/fees** on **$25/trade**.

## 1. CoreSight 777-Call Factor Audit (60% Train n=466 / 40% Out-of-Sample Test n=311)

| Filter Rule | Train n | Train Med Peak | Train >=2x | Test n | Test Med Peak | Test >=2x | Test >=5x |
|---|---:|---:|---:|---:|---:|---:|---:|
| `ALL_CALLS` | 466 | 1.51x | 35.2% | 311 | 1.38x | 29.6% | 8.4% |
| `TIER_1` | 71 | 1.84x | 46.5% | 66 | 1.4x | 33.3% | 9.1% |
| `TIER_2` | 246 | 1.47x | 30.1% | 182 | 1.38x | 28.0% | 7.1% |
| `TIER_3` | 126 | 1.41x | 38.1% | 40 | 1.33x | 20.0% | 10.0% |
| `TIER_5` | 23 | 1.89x | 39.1% | 23 | 1.85x | 47.8% | 13.0% |
| `BUNDLER_0` | 76 | 1.78x | 43.4% | 70 | 1.4x | 32.9% | 8.6% |
| `BUNDLER_LE_15` | 66 | 1.49x | 31.8% | 43 | 1.43x | 32.6% | 4.7% |
| `RUG_0` | 464 | 1.51x | 35.3% | 311 | 1.38x | 29.6% | 8.4% |
| `TOP10_LE_25` | 260 | 1.48x | 33.8% | 166 | 1.33x | 25.9% | 7.2% |
| `SMART_5_PLUS` | 242 | 1.57x | 36.8% | 92 | 1.52x | 29.3% | 8.7% |
| `LIQ_GE_20K` | 26 | 1.63x | 30.8% | 14 | 1.07x | 21.4% | 7.1% |
| `RULE_E_CURRENT` | 66 | 1.49x | 33.3% | 38 | 1.32x | 23.7% | 7.9% |
| `T1_OR_T5_CLEAN` | 26 | 1.52x | 30.8% | 23 | 1.21x | 17.4% | 8.7% |
| `CLEAN_HIGH_LIQ` | 6 | 1.49x | 16.7% | 2 | 1.39x | 0.0% | 0.0% |
| `ALPHA_GE_60_CLEAN` | 40 | 1.44x | 30.0% | 6 | 1.46x | 33.3% | 16.7% |

## 2. CoreSight Real Historical 5m Candle Backtest (Out-of-Sample, 4% Round-Trip Cost)

| Filter | Entry Delay | Exit Rule | Trades | Win % | Avg Net % | Med Net % | Expectancy / $25 |
|---|---|---|---:|---:|---:|---:|---:|
| `ALL_LIQ10K` | 15m_Starter | `S-15_T+30/10` | 2 | 0.0% | -12.08% | -12.08% | $-3.02 |
| `ALL_LIQ10K` | 15m_Starter | `S-25_T+50/15` | 2 | 0.0% | -16.88% | -16.88% | $-4.22 |
| `ALL_LIQ10K` | 15m_Starter | `S-25_TP2x` | 2 | 0.0% | -16.88% | -16.88% | $-4.22 |
| `ALL_LIQ10K` | 15m_Starter | `S-35_T+40/15` | 2 | 0.0% | -21.68% | -21.68% | $-5.42 |
| `ALL_LIQ10K` | 1m_Pro | `S-15_T+30/10` | 2 | 0.0% | -12.36% | -12.36% | $-3.09 |
| `ALL_LIQ10K` | 1m_Pro | `S-25_T+50/15` | 2 | 0.0% | -17.16% | -17.16% | $-4.29 |
| `ALL_LIQ10K` | 1m_Pro | `S-25_TP2x` | 2 | 0.0% | -17.16% | -17.16% | $-4.29 |
| `ALL_LIQ10K` | 1m_Pro | `S-35_T+40/15` | 2 | 0.0% | -21.96% | -21.96% | $-5.49 |
| `RULE_E_CURRENT` | 15m_Starter | `S-15_T+30/10` | 1 | 0.0% | -5.76% | -5.76% | $-1.44 |
| `RULE_E_CURRENT` | 15m_Starter | `S-25_T+50/15` | 1 | 0.0% | -5.76% | -5.76% | $-1.44 |
| `RULE_E_CURRENT` | 15m_Starter | `S-25_TP2x` | 1 | 0.0% | -5.76% | -5.76% | $-1.44 |
| `RULE_E_CURRENT` | 15m_Starter | `S-35_T+40/15` | 1 | 0.0% | -5.76% | -5.76% | $-1.44 |
| `RULE_E_CURRENT` | 1m_Pro | `S-15_T+30/10` | 1 | 0.0% | -6.33% | -6.33% | $-1.58 |
| `RULE_E_CURRENT` | 1m_Pro | `S-25_T+50/15` | 1 | 0.0% | -6.33% | -6.33% | $-1.58 |
| `RULE_E_CURRENT` | 1m_Pro | `S-25_TP2x` | 1 | 0.0% | -6.33% | -6.33% | $-1.58 |
| `RULE_E_CURRENT` | 1m_Pro | `S-35_T+40/15` | 1 | 0.0% | -6.33% | -6.33% | $-1.58 |
| `CLEAN_HIGH_LIQ` | 15m_Starter | `S-15_T+30/10` | 0 | 0.0% | +0.00% | +0.00% | $+0.00 |
| `CLEAN_HIGH_LIQ` | 15m_Starter | `S-25_T+50/15` | 0 | 0.0% | +0.00% | +0.00% | $+0.00 |
| `CLEAN_HIGH_LIQ` | 15m_Starter | `S-25_TP2x` | 0 | 0.0% | +0.00% | +0.00% | $+0.00 |
| `CLEAN_HIGH_LIQ` | 15m_Starter | `S-35_T+40/15` | 0 | 0.0% | +0.00% | +0.00% | $+0.00 |
| `CLEAN_HIGH_LIQ` | 1m_Pro | `S-15_T+30/10` | 0 | 0.0% | +0.00% | +0.00% | $+0.00 |
| `CLEAN_HIGH_LIQ` | 1m_Pro | `S-25_T+50/15` | 0 | 0.0% | +0.00% | +0.00% | $+0.00 |
| `CLEAN_HIGH_LIQ` | 1m_Pro | `S-25_TP2x` | 0 | 0.0% | +0.00% | +0.00% | $+0.00 |
| `CLEAN_HIGH_LIQ` | 1m_Pro | `S-35_T+40/15` | 0 | 0.0% | +0.00% | +0.00% | $+0.00 |
| `T1_OR_T5_CLEAN` | 15m_Starter | `S-15_T+30/10` | 1 | 0.0% | -5.76% | -5.76% | $-1.44 |
| `T1_OR_T5_CLEAN` | 15m_Starter | `S-25_T+50/15` | 1 | 0.0% | -5.76% | -5.76% | $-1.44 |
| `T1_OR_T5_CLEAN` | 15m_Starter | `S-25_TP2x` | 1 | 0.0% | -5.76% | -5.76% | $-1.44 |
| `T1_OR_T5_CLEAN` | 15m_Starter | `S-35_T+40/15` | 1 | 0.0% | -5.76% | -5.76% | $-1.44 |
| `T1_OR_T5_CLEAN` | 1m_Pro | `S-15_T+30/10` | 1 | 0.0% | -6.33% | -6.33% | $-1.58 |
| `T1_OR_T5_CLEAN` | 1m_Pro | `S-25_T+50/15` | 1 | 0.0% | -6.33% | -6.33% | $-1.58 |
| `T1_OR_T5_CLEAN` | 1m_Pro | `S-25_TP2x` | 1 | 0.0% | -6.33% | -6.33% | $-1.58 |
| `T1_OR_T5_CLEAN` | 1m_Pro | `S-35_T+40/15` | 1 | 0.0% | -6.33% | -6.33% | $-1.58 |

## 3. On-Chain Pool Scanner Formats (60% Train n=23878 / 40% Out-of-Sample Test n=15920)

| Format | Exit Rule | Train n | Train Win% | Train Exp | Test n | Test Win% | Test Avg% | Test Exp / $25 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `ALL_TRACKED_BASELINE` | `S-10_T+20/10` | 2196 | 48.0% | $+15.55 | 1175 | 43.1% | +60.97% | $+15.24 |
| `ALL_TRACKED_BASELINE` | `S-15_T+30/10` | 2193 | 48.2% | $+15.65 | 1172 | 43.5% | +61.39% | $+15.35 |
| `ALL_TRACKED_BASELINE` | `S-25_T+50/15` | 2186 | 48.5% | $+15.70 | 1156 | 43.9% | +64.38% | $+16.10 |
| `EARLY_HIGH_BUYERS_CLEAN` | `S-10_T+20/10` | 7 | 85.7% | $+2.18 | 3 | 33.3% | -21.71% | $-5.43 |
| `EARLY_HIGH_BUYERS_CLEAN` | `S-15_T+30/10` | 7 | 85.7% | $+2.18 | 3 | 0.0% | -30.02% | $-7.51 |
| `EARLY_HIGH_BUYERS_CLEAN` | `S-25_T+50/15` | 7 | 100.0% | $+6.32 | 3 | 33.3% | +0.24% | $+0.06 |
| `VELOCITY_BREAKOUT` | `S-10_T+20/10` | 230 | 71.3% | $+25.71 | 125 | 65.6% | +128.48% | $+32.12 |
| `VELOCITY_BREAKOUT` | `S-15_T+30/10` | 230 | 72.2% | $+26.48 | 125 | 66.4% | +128.75% | $+32.19 |
| `VELOCITY_BREAKOUT` | `S-25_T+50/15` | 229 | 73.4% | $+26.69 | 124 | 69.4% | +133.50% | $+33.37 |
| `BROAD_RETAIL_ZERO_CABAL` | `S-10_T+20/10` | 0 | 0.0% | $+0.00 | 0 | 0.0% | +0.00% | $+0.00 |
| `BROAD_RETAIL_ZERO_CABAL` | `S-15_T+30/10` | 0 | 0.0% | $+0.00 | 0 | 0.0% | +0.00% | $+0.00 |
| `BROAD_RETAIL_ZERO_CABAL` | `S-25_T+50/15` | 0 | 0.0% | $+0.00 | 0 | 0.0% | +0.00% | $+0.00 |


## 4. Dec 20 Quant Discovery Sweep (Anti-Honeypot + Fixed Take-Profit)

Re-ran a leak-free, two-dataset sweep (`backup-Thu.db` 39,798 pools + `live_dec20.db` 32,479 pools) using exact `ModelQuoter` constant-product impact, 1% pool fee + $0.05/side, actual market stop fills, and strict future-only entries (`ts > obs_ts + 30s`).

### Key Scam Catch
Raw `PumpSwap` mature-surge rules initially scored `+15.4%` / `+130.0%`, **but symbol-level inspection caught staircase/honeypot traps** (e.g. `GTA 7 VII`, `ACR`, `GEMINI HEL` climbing monotonically and then dropping `-99.9%` in one step). Adding a strict **real two-way market gate** (`sells_h1 >= 20`, `sellers_h1 >= 15`, `buys_h1 <= 6 * sells_h1`, `buys_h1 / buyers_h1 <= 4.0`, `audit_passed != 0`) eliminated those traps and showed that **trailing stops bled badly while fixed Take-Profit captured mature rotations cleanly**.

### Two Strategies Positive in Both Datasets (Deployed as Books H & I)
| Book | Strategy | Exit Rule | HIST (`backup-Thu.db`) | LIVE (`live_dec20.db`) |
|---|---|---|---|---|
| **H** | `Mature survivor rotation` (`age >= 24h`, `liq >= $100k`, `vol_h1 >= $25k`, `buyers >= 50`, `-10% <= chg_h1 <= +15%`, real 2-way, audit pass) | Fixed **TP +35%**, Stop **−15%**, Max **36h** | R7(12h): `n=41, win=46%, avg=+2.2%`; R7(24h): `n=38, win=42%, avg=-0.9%` | R7(24h): **`n=43, win=51%, avg=+2.0%, med=+0.6%`** |
| **I** | `Organic buyer breadth` (`age >= 12h`, `liq >= $80k`, `buyers >= 100`, `buyers > 1.15x sellers`, `-5% <= chg_h1 <= +30%`, real 2-way, audit + cabal pass) | Fixed **TP +40%**, Stop **−20%**, Max **24h** | `R2`: `n=25, win=48%, avg=+4.6%` (`R1`: `n=20, avg=+2.4%`) | `R2`: `n=29, win=41%, avg=+1.0%` (`R1`: `n=23, avg=+3.9%`) |

*Honest note:* Both books show modest positive expectancy (`+1%` to `+4.6%`/trade), still far below `n=100` forward trades. They are deployed **paper-only** alongside untouched Books A–G, with real money hard-locked off.


## 5. Book J — Midcap Memecoin Sweet-Spot (`F12_MIDCAP_FDV_1M_20M_CALM`)

A second cross-dataset sweep tested **FDV/liquidity ratios, multi-timeframe pullbacks, volume acceleration, and midcap caps** under the exact same anti-honeypot real 2-way gate and `ModelQuoter` cost model. **One strategy stood out clearly — positive across all 4 tested fixed-TP exits in both datasets:**

| Exit Rule | HIST (`backup-Thu.db`, `n=18`) | LIVE (`live_dec20.db`, `n=19`) |
|---|---|---|
| **TP +45% / Stop −20% / 36h** *(deployed as Book J)* | `win=44%`, **`avg=+4.0%`**, `med=-0.1%` | **`win=63%`, `avg=+5.4%`, `med=+2.0%`** |
| TP +35% / Stop −15% / 36h | `win=39%`, `avg=+2.3%`, `med=-1.1%` | `win=63%`, `avg=+4.4%`, `med=+2.0%` |
| TP +25% / Stop −15% / 24h | `win=44%`, `avg=+2.9%`, `med=-0.6%` | `win=47%`, `avg=+4.3%`, `med=-2.0%` |
| TP +20% / Stop −12% / 18h | `win=44%`, `avg=+3.0%`, `med=-0.7%` | `win=47%`, `avg=+2.1%`, `med=-2.2%` |

- **Zero rugs** across all 37 audited trades (`n=18` HIST + `n=19` LIVE). Tokenized stocks / wrapped majors (`MCDx`, `GMEx`, `NVDA`, `SPCX`, `PBTC`, `TRX`, `wXRP`) are excluded via `midcap_sweetspot.ignore_symbols`.
- **Deployed paper-only as Book J** alongside untouched Books A–I; real money remains hard-locked off until forward paper trading reaches `n >= 100` with positive expectancy.


## 6. Dec 22 Multi-Angle Quant Discovery (Books K & L — 88,029 Pools)

Tested 7 completely new structural angles across `backup-Thu.db` (39,798 pools) and `live_dec22.db` (48,231 pools): market breadth (risk-on/risk-off), UTC trading sessions, liquidity growth, post-crash bounces, CoreSight dump reversals, Donchian 6h consolidation breakouts, and two-stage breakeven-lock + wide-trail exits.

### Key Findings
- **Rejected cleanly:** 30m persistence (`-27%` / `-15%`), 1h liquidity growth (`-43%` / `-22%`), capitulation flush bounces (`-17%` / `-6%`), and CoreSight post-call dip buying (no clean bounce triggers on 59 tracked pools).
- **Critical Scam Catch — Monotonic Staircases:** Even inside 2-way audited pools, young smooth-climb wash pumps (`red_frac < 30%`, e.g., `NOAF`, `QRL`, `ACR`, `USFF`) faked breakouts. Requiring **`>= 30%` down-bars during the 6h base** strips them out completely.
- **Breakthrough #1 — Book K (`Donchian 6h Breakout + Anti-Staircase + Breakeven-Lock`):**
  - Positive across **all 9 neighboring parameter variants** (`+7.0%` to `+9.5%` combined average per trade, **0% rugs**).
  - Deployed settings (`AGE24_L80K_R1.6_S20_T20`, `BE +20% -> +3% floor`, `trail +35% / 20%`, `max 36h`): **`+1.1%` HIST (`n=17, win=53%`) / `+12.7%` LIVE (`n=20, win=65%`) -> `+7.4%` combined (`n=37`)**.
- **Breakthrough #2 — Book L (`EU/US Session Velocity Breakout + Breakeven-Lock`):**
  - Book F live forensics showed stark session divergence: **`+12.7%` US (14–22 UTC)** and **`+8.7%` EU (08–14 UTC)** vs **`-16.8%` Asia (00–08 UTC)** and **`-10.6%` Late (22–24 UTC)**.
  - Book L restricts Velocity Breakout entries to `08:00–22:00 UTC` and adds a two-stage exit (`stop -15%`, `BE +15% -> +2%`, `trail +30% / 15%`, `max 24h`).

*Real money remains hard-locked off until forward paper trading proves positive expectancy over `n >= 100` trades.*
