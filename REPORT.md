# TrenchLab report

Updated: 2026-12-25 04:22 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           67700
passed SCOUT         140
  killed by SCORE    17
  killed by AUDIT    61
FINAL PASS           62

top kill reasons at first sighting (a pool can have several):
  too_young                    66562
  few_unique_buyers            64427
  liquidity_low                62723
  volume_below_liquidity       50389
  sells_dominate               20320
  wash_churn                   18612
  overheated                    7220
  missing                       2474
  too_old                        713
  coresight_call                  74

OUTCOMES (median price change from first sighting / first pass; 4356 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   62    -3.2%   -12.0%   -40.8%   -80.9%    58%
SCOUT PASS, killed later     78   +10.9%   +24.1%    -1.7%   -53.6%    58%
KILLED (tracked)           7461    +1.7%    -1.1%   -65.3%    -0.9%    26%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     204     -6.5%       -      13%
coresight_call                 73    -14.3%   +478.4%     5%
wash_churn                     38    -25.5%       -      24%
overheated                     20    -72.4%       -      30%
too_old                        19     -2.6%     +2.8%     5%
liquidity_low                  17     +0.0%    -84.5%    29%
volume_below_liquidity          7     +7.6%    -99.8%    57%
sells_dominate                  2    -48.6%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        66    -47.1%    -99.5%    65%
70-79      54    -28.8%    -77.2%    56%
60-69      13    -22.1%    -55.6%    31%
<60         7    -18.8%    -53.6%    57%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      603     +4.2%    -19.0%    -73.9%    35%
<15%      360     +4.2%     +0.3%     +3.4%    16%
15-30%      4    +13.5%     -9.7%     -3.5%    50%
30%+       13     +0.5%     -0.4%     -0.2%     0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      599     +1.0%     -3.7%    -26.1%    33%
<20%      341    +17.7%     -6.5%    -24.4%    21%
20%+       40    +19.4%     +1.1%       -       2%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      974     +3.7%     -3.9%    -24.9%    28%
20-40%      3   +149.9%   +201.9%       -      33%
40%+        3     +0.0%     +0.0%       -       0%
tokens analysed: 805 | helius credits today: 1712/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   62    23%     -8.3%   -14.3%   -99.4%
   -6%     20%   62    23%     -8.6%   -14.4%   -99.4%
   -6%     30%   62    19%     -9.7%   -14.6%   -99.4%
  -10%     12%   62    26%     -6.7%   -16.1%   -99.4%
  -10%     20%   62    26%     -7.4%   -17.7%   -99.4%
  -10%     30%   62    21%     -9.1%   -18.2%   -99.4%
  -15%     12%   62    27%     -7.3%   -19.3%   -99.4%
  -15%     20%   62    27%     -8.3%   -20.3%   -99.4%
  -15%     30%   62    23%    -10.9%   -21.4%   -99.4%
  -25%     12%   62    29%    -10.8%   -21.8%   -99.4%
  -25%     20%   62    31%    -13.7%   -28.4%   -99.8%
  -25%     30%   62    26%    -18.9%   -30.1%   -99.8%
  best so far: stop -10%, trail from +12% -> avg -6.7% per trade over n=62
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J             K             L
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-18 14:50   12-18 14:50   12-20 09:30   12-20 09:30   12-20 09:40   12-22 13:00   12-22 13:00
equity                       $460.31       $397.62       $500.00       $348.82       $424.78       $421.80       $487.42       $488.64       $427.52       $498.85       $480.30       $410.22
return                         -7.9%        -20.5%         +0.0%        -30.2%        -15.0%        -15.6%         -2.5%         -2.3%        -14.5%         -0.2%         -3.9%        -18.0%
closed trades                     39            31             0            51            10            77             3            21            25            18            10            24
win rate                         26%           23%             -           22%            0%           26%            0%           24%           28%           28%           40%           21%
avg net / trade                -3.4%        -14.6%             -        -13.7%        -32.2%         -8.1%        -42.3%         -3.0%        -11.7%         +0.3%         -4.6%        -15.9%
expectancy $/trade            $-1.02        $-3.30             -        $-2.96        $-7.52        $-1.02        $-4.19        $-0.76        $-2.77        $+0.00        $-1.15        $-3.74
max drawdown                  -24.1%        -25.5%          0.0%        -34.2%        -16.2%        -19.1%         -3.3%         -5.1%        -16.1%         -7.9%         -4.6%        -23.4%
open now                           0             0             0             1             1             0             1             4             2             2             5             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $460.31 (-7.9%) | cash $460.31 | open 0 | max drawdown -24.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 39 | win 10/39 (26%) | avg net -3.4% | realized $-39.69 | expectancy $-1.02/trade
exits: stop 27, trail 12
  (n=39 < 100: noise, not evidence)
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
equity $397.62 (-20.5%) | cash $397.62 | open 0 | max drawdown -25.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 31 | win 7/31 (23%) | avg net -14.6% | realized $-102.38 | expectancy $-3.30/trade
exits: stop 23, trail 8
  (n=31 < 100: noise, not evidence)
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
equity $348.82 (-30.2%) | cash $331.38 | open 1 | max drawdown -34.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 51 | win 11/51 (22%) | avg net -13.7% | realized $-151.18 | expectancy $-2.96/trade
exits: stop 37, trail 13, time 1
  (n=51 < 100: noise, not evidence)
open:
  JELLYT       cost $17.44  now $17.44 (+0.0%)  held 0.0h
last trades:
  LunCoSim     $17.79 -> $14.96 (-15.9%)  stop  0.7h
  Popcat       $17.65 -> $5.46 (-69.0%)  stop  0.7h
  MUNARA       $17.04 -> $20.33 (+19.3%)  trail  0.7h
  MERS         $17.20 -> $21.34 (+24.1%)  trail  1.8h
  Qora         $17.41 -> $14.21 (-18.4%)  stop  0.3h
  RUDOLPH      $17.25 -> $23.84 (+38.2%)  trail  0.7h
  S0NDER       $17.58 -> $20.91 (+19.0%)  trail  0.5h
  call         $17.74 -> $11.67 (-34.2%)  stop  0.3h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 65

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $424.78 (-15.0%) | cash $403.54 | open 1 | max drawdown -16.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 10 | win 0/10 (0%) | avg net -32.2% | realized $-75.22 | expectancy $-7.52/trade
exits: stop 9, trail 1
  (n=10 < 100: noise, not evidence)
open:
  JELLYT       cost $21.24  now $21.24 (+0.0%)  held 0.0h
last trades:
  PQC          $24.72 -> $20.91 (-15.4%)  stop  0.3h
  KING         $24.53 -> $14.25 (-41.9%)  stop  0.8h
  REINAI       $24.01 -> $0.90 (-96.3%)  stop  0.2h
  Pablito      $22.86 -> $15.85 (-30.7%)  stop  0.8h
  MIRIN        $22.51 -> $18.55 (-17.6%)  stop  0.3h
  MIMIC        $22.31 -> $15.82 (-29.1%)  stop  0.2h
  FIESTA       $21.98 -> $14.45 (-34.3%)  stop  0.2h
  call         $21.61 -> $14.23 (-34.2%)  stop  0.3h
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 93, cs_e:bundler_high 9, cs_e:unknown:lp_lock 1, cs_e:top10_high 1, cs_e:top10_concentrated 1, cs_e:lp_not_locked 1

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $421.80 (-15.6%) | cash $421.80 | open 0 | max drawdown -19.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 77 | win 20/77 (26%) | avg net -8.1% | realized $-78.20 | expectancy $-1.02/trade
exits: stop 55, trail 21, time 1
  (n=77 < 100: noise, not evidence)
last trades:
  QSOLC        $10.45 -> $25.41 (+143.1%)  trail  3.8h
  SantaHat     $10.82 -> $6.45 (-40.4%)  stop  0.2h
  ANTC         $10.72 -> $8.07 (-24.7%)  stop  1.0h
  ONLYPUMP     $10.65 -> $8.31 (-22.0%)  stop  0.8h
  SI           $10.65 -> $22.56 (+111.8%)  trail  1.2h
  SANTAPEPE    $10.89 -> $3.91 (-64.1%)  stop  0.5h
  COOLMOON     $10.71 -> $6.38 (-40.4%)  stop  0.2h
  JESUS        $10.71 -> $8.26 (-22.9%)  stop  0.5h
signals skipped by the sizer/risk rules: already_traded_token 737, cooldown_after_loss 22

================================================================
PAPER BOOK G: CoreSight Tier 1/5 clean (wide -25% stop, +50% trail)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $487.42 (-2.5%) | cash $477.67 | open 1 | max drawdown -3.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 3 | win 0/3 (0%) | avg net -42.3% | realized $-12.58 | expectancy $-4.19/trade
exits: stop 3
  (n=3 < 100: noise, not evidence)
open:
  JELLYT       cost $9.75  now $9.75 (+0.0%)  held 0.0h
last trades:
  MIRIN        $10.00 -> $4.22 (-57.8%)  stop  2.3h
  FIESTA       $9.88 -> $6.47 (-34.6%)  stop  0.2h
  call         $9.82 -> $6.43 (-34.5%)  stop  0.3h
signals skipped by the sizer/risk rules: cs_g:tier_2_excluded 42, cs_g:liquidity_too_low 25, cs_g:tier_3_excluded 6

================================================================
PAPER BOOK H: Mature survivor rotation (age >= 24h, liq >= $100k, fixed TP +35%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $488.64 (-2.3%) | cash $386.65 | open 4 | max drawdown -5.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 21 | win 5/21 (24%) | avg net -3.0% | realized $-15.93 | expectancy $-0.76/trade
exits: stop 10, time 8, tp 3
  (n=21 < 100: noise, not evidence)
open:
  PINO         cost $24.24  now $24.50 (+1.1%)  held 30.4h
  baton        cost $24.39  now $24.27 (-0.5%)  held 17.0h
  three        cost $24.49  now $27.29 (+11.4%)  held 12.9h
  Imagine      cost $24.30  now $25.93 (+6.7%)  held 6.7h
last trades:
  mihao        $24.50 -> $29.04 (+18.5%)  time  36.2h
  67           $23.82 -> $33.78 (+41.8%)  tp  0.8h
  WhiteWhale   $24.57 -> $24.71 (+0.6%)  time  36.0h
  PsyopAnime   $24.35 -> $23.43 (-3.8%)  time  36.2h
  TROLL        $24.11 -> $23.81 (-1.2%)  time  36.2h
  crypto       $23.90 -> $23.78 (-0.5%)  time  36.0h
  CATE         $24.32 -> $23.73 (-2.4%)  time  36.0h
  KM           $24.74 -> $19.92 (-19.5%)  stop  1.7h
signals skipped by the sizer/risk rules: already_traded_token 1293, max_open_positions 20

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $427.52 (-14.5%) | cash $386.49 | open 2 | max drawdown -16.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 25 | win 7/25 (28%) | avg net -11.7% | realized $-69.22 | expectancy $-2.77/trade
exits: stop 11, time 11, tp 3
  (n=25 < 100: noise, not evidence)
open:
  DREGG        cost $22.89  now $19.41 (-15.2%)  held 20.4h
  three        cost $21.40  now $21.62 (+1.0%)  held 4.6h
last trades:
  PRECIOUS     $23.24 -> $14.06 (-39.5%)  stop  5.7h
  PINO         $23.21 -> $19.37 (-16.5%)  time  24.0h
  JOB          $23.77 -> $18.98 (-20.2%)  stop  8.7h
  GTFS         $22.76 -> $0.00 (-100.0%)  stop  1.8h
  JUNE         $21.76 -> $12.71 (-41.6%)  stop  0.3h
  Imagine      $22.85 -> $32.68 (+43.0%)  tp  5.8h
  Pilly        $21.67 -> $16.43 (-24.2%)  stop  3.2h
  CATE         $22.92 -> $22.47 (-2.0%)  time  24.2h
signals skipped by the sizer/risk rules: already_traded_token 838, max_open_positions 48

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-20 09:40 UTC
================================================================
equity $498.85 (-0.2%) | cash $451.55 | open 2 | max drawdown -7.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 18 | win 5/18 (28%) | avg net +0.3% | realized $+0.07 | expectancy $+0.00/trade
exits: stop 10, time 4, tp 4
  (n=18 < 100: noise, not evidence)
open:
  baton        cost $24.27  now $24.15 (-0.5%)  held 17.0h
  Buttcoin     cost $24.25  now $23.16 (-4.5%)  held 9.5h
last trades:
  SAPLING      $23.32 -> $18.32 (-21.5%)  stop  1.0h
  67           $23.29 -> $36.13 (+55.1%)  tp  1.5h
  mihao        $23.40 -> $18.64 (-20.3%)  stop  30.3h
  PINO         $23.17 -> $18.46 (-20.3%)  stop  22.0h
  SI           $23.45 -> $18.73 (-20.1%)  stop  15.3h
  popferret    $23.36 -> $41.41 (+77.3%)  tp  4.3h
  crypto       $23.29 -> $23.17 (-0.5%)  time  36.0h
  Imagine      $24.34 -> $37.77 (+55.2%)  tp  5.2h
signals skipped by the sizer/risk rules: already_traded_token 1146, max_open_positions 9

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $480.30 (-3.9%) | cash $366.18 | open 5 | max drawdown -4.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 10 | win 4/10 (40%) | avg net -4.6% | realized $-11.47 | expectancy $-1.15/trade
exits: stop 6, time 2, breakeven 1, trail 1
  (n=10 < 100: noise, not evidence)
open:
  PsyopAnime   cost $24.48  now $23.63 (-3.5%)  held 32.9h
  three        cost $24.59  now $24.85 (+1.1%)  held 4.6h
  Pilly        cost $24.33  now $19.64 (-19.3%)  held 4.2h
  baton        cost $24.57  now $22.36 (-9.0%)  held 3.9h
  fone         cost $24.38  now $23.65 (-3.0%)  held 2.7h
last trades:
  SAPLING      $24.79 -> $18.62 (-24.9%)  stop  1.5h
  SOLC         $24.82 -> $19.72 (-20.5%)  stop  4.5h
  CLAUDIA      $24.94 -> $19.86 (-20.4%)  stop  28.7h
  STONK        $24.94 -> $27.22 (+9.1%)  time  36.2h
  DOF          $24.94 -> $36.66 (+47.0%)  time  36.0h
  SLUSH        $24.33 -> $15.67 (-35.6%)  stop  13.5h
  JOB          $24.23 -> $19.17 (-20.9%)  stop  16.5h
  Imagine      $24.03 -> $33.31 (+38.6%)  trail  7.8h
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

CORESIGHT ARCHIVE (877 calls archived, 875 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             877   875     1.48x    33%     7%
tier 1                   179   178     1.49x    37%     8%
tier 2                   478   477     1.47x    30%     6%
tier 3                   163   163     1.34x    34%     9%
tier 5                    57    57     1.68x    40%     9%
bundler 0%               185   184     1.49x    36%     8%
bundler >0-20%           168   168     1.47x    32%     4%
bundler >20%             524   523     1.46x    32%     8%
smart money 0            280   279     1.50x    34%     9%
smart money 1-4          290   289     1.42x    30%     6%
smart money 5+           307   307     1.52x    34%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
