# TrenchLab report

Updated: 2026-12-31 18:51 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           313
passed SCOUT         0
  killed by SCORE    0
  killed by AUDIT    0
FINAL PASS           0

top kill reasons at first sighting (a pool can have several):
  few_unique_buyers              289
  too_young                      270
  liquidity_low                  241
  volume_below_liquidity         220
  sells_dominate                 113
  wash_churn                     112
  missing                         36
  too_old                         34
  overheated                      22

OUTCOMES (median price change from first sighting / first pass; 2 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
KILLED (tracked)             52    -0.3%      -        -        -       2%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_old                         2       -         -       0%
wash_churn                      1       -         -       0%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none        2       -         -         -       0%
<15%        3       -         -         -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none        5       -         -         -       0%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%        5       -         -         -       0%
tokens analysed: 4 | helius credits today: 280/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  no passes with price data yet - let it collect for a few days

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J             K             L
started                  12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10
equity                       $500.00       $500.00       $500.00       $500.00       $500.00       $500.00       $500.00       $500.03       $502.36       $500.84       $500.00       $500.00
return                         +0.0%         +0.0%         +0.0%         +0.0%         +0.0%         +0.0%         +0.0%         +0.0%         +0.5%         +0.2%         +0.0%         +0.0%
closed trades                      0             0             0             0             0             0             0             0             0             0             0             0
win rate                           -             -             -             -             -             -             -             -             -             -             -             -
avg net / trade                    -             -             -             -             -             -             -             -             -             -             -             -
expectancy $/trade                 -             -             -             -             -             -             -             -             -             -             -             -
max drawdown                    0.0%          0.0%          0.0%          0.0%          0.0%          0.0%          0.0%         -0.5%         -0.3%         -0.5%          0.0%          0.0%
open now                           0             0             0             0             0             0             0             4             2             2             0             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: - | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: - | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)

================================================================
PAPER BOOK C: copy-trading watched wallets (30s delay, mirror exits)
  pricing: - | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)

BOOK C per wallet  (watching 3 wallets, 0 wallet trades seen)
  no copied trades yet

================================================================
PAPER BOOK D: CoreSight alerts (raw, 15m Starter delay)
  pricing: - | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: - | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: - | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)

================================================================
PAPER BOOK G: CoreSight Tier 1/5 clean (wide -25% stop, +50% trail)
  pricing: - | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)

================================================================
PAPER BOOK H: Mature survivor rotation (age >= 24h, liq >= $100k, fixed TP +35%)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $500.03 (+0.0%) | cash $400.12 | open 4 | max drawdown -0.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
open:
  TROLL        cost $25.00  now $24.18 (-3.3%)  held 0.7h
  SOLC         cost $25.00  now $28.98 (+15.9%)  held 0.7h
  Max          cost $25.00  now $21.87 (-12.5%)  held 0.7h
  STONK        cost $24.88  now $24.88 (+0.0%)  held 0.0h
signals skipped by the sizer/risk rules: already_traded_token 6

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $502.36 (+0.5%) | cash $450.07 | open 2 | max drawdown -0.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
open:
  SOLC         cost $25.00  now $27.36 (+9.5%)  held 0.3h
  AINN         cost $24.93  now $24.93 (+0.0%)  held 0.0h
signals skipped by the sizer/risk rules: already_traded_token 1

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $500.84 (+0.2%) | cash $450.00 | open 2 | max drawdown -0.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
open:
  SOLC         cost $25.00  now $28.98 (+15.9%)  held 0.7h
  Max          cost $25.00  now $21.87 (-12.5%)  held 0.7h
signals skipped by the sizer/risk rules: already_traded_token 6

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: - | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)

================================================================
PAPER BOOK L: EU/US velocity breakout (08-22 UTC, BE+trail)
  pricing: - | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)

================================================================
HYPERLIQUID PERPS BOOK M: Hyperliquid Funding Carry (5L/5S dollar-neutral, 48h rebal)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $499.85 (-0.0%) | cash $499.70 | open 10 | funding $+0.03 | max drawdown -0.3%
ledger reconciles: YES
open:
  LONG  MINA       $50.00  entry 0.041988 -> 0.041883 (-0.10, fnd +0.021)
  LONG  BANANA     $50.00  entry 4.2221 -> 4.1504 (-0.85, fnd +0.003)
  LONG  TAO        $50.00  entry 156.86 -> 157.88 (+0.33, fnd +0.000)
  LONG  CC         $50.00  entry 0.097939 -> 0.099147 (+0.62, fnd -0.000)
  LONG  WLD        $50.00  entry 0.22677 -> 0.22489 (-0.41, fnd +0.002)
  SHORT LTC        $50.00  entry 39.967 -> 39.84 (+0.16, fnd +0.000)
  SHORT MON        $50.00  entry 0.008422 -> 0.008472 (-0.30, fnd +0.000)
  SHORT NEAR       $50.00  entry 2.5275 -> 2.529 (-0.03, fnd +0.000)
  SHORT VVV        $50.00  entry 34.51 -> 34.605 (-0.14, fnd +0.000)
  SHORT USELESS    $50.00  entry 0.10121 -> 0.099432 (+0.88, fnd +0.000)

================================================================
HYPERLIQUID PERPS BOOK N: Hyperliquid Regime Z-Score (short +2.5s; long -2.8s if BTC>EMA168)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $498.84 (-0.2%) | cash $499.76 | open 4 | funding $+0.00 | max drawdown -0.3%
ledger reconciles: YES
open:
  LONG  ONDO       $100.00  entry 0.1331 -> 0.13409 (+0.75, fnd +0.004)
  LONG  USELESS    $100.00  entry 0.10121 -> 0.099432 (-1.76, fnd -0.001)
  LONG  FARTCOIN   $100.00  entry 0.05999 -> 0.05969 (-0.50, fnd -0.001)
  LONG  MON        $100.00  entry 0.008422 -> 0.008472 (+0.59, fnd -0.001)

CORESIGHT ARCHIVE (488 calls archived, 488 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             488   488     1.45x    33%     9%
tier 1                   116   116     1.36x    33%     9%
tier 2                   279   279     1.48x    32%     8%
tier 3                    56    56     1.34x    32%    14%
tier 5                    37    37     1.68x    43%     8%
bundler 0%               120   120     1.39x    32%     9%
bundler >0-20%            90    90     1.38x    29%     3%
bundler >20%             278   278     1.48x    35%    11%
smart money 0            221   221     1.45x    30%     9%
smart money 1-4          171   171     1.43x    37%     9%
smart money 5+            96    96     1.58x    32%     8%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
