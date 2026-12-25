# TrenchLab report

Updated: 2026-12-25 14:52 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           71012
passed SCOUT         152
  killed by SCORE    18
  killed by AUDIT    67
FINAL PASS           67

top kill reasons at first sighting (a pool can have several):
  too_young                    69838
  few_unique_buyers            67581
  liquidity_low                65844
  volume_below_liquidity       52895
  sells_dominate               21217
  wash_churn                   19754
  overheated                    7587
  missing                       2537
  too_old                        728
  coresight_call                  74

OUTCOMES (median price change from first sighting / first pass; 4573 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   67    -3.3%    -9.5%   -44.0%   -83.7%    58%
SCOUT PASS, killed later     85   +10.5%   +23.1%    +0.0%   -53.6%    55%
KILLED (tracked)           7809    +1.7%    -1.0%   -67.4%    -0.8%    26%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     218    -18.8%       -      13%
coresight_call                 73    -14.3%   +478.4%     5%
wash_churn                     49    -25.5%       -      18%
overheated                     22    -72.4%       -      27%
too_old                        19     -3.4%     +2.8%     5%
liquidity_low                  17     +0.0%    -84.5%    29%
volume_below_liquidity          7     +7.6%    -99.8%    57%
sells_dominate                  2    -48.6%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        74    -43.7%    -99.5%    61%
70-79      58    -20.5%    -77.2%    57%
60-69      13    -22.1%    -55.8%    31%
<60         7    -18.8%    -53.6%    57%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      638     +4.2%    -19.0%    -74.8%    34%
<15%      397     +4.2%     +0.2%     -0.1%    15%
15-30%      4    +13.5%     -9.7%     -3.5%    50%
30%+       14     +0.5%     -0.4%     -0.2%     0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      623     +1.1%     -3.9%    -34.4%    32%
<20%      388    +15.7%     -4.2%    -84.2%    20%
20%+       42    +20.2%     +1.1%       -       2%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%     1046     +3.7%     -4.0%    -43.1%    27%
20-40%      3   +149.9%   +201.9%       -      33%
40%+        4   +117.4%   +124.4%       -       0%
tokens analysed: 855 | helius credits today: 6127/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   67    22%     -8.4%   -14.4%   -99.4%
   -6%     20%   67    22%     -8.6%   -14.5%   -99.4%
   -6%     30%   67    19%     -9.6%   -14.8%   -99.4%
  -10%     12%   67    25%     -6.7%   -15.8%   -99.4%
  -10%     20%   67    27%     -7.3%   -17.7%   -99.4%
  -10%     30%   67    22%     -8.9%   -18.0%   -99.4%
  -15%     12%   67    28%     -7.4%   -19.0%   -99.4%
  -15%     20%   67    30%     -8.2%   -20.0%   -99.4%
  -15%     30%   67    24%    -12.1%   -21.3%   -99.8%
  -25%     12%   67    30%    -10.2%   -14.3%   -99.4%
  -25%     20%   67    33%    -14.0%   -28.4%   -99.8%
  -25%     30%   67    27%    -20.3%   -30.0%   -99.8%
  best so far: stop -10%, trail from +12% -> avg -6.7% per trade over n=67
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J             K             L
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-18 14:50   12-18 14:50   12-20 09:30   12-20 09:30   12-20 09:40   12-22 13:00   12-22 13:00
equity                       $445.40       $392.79       $500.00       $326.97       $418.85       $418.49       $484.66       $474.16       $426.39       $497.67       $474.84       $402.76
return                        -10.9%        -21.4%         +0.0%        -34.6%        -16.2%        -16.3%         -3.1%         -5.2%        -14.7%         -0.5%         -5.0%        -19.4%
closed trades                     43            34             0            53            11            80             4            23            26            18            12            27
win rate                         23%           24%             -           21%            0%           26%            0%           22%           27%           28%           33%           22%
avg net / trade                -4.6%        -14.0%             -        -15.6%        -31.8%         -8.2%        -38.8%         -3.9%        -11.8%         +0.3%         -5.7%        -15.4%
expectancy $/trade            $-1.27        $-3.15             -        $-3.26        $-7.38        $-1.02        $-3.83        $-0.98        $-2.79        $+0.00        $-1.40        $-3.60
max drawdown                  -24.1%        -25.6%          0.0%        -36.9%        -17.3%        -19.6%         -3.8%         -5.6%        -16.4%         -7.9%         -5.3%        -23.4%
open now                           0             0             0             0             0             0             0             3             2             3             3             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $445.40 (-10.9%) | cash $445.40 | open 0 | max drawdown -24.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 43 | win 10/43 (23%) | avg net -4.6% | realized $-54.60 | expectancy $-1.27/trade
exits: stop 31, trail 12
  (n=43 < 100: noise, not evidence)
last trades:
  SOLG         $25.05 -> $22.47 (-10.3%)  stop  0.2h
  GPRO         $24.01 -> $31.41 (+30.8%)  trail  1.0h
  ZOLC         $24.38 -> $0.09 (-99.6%)  stop  0.2h
  JESUS        $23.17 -> $20.08 (-13.3%)  stop  0.5h
  JELLYT       $23.02 -> $18.82 (-18.2%)  stop  0.2h
  2099         $23.02 -> $20.28 (-11.9%)  stop  0.8h
  SANT         $22.67 -> $17.87 (-21.2%)  stop  0.3h
  JESUS        $22.43 -> $19.28 (-14.1%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 273, daily_loss_limit 121, cooldown_after_loss 9, max_open_positions 2

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $392.79 (-21.4%) | cash $392.79 | open 0 | max drawdown -25.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 34 | win 8/34 (24%) | avg net -14.0% | realized $-107.21 | expectancy $-3.15/trade
exits: stop 25, trail 9
  (n=34 < 100: noise, not evidence)
last trades:
  NOCLAUDE     $20.66 -> $18.37 (-11.1%)  stop  1.7h
  GPRO         $20.55 -> $16.78 (-18.4%)  stop  1.0h
  XMAS         $20.36 -> $7.89 (-61.2%)  stop  0.2h
  ZECT         $19.74 -> $17.75 (-10.1%)  stop  2.2h
  SI           $19.78 -> $24.63 (+24.5%)  trail  1.7h
  JELLYT       $19.88 -> $22.09 (+11.1%)  trail  0.5h
  JESUS        $19.99 -> $16.48 (-17.6%)  stop  0.2h
  SANT         $19.82 -> $16.29 (-17.8%)  stop  0.2h
signals skipped by the sizer/risk rules: setup_rejected:lp_not_locked 118, setup_rejected:few_buyers_now 67, setup_rejected:dumping_now 49, daily_loss_limit 43, setup_rejected:sellers_dominate_now 42, setup_rejected:b_fresh 10, setup_rejected:volume_dried_up 9, setup_rejected:top10_concentrated 9, setup_rejected:rc_danger:Symbol Mismatch 5, setup_rejected:b_bundled 4, cooldown_after_loss 3, setup_rejected:unknown:lp_lock 1, already_traded_token 1

================================================================
PAPER BOOK C: copy-trading watched wallets (30s delay, mirror exits)
  pricing: - | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)

BOOK C per wallet  (watching 3 wallets, 0 wallet trades seen)
  no copied trades yet

================================================================
PAPER BOOK D: CoreSight alerts (raw, 15m Starter delay)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $326.97 (-34.6%) | cash $326.97 | open 0 | max drawdown -36.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 53 | win 11/53 (21%) | avg net -15.6% | realized $-173.03 | expectancy $-3.26/trade
exits: stop 39, trail 13, time 1
  (n=53 < 100: noise, not evidence)
last trades:
  MUNARA       $17.04 -> $20.33 (+19.3%)  trail  0.7h
  MERS         $17.20 -> $21.34 (+24.1%)  trail  1.8h
  Qora         $17.41 -> $14.21 (-18.4%)  stop  0.3h
  RUDOLPH      $17.25 -> $23.84 (+38.2%)  trail  0.7h
  S0NDER       $17.58 -> $20.91 (+19.0%)  trail  0.5h
  call         $17.74 -> $11.67 (-34.2%)  stop  0.3h
  JELLYT       $17.44 -> $12.56 (-28.0%)  stop  0.2h
  MrBeast      $17.20 -> $0.22 (-98.7%)  stop  0.3h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 65

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $418.85 (-16.2%) | cash $418.85 | open 0 | max drawdown -17.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 11 | win 0/11 (0%) | avg net -31.8% | realized $-81.15 | expectancy $-7.38/trade
exits: stop 10, trail 1
  (n=11 < 100: noise, not evidence)
last trades:
  KING         $24.53 -> $14.25 (-41.9%)  stop  0.8h
  REINAI       $24.01 -> $0.90 (-96.3%)  stop  0.2h
  Pablito      $22.86 -> $15.85 (-30.7%)  stop  0.8h
  MIRIN        $22.51 -> $18.55 (-17.6%)  stop  0.3h
  MIMIC        $22.31 -> $15.82 (-29.1%)  stop  0.2h
  FIESTA       $21.98 -> $14.45 (-34.3%)  stop  0.2h
  call         $21.61 -> $14.23 (-34.2%)  stop  0.3h
  JELLYT       $21.24 -> $15.31 (-27.9%)  stop  0.2h
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 93, cs_e:bundler_high 9, cs_e:top10_high 2, cs_e:unknown:lp_lock 1, cs_e:top10_concentrated 1, cs_e:lp_not_locked 1

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $418.49 (-16.3%) | cash $418.49 | open 0 | max drawdown -19.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 80 | win 21/80 (26%) | avg net -8.2% | realized $-81.51 | expectancy $-1.02/trade
exits: stop 57, trail 22, time 1
  (n=80 < 100: noise, not evidence)
last trades:
  ONLYPUMP     $10.65 -> $8.31 (-22.0%)  stop  0.8h
  SI           $10.65 -> $22.56 (+111.8%)  trail  1.2h
  SANTAPEPE    $10.89 -> $3.91 (-64.1%)  stop  0.5h
  COOLMOON     $10.71 -> $6.38 (-40.4%)  stop  0.2h
  JESUS        $10.71 -> $8.26 (-22.9%)  stop  0.5h
  2099         $10.54 -> $5.99 (-43.2%)  stop  0.8h
  JESUS        $10.45 -> $8.28 (-20.7%)  stop  0.2h
  SANT         $10.43 -> $13.85 (+32.8%)  trail  4.7h
signals skipped by the sizer/risk rules: already_traded_token 784, cooldown_after_loss 23

================================================================
PAPER BOOK G: CoreSight Tier 1/5 clean (wide -25% stop, +50% trail)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $484.66 (-3.1%) | cash $484.66 | open 0 | max drawdown -3.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 4 | win 0/4 (0%) | avg net -38.8% | realized $-15.34 | expectancy $-3.83/trade
exits: stop 4
  (n=4 < 100: noise, not evidence)
last trades:
  MIRIN        $10.00 -> $4.22 (-57.8%)  stop  2.3h
  FIESTA       $9.88 -> $6.47 (-34.6%)  stop  0.2h
  call         $9.82 -> $6.43 (-34.5%)  stop  0.3h
  JELLYT       $9.75 -> $6.99 (-28.3%)  stop  0.2h
signals skipped by the sizer/risk rules: cs_g:tier_2_excluded 43, cs_g:liquidity_too_low 25, cs_g:tier_3_excluded 6

================================================================
PAPER BOOK H: Mature survivor rotation (age >= 24h, liq >= $100k, fixed TP +35%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $474.16 (-5.2%) | cash $404.77 | open 3 | max drawdown -5.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 23 | win 5/23 (22%) | avg net -3.9% | realized $-22.65 | expectancy $-0.98/trade
exits: stop 11, time 9, tp 3
  (n=23 < 100: noise, not evidence)
open:
  baton        cost $24.39  now $23.34 (-4.3%)  held 27.5h
  three        cost $24.49  now $22.34 (-8.8%)  held 23.4h
  MEOWCIA      cost $23.70  now $23.70 (+0.0%)  held 0.0h
last trades:
  WhiteWhale   $24.57 -> $24.71 (+0.6%)  time  36.0h
  PsyopAnime   $24.35 -> $23.43 (-3.8%)  time  36.2h
  TROLL        $24.11 -> $23.81 (-1.2%)  time  36.2h
  crypto       $23.90 -> $23.78 (-0.5%)  time  36.0h
  CATE         $24.32 -> $23.73 (-2.4%)  time  36.0h
  KM           $24.74 -> $19.92 (-19.5%)  stop  1.7h
  Imagine      $24.30 -> $20.31 (-16.4%)  stop  11.5h
  PINO         $24.24 -> $21.51 (-11.3%)  time  36.2h
signals skipped by the sizer/risk rules: already_traded_token 1392, max_open_positions 20

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $426.39 (-14.7%) | cash $384.68 | open 2 | max drawdown -16.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 26 | win 7/26 (27%) | avg net -11.8% | realized $-72.50 | expectancy $-2.79/trade
exits: time 12, stop 11, tp 3
  (n=26 < 100: noise, not evidence)
open:
  three        cost $21.40  now $17.70 (-17.3%)  held 15.1h
  USFF         cost $21.42  now $24.01 (+12.1%)  held 8.2h
last trades:
  PINO         $23.21 -> $19.37 (-16.5%)  time  24.0h
  JOB          $23.77 -> $18.98 (-20.2%)  stop  8.7h
  GTFS         $22.76 -> $0.00 (-100.0%)  stop  1.8h
  JUNE         $21.76 -> $12.71 (-41.6%)  stop  0.3h
  Imagine      $22.85 -> $32.68 (+43.0%)  tp  5.8h
  Pilly        $21.67 -> $16.43 (-24.2%)  stop  3.2h
  CATE         $22.92 -> $22.47 (-2.0%)  time  24.2h
  DREGG        $22.89 -> $19.61 (-14.3%)  time  24.0h
signals skipped by the sizer/risk rules: already_traded_token 895, max_open_positions 48

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-20 09:40 UTC
================================================================
equity $497.67 (-0.5%) | cash $426.66 | open 3 | max drawdown -7.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 18 | win 5/18 (28%) | avg net +0.3% | realized $+0.07 | expectancy $+0.00/trade
exits: stop 10, time 4, tp 4
  (n=18 < 100: noise, not evidence)
open:
  baton        cost $24.27  now $23.23 (-4.3%)  held 27.5h
  Buttcoin     cost $24.25  now $22.89 (-5.6%)  held 20.0h
  MEOWCIA      cost $24.89  now $24.89 (+0.0%)  held 0.0h
last trades:
  SAPLING      $23.32 -> $18.32 (-21.5%)  stop  1.0h
  67           $23.29 -> $36.13 (+55.1%)  tp  1.5h
  mihao        $23.40 -> $18.64 (-20.3%)  stop  30.3h
  PINO         $23.17 -> $18.46 (-20.3%)  stop  22.0h
  SI           $23.45 -> $18.73 (-20.1%)  stop  15.3h
  popferret    $23.36 -> $41.41 (+77.3%)  tp  4.3h
  crypto       $23.29 -> $23.17 (-0.5%)  time  36.0h
  Imagine      $24.34 -> $37.77 (+55.2%)  tp  5.2h
signals skipped by the sizer/risk rules: already_traded_token 1201, max_open_positions 9

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $474.84 (-5.0%) | cash $409.61 | open 3 | max drawdown -5.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 12 | win 4/12 (33%) | avg net -5.7% | realized $-16.85 | expectancy $-1.40/trade
exits: stop 7, time 3, breakeven 1, trail 1
  (n=12 < 100: noise, not evidence)
open:
  three        cost $24.59  now $20.35 (-17.3%)  held 15.1h
  baton        cost $24.57  now $21.33 (-13.2%)  held 14.4h
  fone         cost $24.38  now $23.54 (-3.4%)  held 13.2h
last trades:
  CLAUDIA      $24.94 -> $19.86 (-20.4%)  stop  28.7h
  STONK        $24.94 -> $27.22 (+9.1%)  time  36.2h
  DOF          $24.94 -> $36.66 (+47.0%)  time  36.0h
  SLUSH        $24.33 -> $15.67 (-35.6%)  stop  13.5h
  JOB          $24.23 -> $19.17 (-20.9%)  stop  16.5h
  Imagine      $24.03 -> $33.31 (+38.6%)  trail  7.8h
  Pilly        $24.33 -> $19.20 (-21.1%)  stop  4.3h
  PsyopAnime   $24.48 -> $24.23 (-1.0%)  time  36.2h
signals skipped by the sizer/risk rules: max_open_positions 5

================================================================
PAPER BOOK L: EU/US velocity breakout (08-22 UTC, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $402.76 (-19.4%) | cash $402.76 | open 0 | max drawdown -23.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 27 | win 6/27 (22%) | avg net -15.4% | realized $-97.24 | expectancy $-3.60/trade
exits: stop 20, trail 7
  (n=27 < 100: noise, not evidence)
last trades:
  JUNE         $20.46 -> $17.31 (-15.4%)  stop  0.8h
  SantaHat     $20.07 -> $12.02 (-40.1%)  stop  0.2h
  ANTC         $19.67 -> $16.42 (-16.5%)  stop  0.7h
  ONLYPUMP     $19.51 -> $17.65 (-9.5%)  trail  0.7h
  SI           $19.51 -> $41.41 (+112.3%)  trail  1.2h
  SANT         $20.51 -> $16.61 (-19.0%)  stop  0.2h
  2099         $20.51 -> $21.09 (+2.8%)  trail  0.7h
  JESUS        $20.35 -> $16.21 (-20.4%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 157

CORESIGHT ARCHIVE (879 calls archived, 878 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             879   878     1.48x    33%     7%
tier 1                   179   179     1.50x    37%     8%
tier 2                   480   479     1.47x    30%     6%
tier 3                   163   163     1.34x    34%     9%
tier 5                    57    57     1.68x    40%     9%
bundler 0%               186   186     1.49x    36%     8%
bundler >0-20%           169   168     1.47x    32%     4%
bundler >20%             524   524     1.47x    32%     8%
smart money 0            282   281     1.50x    34%     9%
smart money 1-4          290   290     1.42x    31%     6%
smart money 5+           307   307     1.52x    34%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
