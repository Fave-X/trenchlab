# TrenchLab report

Updated: 2027-01-01 08:52 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           4960
passed SCOUT         6
  killed by SCORE    1
  killed by AUDIT    3
FINAL PASS           2

top kill reasons at first sighting (a pool can have several):
  too_young                     4769
  few_unique_buyers             4726
  liquidity_low                 4533
  volume_below_liquidity        3689
  wash_churn                    1732
  sells_dominate                1495
  overheated                     445
  missing                        169
  too_old                        139
  lp_not_locked                    1

OUTCOMES (median price change from first sighting / first pass; 219 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    2   +10.6%   -11.1%    -1.7%      -       0%
SCOUT PASS, killed later      4    +8.4%   +10.1%   -72.5%      -      50%
KILLED (tracked)            570    +0.0%    -0.3%    -3.8%      -      23%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                       6    -99.5%       -      33%
wash_churn                      4   +102.6%       -       0%
too_old                         4     -1.8%       -       0%
overheated                      4+38667692.6%       -      25%
volume_below_liquidity          1   -100.0%       -     100%
liquidity_low                   1       -         -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         2    -86.2%       -     100%
70-79       3     -1.7%       -       0%
<60         1    +37.0%       -       0%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none       55     +0.4%     +0.1%       -      13%
<15%       20     +1.8%     -1.4%       -      15%
30%+        1     +0.0%     +0.0%       -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none       52     +0.3%     +0.1%       -      12%
<20%       22     +2.3%    -57.0%       -      18%
20%+        2       -         -         -       0%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%       76     +0.4%     +0.0%       -      13%
tokens analysed: 54 | helius credits today: 2091/25000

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
equity                       $489.15       $489.13       $500.00       $479.97       $500.00       $491.35       $500.00       $508.86       $488.63       $483.22       $496.16       $495.97
return                         -2.2%         -2.2%         +0.0%         -4.0%         +0.0%         -1.7%         +0.0%         +1.8%         -2.3%         -3.4%         -0.8%         -0.8%
closed trades                      2             3             0             1             0             3             0             5             2             1             2             1
win rate                          0%            0%             -            0%             -            0%             -           40%            0%            0%            0%            0%
avg net / trade               -21.8%        -14.6%             -        -80.1%             -        -23.2%             -         +7.3%        -22.1%        -30.4%        -21.9%        -16.1%
expectancy $/trade            $-5.42        $-3.62             -       $-20.03             -        $-2.88             -        $+1.80        $-5.50        $-7.70        $-5.45        $-4.03
max drawdown                   -3.4%         -2.2%          0.0%         -4.0%          0.0%         -1.8%          0.0%         -1.7%         -5.0%         -4.9%         -3.3%         -0.8%
open now                           0             0             0             0             0             0             0             4             4             5             4             0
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
equity $489.13 (-2.2%) | cash $489.13 | open 0 | max drawdown -2.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 3 | win 0/3 (0%) | avg net -14.6% | realized $-10.87 | expectancy $-3.62/trade
exits: stop 3
  (n=3 < 100: noise, not evidence)
last trades:
  Optimi       $25.00 -> $22.43 (-10.3%)  stop  0.3h
  SAM          $24.87 -> $20.78 (-16.5%)  stop  0.8h
  $LEANBOY     $24.67 -> $20.46 (-17.0%)  stop  0.2h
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
signals skipped by the sizer/risk rules: cs:liquidity_too_low 2

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: - | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 3

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $491.35 (-1.7%) | cash $491.35 | open 0 | max drawdown -1.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 3 | win 0/3 (0%) | avg net -23.2% | realized $-8.65 | expectancy $-2.88/trade
exits: stop 3
  (n=3 < 100: noise, not evidence)
last trades:
  SOLC         $12.50 -> $9.91 (-20.7%)  stop  1.1h
  2027         $12.44 -> $9.28 (-25.4%)  stop  4.5h
  $LEANBOY     $12.36 -> $9.45 (-23.5%)  stop  0.5h
signals skipped by the sizer/risk rules: already_traded_token 8

================================================================
PAPER BOOK G: CoreSight Tier 1/5 clean (wide -25% stop, +50% trail)
  pricing: - | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
signals skipped by the sizer/risk rules: cs_g:tier_2_excluded 2, cs_g:tier_3_excluded 1

================================================================
PAPER BOOK H: Mature survivor rotation (age >= 24h, liq >= $100k, fixed TP +35%)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $508.86 (+1.8%) | cash $408.85 | open 4 | max drawdown -1.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 5 | win 2/5 (40%) | avg net +7.3% | realized $+9.00 | expectancy $+1.80/trade
exits: stop 3, tp 2
  (n=5 < 100: noise, not evidence)
open:
  TROLL        cost $25.00  now $25.35 (+1.4%)  held 14.7h
  STONK        cost $24.88  now $25.06 (+0.7%)  held 14.0h
  CLAUDIA      cost $25.23  now $24.44 (-3.1%)  held 8.7h
  Punch        cost $25.04  now $25.16 (+0.5%)  held 7.0h
last trades:
  SOLC         $25.00 -> $36.24 (+45.0%)  tp  0.8h
  Max          $25.00 -> $21.16 (-15.4%)  stop  0.9h
  AINN         $25.25 -> $21.16 (-16.2%)  stop  0.8h
  three        $25.35 -> $21.35 (-15.8%)  stop  9.2h
  KINS         $24.95 -> $34.64 (+38.8%)  tp  1.8h
signals skipped by the sizer/risk rules: already_traded_token 133, max_open_positions 15

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $488.63 (-2.3%) | cash $389.51 | open 4 | max drawdown -5.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 2 | win 0/2 (0%) | avg net -22.1% | realized $-11.01 | expectancy $-5.50/trade
exits: stop 2
  (n=2 < 100: noise, not evidence)
open:
  SOLC         cost $25.00  now $22.86 (-8.6%)  held 14.4h
  STONK        cost $25.12  now $25.37 (+1.0%)  held 13.9h
  Max          cost $24.93  now $26.46 (+6.1%)  held 11.5h
  KINS         cost $24.43  now $24.43 (+0.0%)  held 0.0h
last trades:
  AINN         $24.93 -> $19.18 (-23.0%)  stop  9.5h
  three        $24.99 -> $19.73 (-21.1%)  stop  9.0h
signals skipped by the sizer/risk rules: already_traded_token 59, max_open_positions 22

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $483.22 (-3.4%) | cash $367.08 | open 5 | max drawdown -4.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 0/1 (0%) | avg net -30.4% | realized $-7.70 | expectancy $-7.70/trade
exits: stop 1
  (n=1 < 100: noise, not evidence)
open:
  SOLC         cost $25.00  now $24.21 (-3.2%)  held 14.7h
  Max          cost $25.00  now $23.86 (-4.6%)  held 14.7h
  three        cost $25.15  now $23.04 (-8.4%)  held 12.2h
  CLAUDIA      cost $25.29  now $24.50 (-3.1%)  held 8.7h
  PINO         cost $24.78  now $20.53 (-17.2%)  held 6.7h
last trades:
  AINN         $25.33 -> $17.63 (-30.4%)  stop  1.2h
signals skipped by the sizer/risk rules: already_traded_token 128, max_open_positions 16

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $496.16 (-0.8%) | cash $391.19 | open 4 | max drawdown -3.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 2 | win 0/2 (0%) | avg net -21.9% | realized $-10.90 | expectancy $-5.45/trade
exits: stop 2
  (n=2 < 100: noise, not evidence)
open:
  AgenC        cost $24.50  now $21.67 (-11.6%)  held 8.6h
  PINO         cost $24.54  now $23.00 (-6.3%)  held 8.5h
  Max          cost $24.42  now $21.50 (-12.0%)  held 7.7h
  KINS         cost $24.45  now $38.80 (+58.7%)  held 4.5h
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
equity $508.72 (+1.7%) | cash $499.70 | open 10 | funding $+1.04 | max drawdown -1.9%
ledger reconciles: YES
open:
  LONG  MINA       $50.00  entry 0.041988 -> 0.040876 (-0.79, fnd +0.533)
  LONG  BANANA     $50.00  entry 4.2221 -> 4.9548 (+9.07, fnd +0.394)
  LONG  TAO        $50.00  entry 156.86 -> 154.9 (-0.62, fnd +0.002)
  LONG  CC         $50.00  entry 0.097939 -> 0.10429 (+3.26, fnd +0.019)
  LONG  WLD        $50.00  entry 0.22677 -> 0.23455 (+1.77, fnd +0.051)
  SHORT LTC        $50.00  entry 39.967 -> 39.695 (+0.35, fnd +0.009)
  SHORT MON        $50.00  entry 0.008422 -> 0.009093 (-3.98, fnd +0.002)
  SHORT NEAR       $50.00  entry 2.5275 -> 2.5927 (-1.28, fnd +0.009)
  SHORT VVV        $50.00  entry 34.51 -> 35.111 (-0.86, fnd +0.009)
  SHORT USELESS    $50.00  entry 0.10121 -> 0.096968 (+2.10, fnd +0.009)

================================================================
HYPERLIQUID PERPS BOOK N: Hyperliquid Regime Z-Score (short +2.5s; long -2.8s if BTC>EMA168)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $511.23 (+2.2%) | cash $499.76 | open 4 | funding $+0.03 | max drawdown -1.2%
ledger reconciles: YES
open:
  LONG  ONDO       $100.00  entry 0.1331 -> 0.13735 (+3.27, fnd +0.073)
  LONG  USELESS    $100.00  entry 0.10121 -> 0.096968 (-4.21, fnd -0.018)
  LONG  FARTCOIN   $100.00  entry 0.05999 -> 0.06267 (+4.45, fnd -0.017)
  LONG  MON        $100.00  entry 0.008422 -> 0.009093 (+7.96, fnd -0.004)

CORESIGHT ARCHIVE (492 calls archived, 492 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             492   492     1.45x    33%     9%
tier 1                   117   117     1.35x    32%     9%
tier 2                   281   281     1.47x    32%     8%
tier 3                    57    57     1.34x    32%    14%
tier 5                    37    37     1.68x    43%     8%
bundler 0%               121   121     1.38x    32%     9%
bundler >0-20%            90    90     1.38x    29%     3%
bundler >20%             281   281     1.47x    34%    11%
smart money 0            223   223     1.43x    30%     9%
smart money 1-4          173   173     1.43x    37%    10%
smart money 5+            96    96     1.58x    32%     8%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
