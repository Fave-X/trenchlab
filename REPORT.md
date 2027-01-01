# TrenchLab report

Updated: 2027-01-01 03:42 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           3263
passed SCOUT         5
  killed by SCORE    1
  killed by AUDIT    2
FINAL PASS           2

top kill reasons at first sighting (a pool can have several):
  few_unique_buyers             3117
  too_young                     3106
  liquidity_low                 2941
  volume_below_liquidity        2445
  wash_churn                    1094
  sells_dominate                 962
  overheated                     278
  missing                        151
  too_old                        120
  lp_not_locked                    1

OUTCOMES (median price change from first sighting / first pass; 119 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    2   +10.6%   -11.1%   -46.3%      -       0%
SCOUT PASS, killed later      3   +12.1%   +10.1%   -72.5%      -      67%
KILLED (tracked)            344    -0.0%    -0.6%    -1.3%      -      20%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
wash_churn                      4    +47.2%       -       0%
too_old                         4     -0.4%       -       0%
too_young                       4    -99.0%       -      25%
volume_below_liquidity          1   -100.0%       -     100%
overheated                      1       -         -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         2    -86.2%       -     100%
70-79       2    -46.3%       -       0%
<60         1    +37.0%       -       0%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none       44     +0.2%     +0.0%       -       9%
<15%       13     -2.4%     -2.5%       -       8%
bundled     n   +1h med   +4h med  +24h med   rug%
none       42     +0.1%     +0.0%       -       7%
<20%       14     +0.3%    -99.0%       -      14%
20%+        1       -         -         -       0%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%       57     +0.1%     +0.0%       -       9%
tokens analysed: 37 | helius credits today: 948/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%    2     0%    -22.8%   -22.8%   -30.9%
   -6%     20%    2     0%    -22.8%   -22.8%   -30.9%
   -6%     30%    2     0%    -22.8%   -22.8%   -30.9%
  -10%     12%    2     0%    -22.8%   -22.8%   -30.9%
  -10%     20%    2     0%    -22.8%   -22.8%   -30.9%
  -10%     30%    2     0%    -22.8%   -22.8%   -30.9%
  -15%     12%    2     0%    -24.8%   -24.8%   -30.9%
  -15%     20%    2     0%    -24.8%   -24.8%   -30.9%
  -15%     30%    2     0%    -24.8%   -24.8%   -30.9%
  -25%     12%    2    50%    -13.9%   -13.9%   -30.9%
  -25%     20%    2    50%    -13.9%   -13.9%   -30.9%
  -25%     30%    2    50%    -13.9%   -13.9%   -30.9%
  best so far: stop -25%, trail from +12% -> avg -13.9% per trade over n=2
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J             K             L
started                  12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10
equity                       $489.15       $498.23       $500.00       $479.97       $500.00       $499.00       $500.00       $502.11       $500.33       $491.96       $488.83       $495.97
return                         -2.2%         -0.4%         +0.0%         -4.0%         +0.0%         -0.2%         +0.0%         +0.4%         +0.1%         -1.6%         -2.2%         -0.8%
closed trades                      2             1             0             1             0             1             0             3             0             1             2             1
win rate                          0%            0%             -            0%             -            0%             -           33%             -            0%            0%            0%
avg net / trade               -21.8%        -10.3%             -        -80.1%             -        -20.7%             -         +4.5%             -        -30.4%        -21.9%        -16.1%
expectancy $/trade            $-5.42        $-2.57             -       $-20.03             -        $-2.59             -        $+1.10             -        $-7.70        $-5.45        $-4.03
max drawdown                   -3.4%         -1.0%          0.0%         -4.0%          0.0%         -0.7%          0.0%         -1.6%         -3.0%         -3.2%         -2.6%         -0.8%
open now                           0             1             0             0             0             1             0             5             5             5             3             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $489.15 (-2.2%) | cash $489.15 | open 0 | max drawdown -3.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 2 | win 0/2 (0%) | avg net -21.8% | realized $-10.85 | expectancy $-5.42/trade
exits: stop 2
  (n=2 < 100: noise, not evidence)
last trades:
  Optimi       $25.00 -> $17.48 (-30.1%)  stop  0.5h
  SF           $24.62 -> $21.29 (-13.5%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 7

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $498.23 (-0.4%) | cash $472.56 | open 1 | max drawdown -1.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 0/1 (0%) | avg net -10.3% | realized $-2.57 | expectancy $-2.57/trade
exits: stop 1
  (n=1 < 100: noise, not evidence)
open:
  SAM          cost $24.87  now $25.67 (+3.2%)  held 0.5h
last trades:
  Optimi       $25.00 -> $22.43 (-10.3%)  stop  0.3h
signals skipped by the sizer/risk rules: setup_rejected:sellers_dominate_now 28, setup_rejected:b_received 9, setup_rejected:b_bundled 6, setup_rejected:dumping_now 1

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
signals skipped by the sizer/risk rules: cs:liquidity_too_low 1

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: - | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 2

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $499.00 (-0.2%) | cash $484.97 | open 1 | max drawdown -0.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 0/1 (0%) | avg net -20.7% | realized $-2.59 | expectancy $-2.59/trade
exits: stop 1
  (n=1 < 100: noise, not evidence)
open:
  2027         cost $12.44  now $14.03 (+12.8%)  held 2.9h
last trades:
  SOLC         $12.50 -> $9.91 (-20.7%)  stop  1.1h
signals skipped by the sizer/risk rules: already_traded_token 4

================================================================
PAPER BOOK G: CoreSight Tier 1/5 clean (wide -25% stop, +50% trail)
  pricing: - | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
signals skipped by the sizer/risk rules: cs_g:tier_3_excluded 1, cs_g:tier_2_excluded 1

================================================================
PAPER BOOK H: Mature survivor rotation (age >= 24h, liq >= $100k, fixed TP +35%)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $502.11 (+0.4%) | cash $377.81 | open 5 | max drawdown -1.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 3 | win 1/3 (33%) | avg net +4.5% | realized $+3.31 | expectancy $+1.10/trade
exits: stop 2, tp 1
  (n=3 < 100: noise, not evidence)
open:
  TROLL        cost $25.00  now $26.53 (+6.1%)  held 9.5h
  STONK        cost $24.88  now $24.82 (-0.2%)  held 8.9h
  three        cost $25.35  now $23.24 (-8.3%)  held 7.0h
  CLAUDIA      cost $25.23  now $24.53 (-2.8%)  held 3.5h
  Punch        cost $25.04  now $25.18 (+0.6%)  held 1.9h
last trades:
  SOLC         $25.00 -> $36.24 (+45.0%)  tp  0.8h
  Max          $25.00 -> $21.16 (-15.4%)  stop  0.9h
  AINN         $25.25 -> $21.16 (-16.2%)  stop  0.8h
signals skipped by the sizer/risk rules: already_traded_token 104, max_open_positions 9

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $500.33 (+0.1%) | cash $375.03 | open 5 | max drawdown -3.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
open:
  SOLC         cost $25.00  now $27.42 (+9.7%)  held 9.2h
  AINN         cost $24.93  now $22.95 (-7.9%)  held 8.9h
  STONK        cost $25.12  now $24.79 (-1.3%)  held 8.7h
  three        cost $24.99  now $20.61 (-17.5%)  held 7.2h
  Max          cost $24.93  now $29.54 (+18.5%)  held 6.4h
signals skipped by the sizer/risk rules: already_traded_token 51, max_open_positions 22

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $491.96 (-1.6%) | cash $367.08 | open 5 | max drawdown -3.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 0/1 (0%) | avg net -30.4% | realized $-7.70 | expectancy $-7.70/trade
exits: stop 1
  (n=1 < 100: noise, not evidence)
open:
  SOLC         cost $25.00  now $29.04 (+16.1%)  held 9.5h
  Max          cost $25.00  now $26.63 (+6.5%)  held 9.5h
  three        cost $25.15  now $23.06 (-8.3%)  held 7.0h
  CLAUDIA      cost $25.29  now $24.59 (-2.8%)  held 3.5h
  PINO         cost $24.78  now $21.56 (-13.0%)  held 1.5h
last trades:
  AINN         $25.33 -> $17.63 (-30.4%)  stop  1.2h
signals skipped by the sizer/risk rules: already_traded_token 102, max_open_positions 12

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $488.83 (-2.2%) | cash $415.64 | open 3 | max drawdown -2.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 2 | win 0/2 (0%) | avg net -21.9% | realized $-10.90 | expectancy $-5.45/trade
exits: stop 2
  (n=2 < 100: noise, not evidence)
open:
  AgenC        cost $24.50  now $25.02 (+2.1%)  held 3.4h
  PINO         cost $24.54  now $24.16 (-1.5%)  held 3.4h
  Max          cost $24.42  now $24.00 (-1.7%)  held 2.5h
last trades:
  AINN         $25.00 -> $19.08 (-23.7%)  stop  0.8h
  Snape        $24.70 -> $19.73 (-20.1%)  stop  1.3h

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
equity $515.96 (+3.2%) | cash $499.70 | open 10 | funding $+0.78 | max drawdown -0.9%
ledger reconciles: YES
open:
  LONG  MINA       $50.00  entry 0.041988 -> 0.041171 (-0.60, fnd +0.378)
  LONG  BANANA     $50.00  entry 4.2221 -> 5.4317 (+14.63, fnd +0.307)
  LONG  TAO        $50.00  entry 156.86 -> 155.07 (-0.57, fnd -0.001)
  LONG  CC         $50.00  entry 0.097939 -> 0.10408 (+3.16, fnd +0.020)
  LONG  WLD        $50.00  entry 0.22677 -> 0.22974 (+0.70, fnd +0.047)
  SHORT LTC        $50.00  entry 39.967 -> 39.876 (+0.12, fnd +0.006)
  SHORT MON        $50.00  entry 0.008422 -> 0.008803 (-2.26, fnd +0.001)
  SHORT NEAR       $50.00  entry 2.5275 -> 2.5015 (+0.52, fnd +0.006)
  SHORT VVV        $50.00  entry 34.51 -> 35.556 (-1.51, fnd +0.006)
  SHORT USELESS    $50.00  entry 0.10121 -> 0.097037 (+2.07, fnd +0.006)

================================================================
HYPERLIQUID PERPS BOOK N: Hyperliquid Regime Z-Score (short +2.5s; long -2.8s if BTC>EMA168)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $502.60 (+0.5%) | cash $499.76 | open 4 | funding $+0.04 | max drawdown -1.2%
ledger reconciles: YES
open:
  LONG  ONDO       $100.00  entry 0.1331 -> 0.13691 (+2.93, fnd +0.069)
  LONG  USELESS    $100.00  entry 0.10121 -> 0.097037 (-4.13, fnd -0.012)
  LONG  FARTCOIN   $100.00  entry 0.05999 -> 0.05971 (-0.48, fnd -0.011)
  LONG  MON        $100.00  entry 0.008422 -> 0.008803 (+4.52, fnd -0.001)

CORESIGHT ARCHIVE (490 calls archived, 490 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             490   490     1.45x    33%     9%
tier 1                   116   116     1.36x    33%     9%
tier 2                   280   280     1.47x    32%     8%
tier 3                    57    57     1.34x    32%    14%
tier 5                    37    37     1.68x    43%     8%
bundler 0%               120   120     1.39x    32%     9%
bundler >0-20%            90    90     1.38x    29%     3%
bundler >20%             280   280     1.47x    34%    11%
smart money 0            221   221     1.45x    30%     9%
smart money 1-4          173   173     1.43x    37%    10%
smart money 5+            96    96     1.58x    32%     8%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
