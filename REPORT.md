# TrenchLab report

Updated: 2026-12-31 20:21 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           843
passed SCOUT         1
  killed by SCORE    0
  killed by AUDIT    1
FINAL PASS           0

top kill reasons at first sighting (a pool can have several):
  few_unique_buyers              796
  too_young                      763
  liquidity_low                  692
  volume_below_liquidity         612
  sells_dominate                 280
  wash_churn                     266
  missing                         72
  too_old                         62
  overheated                      59
  lp_not_locked                    1

OUTCOMES (median price change from first sighting / first pass; 21 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
SCOUT PASS, killed later      1    +4.7%   +10.1%      -        -       0%
KILLED (tracked)            125    -0.1%    -0.1%      -        -      14%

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
none       17     +0.2%       -         -       6%
<15%        3     -3.1%       -         -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none       20     +0.1%       -         -       5%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%       20     +0.1%       -         -       5%
tokens analysed: 9 | helius credits today: 545/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  no passes with price data yet - let it collect for a few days

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J             K             L
started                  12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10
equity                       $500.00       $500.00       $500.00       $479.97       $500.00       $497.41       $500.00       $506.69       $499.71       $501.78       $500.00       $495.97
return                         +0.0%         +0.0%         +0.0%         -4.0%         +0.0%         -0.5%         +0.0%         +1.3%         -0.1%         +0.4%         +0.0%         -0.8%
closed trades                      0             0             0             1             0             1             0             2             0             0             0             1
win rate                           -             -             -            0%             -            0%             -           50%             -             -             -            0%
avg net / trade                    -             -             -        -80.1%             -        -20.7%             -        +14.8%             -             -             -        -16.1%
expectancy $/trade                 -             -             -       $-20.03             -        $-2.59             -        $+3.70             -             -             -        $-4.03
max drawdown                    0.0%          0.0%          0.0%         -4.0%          0.0%         -0.5%          0.0%         -0.5%         -1.7%         -1.2%          0.0%         -0.8%
open now                           0             0             0             0             0             0             0             2             3             2             0             0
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
signals skipped by the sizer/risk rules: setup_rejected:sellers_dominate_now 1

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
equity $506.69 (+1.3%) | cash $457.52 | open 2 | max drawdown -0.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 2 | win 1/2 (50%) | avg net +14.8% | realized $+7.40 | expectancy $+3.70/trade
exits: tp 1, stop 1
  (n=2 < 100: noise, not evidence)
open:
  TROLL        cost $25.00  now $24.47 (-2.1%)  held 2.2h
  STONK        cost $24.88  now $24.70 (-0.7%)  held 1.5h
last trades:
  SOLC         $25.00 -> $36.24 (+45.0%)  tp  0.8h
  Max          $25.00 -> $21.16 (-15.4%)  stop  0.9h
signals skipped by the sizer/risk rules: already_traded_token 22

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $499.71 (-0.1%) | cash $424.95 | open 3 | max drawdown -1.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
open:
  SOLC         cost $25.00  now $28.15 (+12.6%)  held 1.9h
  AINN         cost $24.93  now $21.82 (-12.5%)  held 1.5h
  STONK        cost $25.12  now $24.79 (-1.3%)  held 1.4h
signals skipped by the sizer/risk rules: already_traded_token 5

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $501.78 (+0.4%) | cash $450.00 | open 2 | max drawdown -1.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
open:
  SOLC         cost $25.00  now $29.81 (+19.2%)  held 2.2h
  Max          cost $25.00  now $21.98 (-12.1%)  held 2.2h
signals skipped by the sizer/risk rules: already_traded_token 15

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
equity $498.98 (-0.2%) | cash $499.70 | open 10 | funding $+0.09 | max drawdown -0.8%
ledger reconciles: YES
open:
  LONG  MINA       $50.00  entry 0.041988 -> 0.042382 (+0.53, fnd +0.060)
  LONG  BANANA     $50.00  entry 4.2221 -> 4.1066 (-1.35, fnd +0.014)
  LONG  TAO        $50.00  entry 156.86 -> 155.07 (-0.57, fnd +0.000)
  LONG  CC         $50.00  entry 0.097939 -> 0.099521 (+0.81, fnd +0.000)
  LONG  WLD        $50.00  entry 0.22677 -> 0.22802 (+0.28, fnd +0.009)
  SHORT LTC        $50.00  entry 39.967 -> 39.84 (+0.16, fnd +0.001)
  SHORT MON        $50.00  entry 0.008422 -> 0.008676 (-1.51, fnd +0.000)
  SHORT NEAR       $50.00  entry 2.5275 -> 2.5014 (+0.52, fnd +0.001)
  SHORT VVV        $50.00  entry 34.51 -> 34.665 (-0.22, fnd +0.001)
  SHORT USELESS    $50.00  entry 0.10121 -> 0.09992 (+0.64, fnd +0.001)

================================================================
HYPERLIQUID PERPS BOOK N: Hyperliquid Regime Z-Score (short +2.5s; long -2.8s if BTC>EMA168)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $502.63 (+0.5%) | cash $499.76 | open 4 | funding $+0.01 | max drawdown -0.4%
ledger reconciles: YES
open:
  LONG  ONDO       $100.00  entry 0.1331 -> 0.1347 (+1.22, fnd +0.018)
  LONG  USELESS    $100.00  entry 0.10121 -> 0.09992 (-1.28, fnd -0.003)
  LONG  FARTCOIN   $100.00  entry 0.05999 -> 0.05994 (-0.09, fnd -0.003)
  LONG  MON        $100.00  entry 0.008422 -> 0.008676 (+3.02, fnd -0.001)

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
