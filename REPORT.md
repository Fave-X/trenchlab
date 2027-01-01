# TrenchLab report

Updated: 2027-01-01 06:12 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           4087
passed SCOUT         5
  killed by SCORE    1
  killed by AUDIT    2
FINAL PASS           2

top kill reasons at first sighting (a pool can have several):
  too_young                     3911
  few_unique_buyers             3905
  liquidity_low                 3721
  volume_below_liquidity        3045
  wash_churn                    1397
  sells_dominate                1215
  overheated                     349
  missing                        159
  too_old                        133
  lp_not_locked                    1

OUTCOMES (median price change from first sighting / first pass; 166 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    2   +10.6%   -11.1%   -46.3%      -       0%
SCOUT PASS, killed later      3   +12.1%   +10.1%   -72.5%      -      67%
KILLED (tracked)            444    -0.0%    -0.6%    -2.5%      -      23%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
wash_churn                      4    +47.2%       -       0%
too_old                         4     -1.8%       -       0%
too_young                       4    -99.0%       -      50%
overheated                      2+38667692.6%       -       0%
volume_below_liquidity          1   -100.0%       -     100%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         2    -86.2%       -     100%
70-79       2    -46.3%       -       0%
<60         1    +37.0%       -       0%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none       49     +0.3%     +0.0%       -      10%
<15%       14     +0.3%     -1.4%       -      14%
30%+        1     +0.0%       -         -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none       47     +0.2%     +0.0%       -       9%
<20%       15     +2.3%    -57.0%       -      20%
20%+        2       -         -         -       0%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%       64     +0.2%     +0.0%       -      11%
tokens analysed: 43 | helius credits today: 1390/25000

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
  -25%     12%    2     0%    -30.5%   -30.5%   -30.9%
  -25%     20%    2     0%    -30.5%   -30.5%   -30.9%
  -25%     30%    2     0%    -30.5%   -30.5%   -30.9%
  best so far: stop -6%, trail from +12% -> avg -22.8% per trade over n=2
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J             K             L
started                  12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10
equity                       $489.15       $493.34       $500.00       $479.97       $500.00       $492.36       $500.00       $498.43       $494.65       $490.78       $488.14       $495.97
return                         -2.2%         -1.3%         +0.0%         -4.0%         +0.0%         -1.5%         +0.0%         -0.3%         -1.1%         -1.8%         -2.4%         -0.8%
closed trades                      2             2             0             1             0             2             0             4             2             1             2             1
win rate                          0%            0%             -            0%             -            0%             -           25%            0%            0%            0%            0%
avg net / trade               -21.8%        -13.4%             -        -80.1%             -        -23.0%             -         -0.6%        -22.1%        -30.4%        -21.9%        -16.1%
expectancy $/trade            $-5.42        $-3.33             -       $-20.03             -        $-2.87             -        $-0.17        $-5.50        $-7.70        $-5.45        $-4.03
max drawdown                   -3.4%         -1.3%          0.0%         -4.0%          0.0%         -1.6%          0.0%         -1.7%         -3.8%         -3.6%         -3.3%         -0.8%
open now                           0             1             0             0             0             1             0             5             3             5             4             0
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
signals skipped by the sizer/risk rules: already_traded_token 11

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $493.34 (-1.3%) | cash $468.67 | open 1 | max drawdown -1.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 2 | win 0/2 (0%) | avg net -13.4% | realized $-6.66 | expectancy $-3.33/trade
exits: stop 2
  (n=2 < 100: noise, not evidence)
open:
  $LEANBOY     cost $24.67  now $24.67 (+0.0%)  held 0.0h
last trades:
  Optimi       $25.00 -> $22.43 (-10.3%)  stop  0.3h
  SAM          $24.87 -> $20.78 (-16.5%)  stop  0.8h
signals skipped by the sizer/risk rules: setup_rejected:sellers_dominate_now 35, setup_rejected:b_received 9, setup_rejected:b_bundled 6, setup_rejected:dumping_now 1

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
equity $492.36 (-1.5%) | cash $481.89 | open 1 | max drawdown -1.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 2 | win 0/2 (0%) | avg net -23.0% | realized $-5.75 | expectancy $-2.87/trade
exits: stop 2
  (n=2 < 100: noise, not evidence)
open:
  $LEANBOY     cost $12.36  now $10.47 (-15.3%)  held 0.4h
last trades:
  SOLC         $12.50 -> $9.91 (-20.7%)  stop  1.1h
  2027         $12.44 -> $9.28 (-25.4%)  stop  4.5h
signals skipped by the sizer/risk rules: already_traded_token 6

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
equity $498.43 (-0.3%) | cash $374.21 | open 5 | max drawdown -1.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 4 | win 1/4 (25%) | avg net -0.6% | realized $-0.69 | expectancy $-0.17/trade
exits: stop 3, tp 1
  (n=4 < 100: noise, not evidence)
open:
  TROLL        cost $25.00  now $25.60 (+2.4%)  held 12.0h
  STONK        cost $24.88  now $24.34 (-2.2%)  held 11.4h
  CLAUDIA      cost $25.23  now $25.01 (-0.9%)  held 6.0h
  Punch        cost $25.04  now $25.52 (+1.9%)  held 4.4h
  KINS         cost $24.95  now $23.76 (-4.8%)  held 0.2h
last trades:
  SOLC         $25.00 -> $36.24 (+45.0%)  tp  0.8h
  Max          $25.00 -> $21.16 (-15.4%)  stop  0.9h
  AINN         $25.25 -> $21.16 (-16.2%)  stop  0.8h
  three        $25.35 -> $21.35 (-15.8%)  stop  9.2h
signals skipped by the sizer/risk rules: already_traded_token 113, max_open_positions 15

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $494.65 (-1.1%) | cash $413.94 | open 3 | max drawdown -3.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 2 | win 0/2 (0%) | avg net -22.1% | realized $-11.01 | expectancy $-5.50/trade
exits: stop 2
  (n=2 < 100: noise, not evidence)
open:
  SOLC         cost $25.00  now $27.47 (+9.9%)  held 11.7h
  STONK        cost $25.12  now $24.66 (-1.8%)  held 11.2h
  Max          cost $24.93  now $28.58 (+14.6%)  held 8.9h
last trades:
  AINN         $24.93 -> $19.18 (-23.0%)  stop  9.5h
  three        $24.99 -> $19.73 (-21.1%)  stop  9.0h
signals skipped by the sizer/risk rules: already_traded_token 54, max_open_positions 22

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $490.78 (-1.8%) | cash $367.08 | open 5 | max drawdown -3.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 0/1 (0%) | avg net -30.4% | realized $-7.70 | expectancy $-7.70/trade
exits: stop 1
  (n=1 < 100: noise, not evidence)
open:
  SOLC         cost $25.00  now $29.09 (+16.4%)  held 12.0h
  Max          cost $25.00  now $25.77 (+3.1%)  held 12.0h
  three        cost $25.15  now $21.63 (-14.0%)  held 9.5h
  CLAUDIA      cost $25.29  now $25.06 (-0.9%)  held 6.0h
  PINO         cost $24.78  now $22.15 (-10.6%)  held 4.0h
last trades:
  AINN         $25.33 -> $17.63 (-30.4%)  stop  1.2h
signals skipped by the sizer/risk rules: already_traded_token 114, max_open_positions 12

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $488.14 (-2.4%) | cash $391.19 | open 4 | max drawdown -3.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 2 | win 0/2 (0%) | avg net -21.9% | realized $-10.90 | expectancy $-5.45/trade
exits: stop 2
  (n=2 < 100: noise, not evidence)
open:
  AgenC        cost $24.50  now $24.13 (-1.5%)  held 5.9h
  PINO         cost $24.54  now $24.82 (+1.1%)  held 5.9h
  Max          cost $24.42  now $23.22 (-4.9%)  held 5.0h
  KINS         cost $24.45  now $24.78 (+1.3%)  held 1.9h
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
equity $509.52 (+1.9%) | cash $499.70 | open 10 | funding $+0.92 | max drawdown -1.4%
ledger reconciles: YES
open:
  LONG  MINA       $50.00  entry 0.041988 -> 0.040106 (-1.77, fnd +0.469)
  LONG  BANANA     $50.00  entry 4.2221 -> 5.19 (+11.81, fnd +0.350)
  LONG  TAO        $50.00  entry 156.86 -> 153.7 (-1.01, fnd -0.001)
  LONG  CC         $50.00  entry 0.097939 -> 0.10372 (+2.97, fnd +0.018)
  LONG  WLD        $50.00  entry 0.22677 -> 0.2319 (+1.18, fnd +0.052)
  SHORT LTC        $50.00  entry 39.967 -> 39.632 (+0.43, fnd +0.007)
  SHORT MON        $50.00  entry 0.008422 -> 0.009165 (-4.41, fnd +0.002)
  SHORT NEAR       $50.00  entry 2.5275 -> 2.5548 (-0.53, fnd +0.008)
  SHORT VVV        $50.00  entry 34.51 -> 35.438 (-1.34, fnd +0.007)
  SHORT USELESS    $50.00  entry 0.10121 -> 0.096189 (+2.49, fnd +0.008)

================================================================
HYPERLIQUID PERPS BOOK N: Hyperliquid Regime Z-Score (short +2.5s; long -2.8s if BTC>EMA168)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $507.65 (+1.5%) | cash $499.76 | open 4 | funding $+0.04 | max drawdown -1.2%
ledger reconciles: YES
open:
  LONG  ONDO       $100.00  entry 0.1331 -> 0.13805 (+3.79, fnd +0.075)
  LONG  USELESS    $100.00  entry 0.10121 -> 0.096189 (-4.98, fnd -0.015)
  LONG  FARTCOIN   $100.00  entry 0.05999 -> 0.06015 (+0.25, fnd -0.014)
  LONG  MON        $100.00  entry 0.008422 -> 0.009165 (+8.82, fnd -0.004)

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
