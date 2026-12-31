# TrenchLab report

Updated: 2026-12-31 22:21 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           1504
passed SCOUT         3
  killed by SCORE    0
  killed by AUDIT    2
FINAL PASS           1

top kill reasons at first sighting (a pool can have several):
  few_unique_buyers             1437
  too_young                     1402
  liquidity_low                 1305
  volume_below_liquidity        1125
  sells_dominate                 481
  wash_churn                     450
  overheated                     104
  missing                         88
  too_old                         81
  lp_not_locked                    1

OUTCOMES (median price change from first sighting / first pass; 55 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    1      -        -        -        -       0%
SCOUT PASS, killed later      2   +10.1%   +10.1%      -        -     100%
KILLED (tracked)            194    -0.1%    -0.6%    +1.2%      -      14%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_old                         3     +6.5%       -       0%
too_young                       2       -         -       0%
wash_churn                      1    +47.2%       -       0%
volume_below_liquidity          1       -         -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         2       -         -     100%
70-79       1       -         -       0%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none       25     +0.0%    +13.4%       -      12%
<15%       10     -3.1%    +16.7%       -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none       27     +0.0%    +13.4%       -       7%
<20%        8     +2.4%       -         -      12%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%       35     +0.0%    +13.4%       -       9%
tokens analysed: 21 | helius credits today: 1277/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%    1   100%    +23.0%   +23.0%   +23.0%
   -6%     20%    1   100%    +23.0%   +23.0%   +23.0%
   -6%     30%    1   100%    +23.0%   +23.0%   +23.0%
  -10%     12%    1   100%    +23.0%   +23.0%   +23.0%
  -10%     20%    1   100%    +23.0%   +23.0%   +23.0%
  -10%     30%    1   100%    +23.0%   +23.0%   +23.0%
  -15%     12%    1   100%    +23.0%   +23.0%   +23.0%
  -15%     20%    1   100%    +23.0%   +23.0%   +23.0%
  -15%     30%    1   100%    +23.0%   +23.0%   +23.0%
  -25%     12%    1   100%    +23.0%   +23.0%   +23.0%
  -25%     20%    1   100%    +23.0%   +23.0%   +23.0%
  -25%     30%    1   100%    +23.0%   +23.0%   +23.0%
  best so far: stop -6%, trail from +12% -> avg +23.0% per trade over n=1
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J             K             L
started                  12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10
equity                       $506.15       $499.37       $500.00       $479.97       $500.00       $497.41       $500.00       $506.08       $504.15       $506.53       $494.08       $495.97
return                         +1.2%         -0.1%         +0.0%         -4.0%         +0.0%         -0.5%         +0.0%         +1.2%         +0.8%         +1.3%         -1.2%         -0.8%
closed trades                      0             0             0             1             0             1             0             2             0             0             1             1
win rate                           -             -             -            0%             -            0%             -           50%             -             -            0%            0%
avg net / trade                    -             -             -        -80.1%             -        -20.7%             -        +14.8%             -             -        -23.7%        -16.1%
expectancy $/trade                 -             -             -       $-20.03             -        $-2.59             -        $+3.70             -             -        $-5.92        $-4.03
max drawdown                    0.0%         -0.1%          0.0%         -4.0%          0.0%         -0.5%          0.0%         -0.5%         -2.0%         -1.4%         -1.2%         -0.8%
open now                           1             1             0             0             0             0             0             3             5             3             0             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $506.15 (+1.2%) | cash $475.00 | open 1 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
open:
  Optimi       cost $25.00  now $31.15 (+24.6%)  held 0.2h

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $499.37 (-0.1%) | cash $475.00 | open 1 | max drawdown -0.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
open:
  Optimi       cost $25.00  now $24.37 (-2.5%)  held 0.2h
signals skipped by the sizer/risk rules: setup_rejected:b_received 5, setup_rejected:sellers_dominate_now 3, setup_rejected:dumping_now 1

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
equity $506.08 (+1.2%) | cash $432.17 | open 3 | max drawdown -0.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 2 | win 1/2 (50%) | avg net +14.8% | realized $+7.40 | expectancy $+3.70/trade
exits: tp 1, stop 1
  (n=2 < 100: noise, not evidence)
open:
  TROLL        cost $25.00  now $24.72 (-1.1%)  held 4.2h
  STONK        cost $24.88  now $25.10 (+0.9%)  held 3.5h
  three        cost $25.35  now $24.10 (-4.9%)  held 1.7h
last trades:
  SOLC         $25.00 -> $36.24 (+45.0%)  tp  0.8h
  Max          $25.00 -> $21.16 (-15.4%)  stop  0.9h
signals skipped by the sizer/risk rules: already_traded_token 46

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $504.15 (+0.8%) | cash $375.03 | open 5 | max drawdown -2.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
open:
  SOLC         cost $25.00  now $31.73 (+26.9%)  held 3.9h
  AINN         cost $24.93  now $24.02 (-3.6%)  held 3.5h
  STONK        cost $25.12  now $25.19 (+0.3%)  held 3.4h
  three        cost $24.99  now $21.37 (-14.5%)  held 1.9h
  Max          cost $24.93  now $26.81 (+7.5%)  held 1.0h
signals skipped by the sizer/risk rules: already_traded_token 22, max_open_positions 1

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $506.53 (+1.3%) | cash $424.85 | open 3 | max drawdown -1.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
open:
  SOLC         cost $25.00  now $33.60 (+34.4%)  held 4.2h
  Max          cost $25.00  now $24.17 (-3.3%)  held 4.2h
  three        cost $25.15  now $23.91 (-4.9%)  held 1.7h
signals skipped by the sizer/risk rules: already_traded_token 39

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $494.08 (-1.2%) | cash $494.08 | open 0 | max drawdown -1.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 0/1 (0%) | avg net -23.7% | realized $-5.92 | expectancy $-5.92/trade
exits: stop 1
  (n=1 < 100: noise, not evidence)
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
equity $504.93 (+1.0%) | cash $499.70 | open 10 | funding $+0.27 | max drawdown -0.8%
ledger reconciles: YES
open:
  LONG  MINA       $50.00  entry 0.041988 -> 0.041084 (-0.93, fnd +0.148)
  LONG  BANANA     $50.00  entry 4.2221 -> 4.6272 (+4.88, fnd +0.085)
  LONG  TAO        $50.00  entry 156.86 -> 156.64 (-0.07, fnd -0.001)
  LONG  CC         $50.00  entry 0.097939 -> 0.10209 (+2.13, fnd +0.012)
  LONG  WLD        $50.00  entry 0.22677 -> 0.22643 (-0.05, fnd +0.021)
  SHORT LTC        $50.00  entry 39.967 -> 40.146 (-0.22, fnd +0.003)
  SHORT MON        $50.00  entry 0.008422 -> 0.008562 (-0.83, fnd +0.000)
  SHORT NEAR       $50.00  entry 2.5275 -> 2.5247 (+0.06, fnd +0.003)
  SHORT VVV        $50.00  entry 34.51 -> 34.836 (-0.47, fnd +0.003)
  SHORT USELESS    $50.00  entry 0.10121 -> 0.099718 (+0.74, fnd +0.003)

================================================================
HYPERLIQUID PERPS BOOK N: Hyperliquid Regime Z-Score (short +2.5s; long -2.8s if BTC>EMA168)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $502.12 (+0.4%) | cash $499.76 | open 4 | funding $+0.02 | max drawdown -0.8%
ledger reconciles: YES
open:
  LONG  ONDO       $100.00  entry 0.1331 -> 0.13512 (+1.55, fnd +0.035)
  LONG  USELESS    $100.00  entry 0.10121 -> 0.099718 (-1.48, fnd -0.005)
  LONG  FARTCOIN   $100.00  entry 0.05999 -> 0.06037 (+0.63, fnd -0.005)
  LONG  MON        $100.00  entry 0.008422 -> 0.008562 (+1.66, fnd -0.001)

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
