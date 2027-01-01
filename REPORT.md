# TrenchLab report

Updated: 2027-01-01 10:02 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           5326
passed SCOUT         7
  killed by SCORE    1
  killed by AUDIT    4
FINAL PASS           2

top kill reasons at first sighting (a pool can have several):
  too_young                     5124
  few_unique_buyers             5062
  liquidity_low                 4862
  volume_below_liquidity        3938
  wash_churn                    1865
  sells_dominate                1614
  overheated                     486
  missing                        175
  too_old                        142
  lp_not_locked                    1

OUTCOMES (median price change from first sighting / first pass; 249 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    2   +10.6%   -11.1%    -1.7%      -       0%
SCOUT PASS, killed later      5    +9.1%   +10.1%   -72.5%      -      40%
KILLED (tracked)            634    +0.0%    -0.3%    -3.4%      -      23%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                       7    -99.5%       -      29%
wash_churn                      4   +102.6%       -      25%
too_old                         4     -1.8%       -       0%
overheated                      4+19906207.0%       -      25%
volume_below_liquidity          2   -100.0%       -      50%
liquidity_low                   1       -         -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         3    -86.2%       -      67%
70-79       3     -1.7%       -       0%
<60         1    +37.0%       -       0%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none       64     +0.8%     +0.1%       -      14%
<15%       21     +2.0%     -1.4%       -      19%
30%+        1     +0.0%     +0.0%       -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none       57     +0.4%     +0.1%       -      14%
<20%       27     +2.3%    -57.0%       -      19%
20%+        2       -         -         -       0%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%       86     +1.1%     +0.0%       -      15%
tokens analysed: 62 | helius credits today: 2606/25000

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
equity                       $489.15       $489.13       $500.00       $479.78       $499.80       $491.35       $500.00       $509.98       $480.88       $481.69       $486.23       $495.97
return                         -2.2%         -2.2%         +0.0%         -4.0%         -0.0%         -1.7%         +0.0%         +2.0%         -3.8%         -3.7%         -2.8%         -0.8%
closed trades                      2             3             0             1             0             3             0             5             3             1             3             1
win rate                          0%            0%             -            0%             -            0%             -           40%            0%            0%           33%            0%
avg net / trade               -21.8%        -14.6%             -        -80.1%             -        -23.2%             -         +7.3%        -23.0%        -30.4%         -7.1%        -16.1%
expectancy $/trade            $-5.42        $-3.62             -       $-20.03             -        $-2.88             -        $+1.80        $-5.69        $-7.70        $-1.80        $-4.03
max drawdown                   -3.4%         -2.2%          0.0%         -4.7%         -0.7%         -1.8%          0.0%         -1.7%         -6.5%         -5.2%         -3.3%         -0.8%
open now                           0             0             0             1             1             1             0             4             3             5             3             1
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
signals skipped by the sizer/risk rules: setup_rejected:sellers_dominate_now 38, setup_rejected:b_received 9, setup_rejected:b_bundled 8, setup_rejected:rc_danger:Low Liquidity 1, setup_rejected:dumping_now 1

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
equity $479.78 (-4.0%) | cash $455.97 | open 1 | max drawdown -4.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 0/1 (0%) | avg net -80.1% | realized $-20.03 | expectancy $-20.03/trade
exits: stop 1
  (n=1 < 100: noise, not evidence)
open:
  STD          cost $24.00  now $23.81 (-0.8%)  held 0.7h
last trades:
  1st          $25.00 -> $4.97 (-80.1%)  stop  0.2h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 2

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $499.80 (-0.0%) | cash $475.00 | open 1 | max drawdown -0.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
open:
  STD          cost $25.00  now $24.80 (-0.8%)  held 0.7h
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 3

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $491.35 (-1.7%) | cash $479.07 | open 1 | max drawdown -1.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 3 | win 0/3 (0%) | avg net -23.2% | realized $-8.65 | expectancy $-2.88/trade
exits: stop 3
  (n=3 < 100: noise, not evidence)
open:
  SAM          cost $12.28  now $12.28 (+0.0%)  held 0.0h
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
signals skipped by the sizer/risk rules: cs_g:tier_2_excluded 3, cs_g:tier_3_excluded 1

================================================================
PAPER BOOK H: Mature survivor rotation (age >= 24h, liq >= $100k, fixed TP +35%)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $509.98 (+2.0%) | cash $408.85 | open 4 | max drawdown -1.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 5 | win 2/5 (40%) | avg net +7.3% | realized $+9.00 | expectancy $+1.80/trade
exits: stop 3, tp 2
  (n=5 < 100: noise, not evidence)
open:
  TROLL        cost $25.00  now $25.94 (+3.7%)  held 15.9h
  STONK        cost $24.88  now $25.46 (+2.3%)  held 15.2h
  CLAUDIA      cost $25.23  now $24.87 (-1.4%)  held 9.9h
  Punch        cost $25.04  now $24.87 (-0.7%)  held 8.2h
last trades:
  SOLC         $25.00 -> $36.24 (+45.0%)  tp  0.8h
  Max          $25.00 -> $21.16 (-15.4%)  stop  0.9h
  AINN         $25.25 -> $21.16 (-16.2%)  stop  0.8h
  three        $25.35 -> $21.35 (-15.8%)  stop  9.2h
  KINS         $24.95 -> $34.64 (+38.8%)  tp  1.8h
signals skipped by the sizer/risk rules: already_traded_token 141, max_open_positions 15

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $480.88 (-3.8%) | cash $407.89 | open 3 | max drawdown -6.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 3 | win 0/3 (0%) | avg net -23.0% | realized $-17.06 | expectancy $-5.69/trade
exits: stop 3
  (n=3 < 100: noise, not evidence)
open:
  SOLC         cost $25.00  now $23.30 (-6.8%)  held 15.5h
  STONK        cost $25.12  now $25.44 (+1.3%)  held 15.0h
  Max          cost $24.93  now $24.26 (-2.7%)  held 12.7h
last trades:
  AINN         $24.93 -> $19.18 (-23.0%)  stop  9.5h
  three        $24.99 -> $19.73 (-21.1%)  stop  9.0h
  KINS         $24.43 -> $18.38 (-24.8%)  stop  1.2h
signals skipped by the sizer/risk rules: already_traded_token 59, max_open_positions 22

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $481.69 (-3.7%) | cash $367.08 | open 5 | max drawdown -5.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 0/1 (0%) | avg net -30.4% | realized $-7.70 | expectancy $-7.70/trade
exits: stop 1
  (n=1 < 100: noise, not evidence)
open:
  SOLC         cost $25.00  now $24.67 (-1.3%)  held 15.9h
  Max          cost $25.00  now $21.87 (-12.5%)  held 15.9h
  three        cost $25.15  now $22.48 (-10.6%)  held 13.4h
  CLAUDIA      cost $25.29  now $24.93 (-1.4%)  held 9.9h
  PINO         cost $24.78  now $20.66 (-16.6%)  held 7.9h
last trades:
  AINN         $25.33 -> $17.63 (-30.4%)  stop  1.2h
signals skipped by the sizer/risk rules: already_traded_token 132, max_open_positions 20

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $486.23 (-2.8%) | cash $421.13 | open 3 | max drawdown -3.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 3 | win 1/3 (33%) | avg net -7.1% | realized $-5.41 | expectancy $-1.80/trade
exits: stop 2, trail 1
  (n=3 < 100: noise, not evidence)
open:
  AgenC        cost $24.50  now $22.24 (-9.2%)  held 9.7h
  PINO         cost $24.54  now $23.15 (-5.7%)  held 9.7h
  Max          cost $24.42  now $19.71 (-19.3%)  held 8.9h
last trades:
  AINN         $25.00 -> $19.08 (-23.7%)  stop  0.8h
  Snape        $24.70 -> $19.73 (-20.1%)  stop  1.3h
  KINS         $24.45 -> $29.94 (+22.5%)  trail  5.7h

================================================================
PAPER BOOK L: EU/US velocity breakout (08-22 UTC, BE+trail)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $495.97 (-0.8%) | cash $471.17 | open 1 | max drawdown -0.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 0/1 (0%) | avg net -16.1% | realized $-4.03 | expectancy $-4.03/trade
exits: stop 1
  (n=1 < 100: noise, not evidence)
open:
  SAM          cost $24.80  now $24.80 (+0.0%)  held 0.0h
last trades:
  SOLC         $25.00 -> $20.97 (-16.1%)  stop  0.5h
signals skipped by the sizer/risk rules: already_traded_token 4

================================================================
HYPERLIQUID PERPS BOOK M: Hyperliquid Funding Carry (5L/5S dollar-neutral, 48h rebal)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $506.88 (+1.4%) | cash $499.70 | open 10 | funding $+1.09 | max drawdown -1.9%
ledger reconciles: YES
open:
  LONG  MINA       $50.00  entry 0.041988 -> 0.039975 (-1.84, fnd +0.556)
  LONG  BANANA     $50.00  entry 4.2221 -> 5.0133 (+9.79, fnd +0.421)
  LONG  TAO        $50.00  entry 156.86 -> 155.99 (-0.28, fnd +0.002)
  LONG  CC         $50.00  entry 0.097939 -> 0.10308 (+2.65, fnd +0.021)
  LONG  WLD        $50.00  entry 0.22677 -> 0.23657 (+2.21, fnd +0.050)
  SHORT LTC        $50.00  entry 39.967 -> 39.941 (+0.04, fnd +0.010)
  SHORT MON        $50.00  entry 0.008422 -> 0.009086 (-3.94, fnd +0.003)
  SHORT NEAR       $50.00  entry 2.5275 -> 2.6319 (-2.06, fnd +0.010)
  SHORT VVV        $50.00  entry 34.51 -> 35.544 (-1.49, fnd +0.010)
  SHORT USELESS    $50.00  entry 0.10121 -> 0.097002 (+2.09, fnd +0.010)

================================================================
HYPERLIQUID PERPS BOOK N: Hyperliquid Regime Z-Score (short +2.5s; long -2.8s if BTC>EMA168)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $513.65 (+2.7%) | cash $499.76 | open 4 | funding $+0.03 | max drawdown -1.3%
ledger reconciles: YES
open:
  LONG  ONDO       $100.00  entry 0.1331 -> 0.13883 (+4.38, fnd +0.071)
  LONG  USELESS    $100.00  entry 0.10121 -> 0.097002 (-4.18, fnd -0.020)
  LONG  FARTCOIN   $100.00  entry 0.05999 -> 0.06349 (+5.82, fnd -0.018)
  LONG  MON        $100.00  entry 0.008422 -> 0.009086 (+7.88, fnd -0.006)

CORESIGHT ARCHIVE (493 calls archived, 493 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             493   493     1.45x    33%     9%
tier 1                   117   117     1.35x    32%     9%
tier 2                   282   282     1.47x    32%     8%
tier 3                    57    57     1.34x    32%    14%
tier 5                    37    37     1.68x    43%     8%
bundler 0%               121   121     1.38x    32%     9%
bundler >0-20%            91    91     1.36x    29%     3%
bundler >20%             281   281     1.47x    34%    11%
smart money 0            223   223     1.43x    30%     9%
smart money 1-4          173   173     1.43x    37%    10%
smart money 5+            97    97     1.56x    32%     8%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
