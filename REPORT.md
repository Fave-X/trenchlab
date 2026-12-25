# TrenchLab report

Updated: 2026-12-25 06:42 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           68475
passed SCOUT         142
  killed by SCORE    18
  killed by AUDIT    61
FINAL PASS           63

top kill reasons at first sighting (a pool can have several):
  too_young                    67327
  few_unique_buyers            65165
  liquidity_low                63458
  volume_below_liquidity       50975
  sells_dominate               20527
  wash_churn                   18910
  overheated                    7308
  missing                       2487
  too_old                        717
  coresight_call                  74

OUTCOMES (median price change from first sighting / first pass; 4394 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   63    -3.2%   -10.8%   -40.8%   -81.2%    62%
SCOUT PASS, killed later     79   +11.3%   +24.1%    -4.1%   -53.6%    58%
KILLED (tracked)           7533    +1.7%    -1.1%   -65.5%    -0.8%    26%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     206     -6.5%       -      13%
coresight_call                 73    -14.3%   +478.4%     5%
wash_churn                     40    -25.5%       -      22%
overheated                     21    -72.4%       -      29%
too_old                        19     -2.6%     +2.8%     5%
liquidity_low                  17     +0.0%    -84.5%    29%
volume_below_liquidity          7     +7.6%    -99.8%    57%
sells_dominate                  2    -48.6%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        67    -53.5%    -99.5%    66%
70-79      53    -28.8%    -75.9%    62%
60-69      14    -22.1%    -55.6%    29%
<60         8    -18.8%    -53.6%    50%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      611     +4.2%    -20.5%    -74.8%    35%
<15%      365     +4.4%     +0.3%     +3.4%    16%
15-30%      4    +13.5%     -9.7%     -3.5%    50%
30%+       13     +0.5%     -0.4%     -0.2%     0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      607     +1.0%     -3.9%    -34.4%    33%
<20%      346    +19.1%     -6.5%    -50.2%    22%
20%+       40    +19.4%     +1.1%       -       2%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      987     +3.9%     -4.0%    -34.4%    28%
20-40%      3   +149.9%   +201.9%       -      33%
40%+        3     +0.0%     +0.0%       -       0%
tokens analysed: 815 | helius credits today: 2567/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   62    23%     -8.3%   -14.3%   -99.4%
   -6%     20%   62    23%     -8.6%   -14.4%   -99.4%
   -6%     30%   62    19%     -9.7%   -14.6%   -99.4%
  -10%     12%   62    26%     -6.7%   -16.1%   -99.4%
  -10%     20%   62    26%     -7.4%   -17.7%   -99.4%
  -10%     30%   62    21%     -9.1%   -18.2%   -99.4%
  -15%     12%   62    29%     -7.3%   -19.3%   -99.4%
  -15%     20%   62    29%     -8.3%   -20.3%   -99.4%
  -15%     30%   62    23%    -12.5%   -21.7%   -99.8%
  -25%     12%   62    31%    -10.7%   -21.8%   -99.4%
  -25%     20%   62    32%    -13.6%   -28.4%   -99.8%
  -25%     30%   62    26%    -20.5%   -30.2%   -99.8%
  best so far: stop -10%, trail from +12% -> avg -6.7% per trade over n=62
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J             K             L
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-18 14:50   12-18 14:50   12-20 09:30   12-20 09:30   12-20 09:40   12-22 13:00   12-22 13:00
equity                       $460.31       $404.04       $500.00       $326.97       $418.85       $417.24       $484.66       $488.24       $429.32       $500.16       $482.98       $410.22
return                         -7.9%        -19.2%         +0.0%        -34.6%        -16.2%        -16.6%         -3.1%         -2.4%        -14.1%         +0.0%         -3.4%        -18.0%
closed trades                     39            31             0            53            11            78             4            21            25            18            11            24
win rate                         26%           23%             -           21%            0%           26%            0%           24%           28%           28%           36%           21%
avg net / trade                -3.4%        -14.6%             -        -15.6%        -31.8%         -8.5%        -38.8%         -3.0%        -11.7%         +0.3%         -6.1%        -15.9%
expectancy $/trade            $-1.02        $-3.30             -        $-3.26        $-7.38        $-1.06        $-3.83        $-0.76        $-2.77        $+0.00        $-1.51        $-3.74
max drawdown                  -24.1%        -25.5%          0.0%        -36.9%        -17.3%        -19.1%         -3.8%         -5.1%        -16.2%         -7.9%         -4.6%        -23.4%
open now                           1             1             0             0             0             0             0             4             3             2             4             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $460.31 (-7.9%) | cash $437.29 | open 1 | max drawdown -24.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 39 | win 10/39 (26%) | avg net -3.4% | realized $-39.69 | expectancy $-1.02/trade
exits: stop 27, trail 12
  (n=39 < 100: noise, not evidence)
open:
  JELLYT       cost $23.02  now $23.02 (+0.0%)  held 0.0h
last trades:
  Grinch       $25.22 -> $21.55 (-14.6%)  stop  0.2h
  GRINCH       $25.04 -> $29.38 (+17.3%)  trail  0.5h
  ZSHIB        $25.26 -> $21.05 (-16.6%)  stop  0.2h
  ZEPE         $25.05 -> $7.01 (-72.0%)  stop  0.2h
  SOLG         $25.05 -> $22.47 (-10.3%)  stop  0.2h
  GPRO         $24.01 -> $31.41 (+30.8%)  trail  1.0h
  ZOLC         $24.38 -> $0.09 (-99.6%)  stop  0.2h
  JESUS        $23.17 -> $20.08 (-13.3%)  stop  0.5h
signals skipped by the sizer/risk rules: already_traded_token 231, daily_loss_limit 119, cooldown_after_loss 6, max_open_positions 2

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $404.04 (-19.2%) | cash $377.74 | open 1 | max drawdown -25.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 31 | win 7/31 (23%) | avg net -14.6% | realized $-102.38 | expectancy $-3.30/trade
exits: stop 23, trail 8
  (n=31 < 100: noise, not evidence)
open:
  JELLYT       cost $19.88  now $26.30 (+32.3%)  held 0.4h
last trades:
  Grinch       $20.89 -> $17.77 (-14.9%)  stop  0.7h
  SWEENY       $20.74 -> $21.20 (+2.2%)  trail  0.8h
  zSDOGE       $20.76 -> $18.81 (-9.4%)  trail  0.3h
  NOCLAUDE     $20.66 -> $18.37 (-11.1%)  stop  1.7h
  GPRO         $20.55 -> $16.78 (-18.4%)  stop  1.0h
  XMAS         $20.36 -> $7.89 (-61.2%)  stop  0.2h
  ZECT         $19.74 -> $17.75 (-10.1%)  stop  2.2h
  SI           $19.78 -> $24.63 (+24.5%)  trail  1.7h
signals skipped by the sizer/risk rules: setup_rejected:lp_not_locked 112, setup_rejected:few_buyers_now 67, setup_rejected:dumping_now 45, daily_loss_limit 43, setup_rejected:sellers_dominate_now 42, setup_rejected:b_fresh 10, setup_rejected:volume_dried_up 9, setup_rejected:top10_concentrated 9, setup_rejected:rc_danger:Symbol Mismatch 5, setup_rejected:b_bundled 4, cooldown_after_loss 3, setup_rejected:unknown:lp_lock 1, already_traded_token 1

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
equity $417.24 (-16.6%) | cash $417.24 | open 0 | max drawdown -19.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 78 | win 20/78 (26%) | avg net -8.5% | realized $-82.76 | expectancy $-1.06/trade
exits: stop 56, trail 21, time 1
  (n=78 < 100: noise, not evidence)
last trades:
  SantaHat     $10.82 -> $6.45 (-40.4%)  stop  0.2h
  ANTC         $10.72 -> $8.07 (-24.7%)  stop  1.0h
  ONLYPUMP     $10.65 -> $8.31 (-22.0%)  stop  0.8h
  SI           $10.65 -> $22.56 (+111.8%)  trail  1.2h
  SANTAPEPE    $10.89 -> $3.91 (-64.1%)  stop  0.5h
  COOLMOON     $10.71 -> $6.38 (-40.4%)  stop  0.2h
  JESUS        $10.71 -> $8.26 (-22.9%)  stop  0.5h
  2099         $10.54 -> $5.99 (-43.2%)  stop  0.8h
signals skipped by the sizer/risk rules: already_traded_token 741, cooldown_after_loss 22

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
equity $488.24 (-2.4%) | cash $386.65 | open 4 | max drawdown -5.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 21 | win 5/21 (24%) | avg net -3.0% | realized $-15.93 | expectancy $-0.76/trade
exits: stop 10, time 8, tp 3
  (n=21 < 100: noise, not evidence)
open:
  PINO         cost $24.24  now $24.26 (+0.1%)  held 32.7h
  baton        cost $24.39  now $25.48 (+4.5%)  held 19.4h
  three        cost $24.49  now $29.09 (+18.8%)  held 15.2h
  Imagine      cost $24.30  now $22.76 (-6.4%)  held 9.0h
last trades:
  mihao        $24.50 -> $29.04 (+18.5%)  time  36.2h
  67           $23.82 -> $33.78 (+41.8%)  tp  0.8h
  WhiteWhale   $24.57 -> $24.71 (+0.6%)  time  36.0h
  PsyopAnime   $24.35 -> $23.43 (-3.8%)  time  36.2h
  TROLL        $24.11 -> $23.81 (-1.2%)  time  36.2h
  crypto       $23.90 -> $23.78 (-0.5%)  time  36.0h
  CATE         $24.32 -> $23.73 (-2.4%)  time  36.0h
  KM           $24.74 -> $19.92 (-19.5%)  stop  1.7h
signals skipped by the sizer/risk rules: already_traded_token 1320, max_open_positions 20

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $429.32 (-14.1%) | cash $365.07 | open 3 | max drawdown -16.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 25 | win 7/25 (28%) | avg net -11.7% | realized $-69.22 | expectancy $-2.77/trade
exits: stop 11, time 11, tp 3
  (n=25 < 100: noise, not evidence)
open:
  DREGG        cost $22.89  now $19.78 (-13.6%)  held 22.7h
  three        cost $21.40  now $23.05 (+7.7%)  held 6.9h
  USFF         cost $21.42  now $21.42 (+0.0%)  held 0.0h
last trades:
  PRECIOUS     $23.24 -> $14.06 (-39.5%)  stop  5.7h
  PINO         $23.21 -> $19.37 (-16.5%)  time  24.0h
  JOB          $23.77 -> $18.98 (-20.2%)  stop  8.7h
  GTFS         $22.76 -> $0.00 (-100.0%)  stop  1.8h
  JUNE         $21.76 -> $12.71 (-41.6%)  stop  0.3h
  Imagine      $22.85 -> $32.68 (+43.0%)  tp  5.8h
  Pilly        $21.67 -> $16.43 (-24.2%)  stop  3.2h
  CATE         $22.92 -> $22.47 (-2.0%)  time  24.2h
signals skipped by the sizer/risk rules: already_traded_token 846, max_open_positions 48

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-20 09:40 UTC
================================================================
equity $500.16 (+0.0%) | cash $451.55 | open 2 | max drawdown -7.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 18 | win 5/18 (28%) | avg net +0.3% | realized $+0.07 | expectancy $+0.00/trade
exits: stop 10, time 4, tp 4
  (n=18 < 100: noise, not evidence)
open:
  baton        cost $24.27  now $25.36 (+4.5%)  held 19.4h
  Buttcoin     cost $24.25  now $23.26 (-4.1%)  held 11.9h
last trades:
  SAPLING      $23.32 -> $18.32 (-21.5%)  stop  1.0h
  67           $23.29 -> $36.13 (+55.1%)  tp  1.5h
  mihao        $23.40 -> $18.64 (-20.3%)  stop  30.3h
  PINO         $23.17 -> $18.46 (-20.3%)  stop  22.0h
  SI           $23.45 -> $18.73 (-20.1%)  stop  15.3h
  popferret    $23.36 -> $41.41 (+77.3%)  tp  4.3h
  crypto       $23.29 -> $23.17 (-0.5%)  time  36.0h
  Imagine      $24.34 -> $37.77 (+55.2%)  tp  5.2h
signals skipped by the sizer/risk rules: already_traded_token 1159, max_open_positions 9

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $482.98 (-3.4%) | cash $385.38 | open 4 | max drawdown -4.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 11 | win 4/11 (36%) | avg net -6.1% | realized $-16.60 | expectancy $-1.51/trade
exits: stop 7, time 2, breakeven 1, trail 1
  (n=11 < 100: noise, not evidence)
open:
  PsyopAnime   cost $24.48  now $24.33 (-0.6%)  held 35.2h
  three        cost $24.59  now $26.50 (+7.8%)  held 6.9h
  baton        cost $24.57  now $23.25 (-5.4%)  held 6.2h
  fone         cost $24.38  now $23.52 (-3.5%)  held 5.0h
last trades:
  SOLC         $24.82 -> $19.72 (-20.5%)  stop  4.5h
  CLAUDIA      $24.94 -> $19.86 (-20.4%)  stop  28.7h
  STONK        $24.94 -> $27.22 (+9.1%)  time  36.2h
  DOF          $24.94 -> $36.66 (+47.0%)  time  36.0h
  SLUSH        $24.33 -> $15.67 (-35.6%)  stop  13.5h
  JOB          $24.23 -> $19.17 (-20.9%)  stop  16.5h
  Imagine      $24.03 -> $33.31 (+38.6%)  trail  7.8h
  Pilly        $24.33 -> $19.20 (-21.1%)  stop  4.3h
signals skipped by the sizer/risk rules: max_open_positions 5

================================================================
PAPER BOOK L: EU/US velocity breakout (08-22 UTC, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $410.22 (-18.0%) | cash $410.22 | open 0 | max drawdown -23.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 24 | win 5/24 (21%) | avg net -15.9% | realized $-89.78 | expectancy $-3.74/trade
exits: stop 18, trail 6
  (n=24 < 100: noise, not evidence)
last trades:
  humanso      $21.76 -> $17.21 (-20.9%)  stop  0.2h
  7            $21.53 -> $0.05 (-99.7%)  stop  0.2h
  KolMas       $20.46 -> $15.91 (-22.2%)  stop  0.3h
  JUNE         $20.46 -> $17.31 (-15.4%)  stop  0.8h
  SantaHat     $20.07 -> $12.02 (-40.1%)  stop  0.2h
  ANTC         $19.67 -> $16.42 (-16.5%)  stop  0.7h
  ONLYPUMP     $19.51 -> $17.65 (-9.5%)  trail  0.7h
  SI           $19.51 -> $41.41 (+112.3%)  trail  1.2h
signals skipped by the sizer/risk rules: already_traded_token 123

CORESIGHT ARCHIVE (878 calls archived, 878 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             878   878     1.48x    33%     7%
tier 1                   179   179     1.50x    37%     8%
tier 2                   479   479     1.47x    30%     6%
tier 3                   163   163     1.34x    34%     9%
tier 5                    57    57     1.68x    40%     9%
bundler 0%               186   186     1.49x    36%     8%
bundler >0-20%           168   168     1.47x    32%     4%
bundler >20%             524   524     1.47x    32%     8%
smart money 0            281   281     1.50x    34%     9%
smart money 1-4          290   290     1.42x    30%     6%
smart money 5+           307   307     1.52x    34%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
