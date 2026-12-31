# TrenchLab report

Updated: 2026-12-31 23:41 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           1932
passed SCOUT         3
  killed by SCORE    0
  killed by AUDIT    2
FINAL PASS           1

top kill reasons at first sighting (a pool can have several):
  few_unique_buyers             1845
  too_young                     1810
  liquidity_low                 1697
  volume_below_liquidity        1449
  sells_dominate                 598
  wash_churn                     588
  overheated                     139
  missing                        104
  too_old                         97
  lp_not_locked                    1

OUTCOMES (median price change from first sighting / first pass; 74 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    1   +17.9%   -29.5%      -        -       0%
SCOUT PASS, killed later      2   +10.1%   -45.0%   -72.5%      -     100%
KILLED (tracked)            241    -0.0%    -0.6%    -0.6%      -      16%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_old                         3     +6.5%       -       0%
too_young                       2       -         -      50%
wash_churn                      1    +47.2%       -       0%
volume_below_liquidity          1       -         -     100%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         2    -72.5%       -     100%
70-79       1       -         -       0%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none       31     +0.1%     +0.0%       -      13%
<15%       11     -3.1%    +16.7%       -       9%
bundled     n   +1h med   +4h med  +24h med   rug%
none       33     +0.1%     +0.0%       -       9%
<20%        9    -50.4%       -         -      22%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%       42     +0.0%     +0.0%       -      12%
tokens analysed: 24 | helius credits today: 1454/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%    1     0%    -30.9%   -30.9%   -30.9%
   -6%     20%    1     0%    -30.9%   -30.9%   -30.9%
   -6%     30%    1     0%    -30.9%   -30.9%   -30.9%
  -10%     12%    1     0%    -30.9%   -30.9%   -30.9%
  -10%     20%    1     0%    -30.9%   -30.9%   -30.9%
  -10%     30%    1     0%    -30.9%   -30.9%   -30.9%
  -15%     12%    1     0%    -30.9%   -30.9%   -30.9%
  -15%     20%    1     0%    -30.9%   -30.9%   -30.9%
  -15%     30%    1     0%    -30.9%   -30.9%   -30.9%
  -25%     12%    1     0%    -30.9%   -30.9%   -30.9%
  -25%     20%    1     0%    -30.9%   -30.9%   -30.9%
  -25%     30%    1     0%    -30.9%   -30.9%   -30.9%
  best so far: stop -6%, trail from +12% -> avg -30.9% per trade over n=1
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J             K             L
started                  12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10
equity                       $492.48       $497.43       $500.00       $479.97       $500.00       $497.41       $500.00       $505.19       $506.70       $504.52       $494.08       $495.97
return                         -1.5%         -0.5%         +0.0%         -4.0%         +0.0%         -0.5%         +0.0%         +1.0%         +1.3%         +0.9%         -1.2%         -0.8%
closed trades                      1             1             0             1             0             1             0             2             0             0             1             1
win rate                          0%            0%             -            0%             -            0%             -           50%             -             -            0%            0%
avg net / trade               -30.1%        -10.3%             -        -80.1%             -        -20.7%             -        +14.8%             -             -        -23.7%        -16.1%
expectancy $/trade            $-7.52        $-2.57             -       $-20.03             -        $-2.59             -        $+3.70             -             -        $-5.92        $-4.03
max drawdown                   -2.7%         -0.5%          0.0%         -4.0%          0.0%         -0.5%          0.0%         -0.5%         -2.0%         -1.4%         -1.2%         -0.8%
open now                           0             0             0             0             0             0             0             3             5             3             1             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $492.48 (-1.5%) | cash $492.48 | open 0 | max drawdown -2.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 0/1 (0%) | avg net -30.1% | realized $-7.52 | expectancy $-7.52/trade
exits: stop 1
  (n=1 < 100: noise, not evidence)
last trades:
  Optimi       $25.00 -> $17.48 (-30.1%)  stop  0.5h

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $497.43 (-0.5%) | cash $497.43 | open 0 | max drawdown -0.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 0/1 (0%) | avg net -10.3% | realized $-2.57 | expectancy $-2.57/trade
exits: stop 1
  (n=1 < 100: noise, not evidence)
last trades:
  Optimi       $25.00 -> $22.43 (-10.3%)  stop  0.3h
signals skipped by the sizer/risk rules: setup_rejected:sellers_dominate_now 11, setup_rejected:b_received 7, setup_rejected:dumping_now 1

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
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $479.97 (-4.0%) | cash $479.97 | open 0 | max drawdown -4.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 0/1 (0%) | avg net -80.1% | realized $-20.03 | expectancy $-20.03/trade
exits: stop 1
  (n=1 < 100: noise, not evidence)
last trades:
  1st          $25.00 -> $4.97 (-80.1%)  stop  0.2h

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: - | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 1

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $497.41 (-0.5%) | cash $497.41 | open 0 | max drawdown -0.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 0/1 (0%) | avg net -20.7% | realized $-2.59 | expectancy $-2.59/trade
exits: stop 1
  (n=1 < 100: noise, not evidence)
last trades:
  SOLC         $12.50 -> $9.91 (-20.7%)  stop  1.1h
signals skipped by the sizer/risk rules: already_traded_token 4

================================================================
PAPER BOOK G: CoreSight Tier 1/5 clean (wide -25% stop, +50% trail)
  pricing: - | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
signals skipped by the sizer/risk rules: cs_g:tier_3_excluded 1

================================================================
PAPER BOOK H: Mature survivor rotation (age >= 24h, liq >= $100k, fixed TP +35%)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $505.19 (+1.0%) | cash $432.17 | open 3 | max drawdown -0.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 2 | win 1/2 (50%) | avg net +14.8% | realized $+7.40 | expectancy $+3.70/trade
exits: tp 1, stop 1
  (n=2 < 100: noise, not evidence)
open:
  TROLL        cost $25.00  now $24.45 (-2.2%)  held 5.5h
  STONK        cost $24.88  now $24.89 (+0.0%)  held 4.9h
  three        cost $25.35  now $23.68 (-6.6%)  held 3.0h
last trades:
  SOLC         $25.00 -> $36.24 (+45.0%)  tp  0.8h
  Max          $25.00 -> $21.16 (-15.4%)  stop  0.9h
signals skipped by the sizer/risk rules: already_traded_token 60

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $506.70 (+1.3%) | cash $375.03 | open 5 | max drawdown -2.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
open:
  SOLC         cost $25.00  now $29.18 (+16.7%)  held 5.2h
  AINN         cost $24.93  now $28.56 (+14.6%)  held 4.9h
  STONK        cost $25.12  now $24.90 (-0.9%)  held 4.7h
  three        cost $24.99  now $21.00 (-16.0%)  held 3.2h
  Max          cost $24.93  now $28.04 (+12.5%)  held 2.4h
signals skipped by the sizer/risk rules: already_traded_token 29, max_open_positions 2

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $504.52 (+0.9%) | cash $424.85 | open 3 | max drawdown -1.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
open:
  SOLC         cost $25.00  now $30.90 (+23.6%)  held 5.5h
  Max          cost $25.00  now $25.28 (+1.1%)  held 5.5h
  three        cost $25.15  now $23.49 (-6.6%)  held 3.0h
signals skipped by the sizer/risk rules: already_traded_token 53

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $494.08 (-1.2%) | cash $469.38 | open 1 | max drawdown -1.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 0/1 (0%) | avg net -23.7% | realized $-5.92 | expectancy $-5.92/trade
exits: stop 1
  (n=1 < 100: noise, not evidence)
open:
  Snape        cost $24.70  now $24.70 (+0.0%)  held 0.0h
last trades:
  AINN         $25.00 -> $19.08 (-23.7%)  stop  0.8h

================================================================
PAPER BOOK L: EU/US velocity breakout (08-22 UTC, BE+trail)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $495.97 (-0.8%) | cash $495.97 | open 0 | max drawdown -0.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 0/1 (0%) | avg net -16.1% | realized $-4.03 | expectancy $-4.03/trade
exits: stop 1
  (n=1 < 100: noise, not evidence)
last trades:
  SOLC         $25.00 -> $20.97 (-16.1%)  stop  0.5h
signals skipped by the sizer/risk rules: already_traded_token 4

================================================================
HYPERLIQUID PERPS BOOK M: Hyperliquid Funding Carry (5L/5S dollar-neutral, 48h rebal)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $510.85 (+2.2%) | cash $499.70 | open 10 | funding $+0.45 | max drawdown -0.8%
ledger reconciles: YES
open:
  LONG  MINA       $50.00  entry 0.041988 -> 0.041136 (-0.82, fnd +0.197)
  LONG  BANANA     $50.00  entry 4.2221 -> 4.6482 (+5.24, fnd +0.195)
  LONG  TAO        $50.00  entry 156.86 -> 155.71 (-0.37, fnd -0.001)
  LONG  CC         $50.00  entry 0.097939 -> 0.11044 (+6.40, fnd +0.018)
  LONG  WLD        $50.00  entry 0.22677 -> 0.22581 (-0.18, fnd +0.030)
  SHORT LTC        $50.00  entry 39.967 -> 39.946 (+0.03, fnd +0.003)
  SHORT MON        $50.00  entry 0.008422 -> 0.008597 (-1.04, fnd +0.000)
  SHORT NEAR       $50.00  entry 2.5275 -> 2.5141 (+0.27, fnd +0.003)
  SHORT VVV        $50.00  entry 34.51 -> 34.786 (-0.40, fnd +0.003)
  SHORT USELESS    $50.00  entry 0.10121 -> 0.097133 (+2.02, fnd +0.003)

================================================================
HYPERLIQUID PERPS BOOK N: Hyperliquid Regime Z-Score (short +2.5s; long -2.8s if BTC>EMA168)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $497.86 (-0.4%) | cash $499.76 | open 4 | funding $+0.03 | max drawdown -1.2%
ledger reconciles: YES
open:
  LONG  ONDO       $100.00  entry 0.1331 -> 0.13406 (+0.76, fnd +0.043)
  LONG  USELESS    $100.00  entry 0.10121 -> 0.097133 (-4.04, fnd -0.007)
  LONG  FARTCOIN   $100.00  entry 0.05999 -> 0.05957 (-0.71, fnd -0.007)
  LONG  MON        $100.00  entry 0.008422 -> 0.008597 (+2.08, fnd -0.001)

CORESIGHT ARCHIVE (489 calls archived, 489 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             489   489     1.45x    33%     9%
tier 1                   116   116     1.36x    33%     9%
tier 2                   279   279     1.48x    32%     8%
tier 3                    57    57     1.34x    32%    14%
tier 5                    37    37     1.68x    43%     8%
bundler 0%               120   120     1.39x    32%     9%
bundler >0-20%            90    90     1.38x    29%     3%
bundler >20%             279   279     1.48x    34%    11%
smart money 0            221   221     1.45x    30%     9%
smart money 1-4          172   172     1.42x    37%    10%
smart money 5+            96    96     1.58x    32%     8%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
