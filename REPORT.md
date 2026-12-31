# TrenchLab report

Updated: 2026-12-31 19:11 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           476
passed SCOUT         1
  killed by SCORE    0
  killed by AUDIT    1
FINAL PASS           0

top kill reasons at first sighting (a pool can have several):
  few_unique_buyers              442
  too_young                      412
  liquidity_low                  371
  volume_below_liquidity         338
  wash_churn                     171
  sells_dominate                 165
  too_old                         51
  missing                         43
  overheated                      34
  lp_not_locked                    1

OUTCOMES (median price change from first sighting / first pass; 8 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
SCOUT PASS, killed later      1      -        -        -        -       0%
KILLED (tracked)             82    -0.2%    -1.2%      -        -       4%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_old                         2       -         -       0%
wash_churn                      1       -         -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         1       -         -       0%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none        6     +7.7%       -         -       0%
<15%        3     -3.1%       -         -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none        9     +5.5%       -         -       0%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%        9     +5.5%       -         -       0%
tokens analysed: 6 | helius credits today: 414/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  no passes with price data yet - let it collect for a few days

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J             K             L
started                  12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10
equity                       $500.00       $500.00       $500.00       $500.00       $500.00       $498.66       $500.00       $506.18       $503.00       $504.04       $500.00       $497.42
return                         +0.0%         +0.0%         +0.0%         +0.0%         +0.0%         -0.3%         +0.0%         +1.2%         +0.6%         +0.8%         +0.0%         -0.5%
closed trades                      0             0             0             0             0             0             0             2             0             0             0             0
win rate                           -             -             -             -             -             -             -           50%             -             -             -             -
avg net / trade                    -             -             -             -             -             -             -        +14.8%             -             -             -             -
expectancy $/trade                 -             -             -             -             -             -             -        $+3.70             -             -             -             -
max drawdown                    0.0%          0.0%          0.0%          0.0%          0.0%         -0.3%          0.0%         -0.5%         -0.9%         -0.7%          0.0%         -0.5%
open now                           0             0             0             0             0             1             0             2             3             2             0             1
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
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $498.66 (-0.3%) | cash $487.50 | open 1 | max drawdown -0.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
open:
  SOLC         cost $12.50  now $11.16 (-10.7%)  held 0.2h
signals skipped by the sizer/risk rules: already_traded_token 1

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
equity $506.18 (+1.2%) | cash $457.52 | open 2 | max drawdown -0.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 2 | win 1/2 (50%) | avg net +14.8% | realized $+7.40 | expectancy $+3.70/trade
exits: tp 1, stop 1
  (n=2 < 100: noise, not evidence)
open:
  TROLL        cost $25.00  now $24.42 (-2.3%)  held 1.0h
  STONK        cost $24.88  now $24.24 (-2.6%)  held 0.3h
last trades:
  SOLC         $25.00 -> $36.24 (+45.0%)  tp  0.8h
  Max          $25.00 -> $21.16 (-15.4%)  stop  0.9h
signals skipped by the sizer/risk rules: already_traded_token 9

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $503.00 (+0.6%) | cash $424.95 | open 3 | max drawdown -0.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
open:
  SOLC         cost $25.00  now $31.05 (+24.2%)  held 0.7h
  AINN         cost $24.93  now $22.43 (-10.0%)  held 0.3h
  STONK        cost $25.12  now $24.57 (-2.2%)  held 0.2h
signals skipped by the sizer/risk rules: already_traded_token 2

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $504.04 (+0.8%) | cash $450.00 | open 2 | max drawdown -0.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
open:
  SOLC         cost $25.00  now $32.88 (+31.5%)  held 1.0h
  Max          cost $25.00  now $21.16 (-15.4%)  held 1.0h
signals skipped by the sizer/risk rules: already_traded_token 6

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: - | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)

================================================================
PAPER BOOK L: EU/US velocity breakout (08-22 UTC, BE+trail)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $497.42 (-0.5%) | cash $475.00 | open 1 | max drawdown -0.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
open:
  SOLC         cost $25.00  now $22.42 (-10.3%)  held 0.2h
signals skipped by the sizer/risk rules: already_traded_token 1

================================================================
HYPERLIQUID PERPS BOOK M: Hyperliquid Funding Carry (5L/5S dollar-neutral, 48h rebal)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $498.85 (-0.2%) | cash $499.70 | open 10 | funding $+0.04 | max drawdown -0.5%
ledger reconciles: YES
open:
  LONG  MINA       $50.00  entry 0.041988 -> 0.041868 (-0.11, fnd +0.028)
  LONG  BANANA     $50.00  entry 4.2221 -> 4.1351 (-1.03, fnd +0.005)
  LONG  TAO        $50.00  entry 156.86 -> 155.32 (-0.49, fnd +0.000)
  LONG  CC         $50.00  entry 0.097939 -> 0.099629 (+0.86, fnd -0.000)
  LONG  WLD        $50.00  entry 0.22677 -> 0.2244 (-0.52, fnd +0.004)
  SHORT LTC        $50.00  entry 39.967 -> 39.899 (+0.09, fnd +0.001)
  SHORT MON        $50.00  entry 0.008422 -> 0.008548 (-0.75, fnd +0.000)
  SHORT NEAR       $50.00  entry 2.5275 -> 2.5167 (+0.21, fnd +0.001)
  SHORT VVV        $50.00  entry 34.51 -> 34.723 (-0.31, fnd +0.001)
  SHORT USELESS    $50.00  entry 0.10121 -> 0.098796 (+1.19, fnd +0.001)

================================================================
HYPERLIQUID PERPS BOOK N: Hyperliquid Regime Z-Score (short +2.5s; long -2.8s if BTC>EMA168)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $500.13 (+0.0%) | cash $499.76 | open 4 | funding $+0.00 | max drawdown -0.4%
ledger reconciles: YES
open:
  LONG  ONDO       $100.00  entry 0.1331 -> 0.13511 (+1.52, fnd +0.006)
  LONG  USELESS    $100.00  entry 0.10121 -> 0.098796 (-2.39, fnd -0.001)
  LONG  FARTCOIN   $100.00  entry 0.05999 -> 0.05984 (-0.25, fnd -0.001)
  LONG  MON        $100.00  entry 0.008422 -> 0.008548 (+1.50, fnd -0.001)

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
