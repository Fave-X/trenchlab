# TrenchLab report

Updated: 2026-12-31 20:51 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           1000
passed SCOUT         1
  killed by SCORE    0
  killed by AUDIT    1
FINAL PASS           0

top kill reasons at first sighting (a pool can have several):
  few_unique_buyers              948
  too_young                      915
  liquidity_low                  834
  volume_below_liquidity         731
  sells_dominate                 320
  wash_churn                     308
  missing                         77
  overheated                      73
  too_old                         65
  lp_not_locked                    1

OUTCOMES (median price change from first sighting / first pass; 30 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
SCOUT PASS, killed later      1    +4.7%   +10.1%      -        -       0%
KILLED (tracked)            144    -0.1%    -0.6%      -        -      14%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_old                         2       -         -       0%
wash_churn                      1       -         -       0%
volume_below_liquidity          1       -         -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         1       -         -       0%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none       18     +0.0%       -         -       6%
<15%        3     -3.1%       -         -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none       21     +0.0%       -         -       5%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%       21     +0.0%       -         -       5%
tokens analysed: 10 | helius credits today: 623/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  no passes with price data yet - let it collect for a few days

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J             K             L
started                  12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10
equity                       $500.00       $500.00       $500.00       $479.97       $500.00       $497.41       $500.00       $506.05       $499.35       $504.79       $500.00       $495.97
return                         +0.0%         +0.0%         +0.0%         -4.0%         +0.0%         -0.5%         +0.0%         +1.2%         -0.1%         +1.0%         +0.0%         -0.8%
closed trades                      0             0             0             1             0             1             0             2             0             0             0             1
win rate                           -             -             -            0%             -            0%             -           50%             -             -             -            0%
avg net / trade                    -             -             -        -80.1%             -        -20.7%             -        +14.8%             -             -             -        -16.1%
expectancy $/trade                 -             -             -       $-20.03             -        $-2.59             -        $+3.70             -             -             -        $-4.03
max drawdown                    0.0%          0.0%          0.0%         -4.0%          0.0%         -0.5%          0.0%         -0.5%         -2.0%         -1.2%          0.0%         -0.8%
open now                           0             0             0             0             0             0             0             3             4             3             0             0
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
signals skipped by the sizer/risk rules: setup_rejected:sellers_dominate_now 1, setup_rejected:b_received 1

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
equity $506.05 (+1.2%) | cash $432.17 | open 3 | max drawdown -0.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 2 | win 1/2 (50%) | avg net +14.8% | realized $+7.40 | expectancy $+3.70/trade
exits: tp 1, stop 1
  (n=2 < 100: noise, not evidence)
open:
  TROLL        cost $25.00  now $24.85 (-0.6%)  held 2.7h
  STONK        cost $24.88  now $24.71 (-0.7%)  held 2.0h
  three        cost $25.35  now $24.32 (-4.1%)  held 0.2h
last trades:
  SOLC         $25.00 -> $36.24 (+45.0%)  tp  0.8h
  Max          $25.00 -> $21.16 (-15.4%)  stop  0.9h
signals skipped by the sizer/risk rules: already_traded_token 29

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $499.35 (-0.1%) | cash $399.96 | open 4 | max drawdown -2.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
open:
  SOLC         cost $25.00  now $31.75 (+27.0%)  held 2.4h
  AINN         cost $24.93  now $21.32 (-14.5%)  held 2.0h
  STONK        cost $25.12  now $24.75 (-1.5%)  held 1.9h
  three        cost $24.99  now $21.56 (-13.7%)  held 0.4h
signals skipped by the sizer/risk rules: already_traded_token 10

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $504.79 (+1.0%) | cash $424.85 | open 3 | max drawdown -1.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
open:
  SOLC         cost $25.00  now $33.62 (+34.5%)  held 2.7h
  Max          cost $25.00  now $22.19 (-11.2%)  held 2.7h
  three        cost $25.15  now $24.13 (-4.1%)  held 0.2h
signals skipped by the sizer/risk rules: already_traded_token 22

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
equity $498.26 (-0.3%) | cash $499.70 | open 10 | funding $+0.12 | max drawdown -0.8%
ledger reconciles: YES
open:
  LONG  MINA       $50.00  entry 0.041988 -> 0.042241 (+0.38, fnd +0.081)
  LONG  BANANA     $50.00  entry 4.2221 -> 4.0309 (-2.24, fnd +0.022)
  LONG  TAO        $50.00  entry 156.86 -> 154.71 (-0.68, fnd +0.000)
  LONG  CC         $50.00  entry 0.097939 -> 0.10007 (+1.09, fnd +0.000)
  LONG  WLD        $50.00  entry 0.22677 -> 0.22395 (-0.61, fnd +0.011)
  SHORT LTC        $50.00  entry 39.967 -> 39.725 (+0.30, fnd +0.002)
  SHORT MON        $50.00  entry 0.008422 -> 0.008574 (-0.90, fnd +0.001)
  SHORT NEAR       $50.00  entry 2.5275 -> 2.5186 (+0.18, fnd +0.002)
  SHORT VVV        $50.00  entry 34.51 -> 34.781 (-0.39, fnd +0.002)
  SHORT USELESS    $50.00  entry 0.10121 -> 0.098291 (+1.44, fnd +0.002)

================================================================
HYPERLIQUID PERPS BOOK N: Hyperliquid Regime Z-Score (short +2.5s; long -2.8s if BTC>EMA168)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $499.96 (-0.0%) | cash $499.76 | open 4 | funding $+0.02 | max drawdown -0.7%
ledger reconciles: YES
open:
  LONG  ONDO       $100.00  entry 0.1331 -> 0.13401 (+0.71, fnd +0.024)
  LONG  USELESS    $100.00  entry 0.10121 -> 0.098291 (-2.89, fnd -0.003)
  LONG  FARTCOIN   $100.00  entry 0.05999 -> 0.06034 (+0.58, fnd -0.003)
  LONG  MON        $100.00  entry 0.008422 -> 0.008574 (+1.80, fnd -0.001)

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
smart money 1-4          172   172     1.42x    37%     9%
smart money 5+            96    96     1.58x    32%     8%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
