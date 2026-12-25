# Hyperliquid Perpetual Futures — 90-Day 3-Fold Walk-Forward Backtest

Evaluated **Dec 25, 2026** on real Hyperliquid public data (`35` most liquid perpetuals, `2,161` hourly bars = `90.0` days, real hourly funding rates, `0.06%/side` = `0.12%` round-trip fee + slippage).

- **Macro context (BTC 90d buy-and-hold):** Fold 1 `−4.5%` | Fold 2 `−25.8%` | Fold 3 `−17.2%` | **Total `−41.3%`** (`BTC ~$49.4k`, `SOL ~$60.8`).
- That explains why **all 12 long-only Solana DEX memecoin books bled** — fighting both a `−41%` bear market AND `2%–4%` round-trip swap fees.

## Deployed Winners (Paper-Only: Books M & N)

### Book M — Dollar-Neutral Funding-Rate Carry (`5L / 5S`, 72h avg funding, 48h rebalance)
| Torture Test | Fold 1 | Fold 2 | Fold 3 | 90d Total | Sharpe | Max DD |
|---|---:|---:|---:|---:|---:|---:|
| Base (`0.12%` RT) | `+5.2%` | `+16.3%` | `+6.0%` | **`+29.7%`** | `+2.75` | `−12.9%` |
| **1h Execution Lag** | `+5.9%` | `+16.3%` | `+6.0%` | **`+30.7%`** | `+2.83` | `−12.8%` |
| **Double Fees (`0.24%` RT)** | `+5.4%` | `+15.6%` | `+5.4%` | **`+28.3%`** | `+2.64` | `−13.4%` |
| `K=3` basket (1h lag) | `+10.9%` | `+10.3%` | `+7.7%` | **`+31.7%`** | `+2.20` | `−22.1%` |

- **P&L decomposition (Base):** Price spread `+17.4%` + Funding collected `+12.6%` − Fees `−1.9%`. **BTC correlation: `−0.11`.**
- **Concentration caveat (honest):** Dropping top 3 contributors (`INIT`, `STRK`, `ZRO`) reduced 90d return to `−0.8%` (`+5.5%`, `+6.7%`, `−11.9%`). That is why live forward paper testing is mandatory before real capital.

### Book N — BTC-Regime-Gated Z-Score Mean Reversion (Short `≥ +2.5σ`; Long `≤ −2.8σ` if BTC > EMA168)
| Torture Test | Fold 1 | Fold 2 | Fold 3 | 90d Total | Sharpe | Max DD | Trades | Win % | Avg/Trade |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Base (`0.12%` RT, next-bar open)** | `+21.9%` | `+73.8%` | `−0.8%` | **`+110.0%`** | **`+6.22`** | **`−11.9%`** | `124` | **`67%`** | **`+3.10%`** |
| **Double Fees (`0.24%` RT)** | `+20.8%` | `+72.2%` | `−2.0%` | **`+103.7%`** | `+5.97` | `−12.1%` | `124` | `66%` | `+2.98%` |
| `lb=48h` neighbor | `+25.6%` | `+71.2%` | `−22.2%` | `+67.2%` | `+4.15` | `−27.0%` | `141` | `62%` | `+1.99%` |
| `z_short=2.8` neighbor | `+20.2%` | `+51.4%` | `−8.0%` | `+67.4%` | `+4.54` | `−14.9%` | `112` | `67%` | `+2.43%` |
| `lb=96h` neighbor | `+7.7%` | `+56.3%` | `−10.2%` | `+51.3%` | `+3.60` | `−18.0%` | `115` | `63%` | `+1.90%` |

- **Exits:** Stop `−10%`, TP `+12%`, Max hold `72h`, Max `5` concurrent positions (`20%` equity each = `1.0×` max gross leverage), `24h` per-coin cooldown.
- **Safety:** Real money stays hard-locked off until forward live paper trading confirms expectancy.
