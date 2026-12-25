# TrenchLab report

Updated: 2026-12-25 18:32 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           72106
passed SCOUT         153
  killed by SCORE    19
  killed by AUDIT    67
FINAL PASS           67

top kill reasons at first sighting (a pool can have several):
  too_young                    70920
  few_unique_buyers            68625
  liquidity_low                66880
  volume_below_liquidity       53745
  sells_dominate               21565
  wash_churn                   20030
  overheated                    7707
  missing                       2565
  too_old                        731
  coresight_call                  75

OUTCOMES (median price change from first sighting / first pass; 4637 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   67    -3.3%    -9.5%   -40.8%   -81.5%    58%
SCOUT PASS, killed later     86   +10.7%   +22.1%    +0.0%   -53.6%    56%
KILLED (tracked)           7931    +1.8%    -1.0%   -67.5%    -0.8%    27%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     225    -12.6%       -      13%
coresight_call                 74    -14.3%   +478.4%     5%
wash_churn                     53    -25.5%       -      19%
overheated                     22    -72.4%       -      27%
too_old                        19     -3.4%     +2.8%     5%
liquidity_low                  17     +0.0%    -69.7%    29%
volume_below_liquidity          7     +7.6%    -99.8%    57%
sells_dominate                  2    -48.6%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        74    -43.7%    -99.5%    61%
70-79      58    -28.8%    -75.9%    57%
60-69      14    -22.1%    -55.8%    36%
<60         7    -18.8%    -53.6%    57%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      647     +4.2%    -20.5%    -74.8%    34%
<15%      408     +4.1%     +0.2%     +3.4%    16%
15-30%      4    +13.5%     -9.7%     -3.5%    50%
30%+       14     +0.5%     -0.4%     -0.2%     0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      641     +1.0%     -3.9%    -27.3%    32%
<20%      390    +17.7%     -8.1%    -75.9%    21%
20%+       42    +20.2%     +1.1%       -       2%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%     1066     +3.7%     -4.0%    -34.4%    27%
20-40%      3   +149.9%   +201.9%       -      33%
40%+        4   +117.4%   +124.4%       -       0%
tokens analysed: 868 | helius credits today: 7694/25000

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
equity                       $445.40       $392.79       $500.00       $326.07       $418.85       $415.16       $484.66       $469.03       $427.37       $492.39       $472.80       $396.41
return                        -10.9%        -21.4%         +0.0%        -34.8%        -16.2%        -17.0%         -3.1%         -6.2%        -14.5%         -1.5%         -5.4%        -20.7%
closed trades                     43            34             0            53            11            81             4            24            27            19            13            28
win rate                         23%           24%             -           21%            0%           26%            0%           21%           26%           26%           31%           21%
avg net / trade                -4.6%        -14.0%             -        -15.6%        -31.8%         -8.5%        -38.8%         -4.7%        -12.2%         -0.9%         -6.8%        -16.0%
expectancy $/trade            $-1.27        $-3.15             -        $-3.26        $-7.38        $-1.05        $-3.83        $-1.17        $-2.85        $-0.29        $-1.69        $-3.70
max drawdown                  -24.1%        -25.6%          0.0%        -37.1%        -17.3%        -19.6%         -3.8%         -6.9%        -16.4%         -7.9%         -5.7%        -23.4%
open now                           0             0             0             1             0             0             0             2             1             2             2             1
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
signals skipped by the sizer/risk rules: already_traded_token 274, daily_loss_limit 121, cooldown_after_loss 9, max_open_positions 2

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
signals skipped by the sizer/risk rules: setup_rejected:lp_not_locked 126, setup_rejected:few_buyers_now 67, setup_rejected:dumping_now 50, setup_rejected:sellers_dominate_now 47, daily_loss_limit 43, setup_rejected:top10_concentrated 12, setup_rejected:volume_dried_up 10, setup_rejected:b_fresh 10, setup_rejected:rc_danger:Symbol Mismatch 5, setup_rejected:b_bundled 4, cooldown_after_loss 3, setup_rejected:unknown:lp_lock 1, already_traded_token 1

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
equity $326.07 (-34.8%) | cash $310.62 | open 1 | max drawdown -37.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 53 | win 11/53 (21%) | avg net -15.6% | realized $-173.03 | expectancy $-3.26/trade
exits: stop 39, trail 13, time 1
  (n=53 < 100: noise, not evidence)
open:
  CRM          cost $16.35  now $15.45 (-5.5%)  held 0.2h
last trades:
  MUNARA       $17.04 -> $20.33 (+19.3%)  trail  0.7h
  MERS         $17.20 -> $21.34 (+24.1%)  trail  1.8h
  Qora         $17.41 -> $14.21 (-18.4%)  stop  0.3h
  RUDOLPH      $17.25 -> $23.84 (+38.2%)  trail  0.7h
  S0NDER       $17.58 -> $20.91 (+19.0%)  trail  0.5h
  call         $17.74 -> $11.67 (-34.2%)  stop  0.3h
  JELLYT       $17.44 -> $12.56 (-28.0%)  stop  0.2h
  MrBeast      $17.20 -> $0.22 (-98.7%)  stop  0.3h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 66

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
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 95, cs_e:bundler_high 9, cs_e:top10_high 2, cs_e:unknown:lp_lock 1, cs_e:top10_concentrated 1, cs_e:lp_not_locked 1

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $415.16 (-17.0%) | cash $415.16 | open 0 | max drawdown -19.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 81 | win 21/81 (26%) | avg net -8.5% | realized $-84.84 | expectancy $-1.05/trade
exits: stop 58, trail 22, time 1
  (n=81 < 100: noise, not evidence)
last trades:
  SI           $10.65 -> $22.56 (+111.8%)  trail  1.2h
  SANTAPEPE    $10.89 -> $3.91 (-64.1%)  stop  0.5h
  COOLMOON     $10.71 -> $6.38 (-40.4%)  stop  0.2h
  JESUS        $10.71 -> $8.26 (-22.9%)  stop  0.5h
  2099         $10.54 -> $5.99 (-43.2%)  stop  0.8h
  JESUS        $10.45 -> $8.28 (-20.7%)  stop  0.2h
  SANT         $10.43 -> $13.85 (+32.8%)  trail  4.7h
  Pumpmas      $10.46 -> $7.13 (-31.8%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 789, cooldown_after_loss 24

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
signals skipped by the sizer/risk rules: cs_g:tier_2_excluded 44, cs_g:liquidity_too_low 25, cs_g:tier_3_excluded 7

================================================================
PAPER BOOK H: Mature survivor rotation (age >= 24h, liq >= $100k, fixed TP +35%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $469.03 (-6.2%) | cash $423.15 | open 2 | max drawdown -6.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 24 | win 5/24 (21%) | avg net -4.7% | realized $-27.97 | expectancy $-1.17/trade
exits: stop 12, time 9, tp 3
  (n=24 < 100: noise, not evidence)
open:
  baton        cost $24.39  now $24.03 (-1.5%)  held 31.2h
  three        cost $24.49  now $21.84 (-10.8%)  held 27.0h
last trades:
  PsyopAnime   $24.35 -> $23.43 (-3.8%)  time  36.2h
  TROLL        $24.11 -> $23.81 (-1.2%)  time  36.2h
  crypto       $23.90 -> $23.78 (-0.5%)  time  36.0h
  CATE         $24.32 -> $23.73 (-2.4%)  time  36.0h
  KM           $24.74 -> $19.92 (-19.5%)  stop  1.7h
  Imagine      $24.30 -> $20.31 (-16.4%)  stop  11.5h
  PINO         $24.24 -> $21.51 (-11.3%)  time  36.2h
  MEOWCIA      $23.70 -> $18.38 (-22.5%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 1429, max_open_positions 20

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $427.37 (-14.5%) | cash $401.67 | open 1 | max drawdown -16.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 27 | win 7/27 (26%) | avg net -12.2% | realized $-76.91 | expectancy $-2.85/trade
exits: stop 12, time 12, tp 3
  (n=27 < 100: noise, not evidence)
open:
  USFF         cost $21.42  now $25.70 (+20.0%)  held 11.9h
last trades:
  JOB          $23.77 -> $18.98 (-20.2%)  stop  8.7h
  GTFS         $22.76 -> $0.00 (-100.0%)  stop  1.8h
  JUNE         $21.76 -> $12.71 (-41.6%)  stop  0.3h
  Imagine      $22.85 -> $32.68 (+43.0%)  tp  5.8h
  Pilly        $21.67 -> $16.43 (-24.2%)  stop  3.2h
  CATE         $22.92 -> $22.47 (-2.0%)  time  24.2h
  DREGG        $22.89 -> $19.61 (-14.3%)  time  24.0h
  three        $21.40 -> $16.98 (-20.6%)  stop  16.4h
signals skipped by the sizer/risk rules: already_traded_token 919, max_open_positions 48

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-20 09:40 UTC
================================================================
equity $492.39 (-1.5%) | cash $445.97 | open 2 | max drawdown -7.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 19 | win 5/19 (26%) | avg net -0.9% | realized $-5.51 | expectancy $-0.29/trade
exits: stop 11, time 4, tp 4
  (n=19 < 100: noise, not evidence)
open:
  baton        cost $24.27  now $23.91 (-1.5%)  held 31.2h
  Buttcoin     cost $24.25  now $22.51 (-7.2%)  held 23.7h
last trades:
  67           $23.29 -> $36.13 (+55.1%)  tp  1.5h
  mihao        $23.40 -> $18.64 (-20.3%)  stop  30.3h
  PINO         $23.17 -> $18.46 (-20.3%)  stop  22.0h
  SI           $23.45 -> $18.73 (-20.1%)  stop  15.3h
  popferret    $23.36 -> $41.41 (+77.3%)  tp  4.3h
  crypto       $23.29 -> $23.17 (-0.5%)  time  36.0h
  Imagine      $24.34 -> $37.77 (+55.2%)  tp  5.2h
  MEOWCIA      $24.89 -> $19.30 (-22.4%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 1226, max_open_positions 9

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $472.80 (-5.4%) | cash $429.14 | open 2 | max drawdown -5.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 13 | win 4/13 (31%) | avg net -6.8% | realized $-21.91 | expectancy $-1.69/trade
exits: stop 8, time 3, breakeven 1, trail 1
  (n=13 < 100: noise, not evidence)
open:
  baton        cost $24.57  now $21.56 (-12.3%)  held 18.0h
  fone         cost $24.38  now $22.10 (-9.3%)  held 16.9h
last trades:
  STONK        $24.94 -> $27.22 (+9.1%)  time  36.2h
  DOF          $24.94 -> $36.66 (+47.0%)  time  36.0h
  SLUSH        $24.33 -> $15.67 (-35.6%)  stop  13.5h
  JOB          $24.23 -> $19.17 (-20.9%)  stop  16.5h
  Imagine      $24.03 -> $33.31 (+38.6%)  trail  7.8h
  Pilly        $24.33 -> $19.20 (-21.1%)  stop  4.3h
  PsyopAnime   $24.48 -> $24.23 (-1.0%)  time  36.2h
  three        $24.59 -> $19.52 (-20.6%)  stop  16.4h
signals skipped by the sizer/risk rules: max_open_positions 5

================================================================
PAPER BOOK L: EU/US velocity breakout (08-22 UTC, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $396.41 (-20.7%) | cash $376.59 | open 1 | max drawdown -23.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 28 | win 6/28 (21%) | avg net -16.0% | realized $-103.59 | expectancy $-3.70/trade
exits: stop 21, trail 7
  (n=28 < 100: noise, not evidence)
open:
  TAPP         cost $19.82  now $19.82 (+0.0%)  held 0.0h
last trades:
  SantaHat     $20.07 -> $12.02 (-40.1%)  stop  0.2h
  ANTC         $19.67 -> $16.42 (-16.5%)  stop  0.7h
  ONLYPUMP     $19.51 -> $17.65 (-9.5%)  trail  0.7h
  SI           $19.51 -> $41.41 (+112.3%)  trail  1.2h
  SANT         $20.51 -> $16.61 (-19.0%)  stop  0.2h
  2099         $20.51 -> $21.09 (+2.8%)  trail  0.7h
  JESUS        $20.35 -> $16.21 (-20.4%)  stop  0.2h
  Pumpmas      $20.14 -> $13.79 (-31.5%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 162

================================================================
HYPERLIQUID PERPS BOOK M: Hyperliquid Funding Carry (5L/5S dollar-neutral, 48h rebal)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-25 17:30 UTC
================================================================
equity $498.92 (-0.2%) | cash $499.70 | open 10 | funding $+0.19 | max drawdown -0.3%
ledger reconciles: YES
open:
  LONG  INIT       $50.00  entry 0.24626 -> 0.24349 (-0.44, fnd +0.127)
  LONG  SUPER      $50.00  entry 0.10138 -> 0.1031 (+0.90, fnd +0.055)
  LONG  GALA       $50.00  entry 0.000896 -> 0.000892 (-0.22, fnd -0.000)
  LONG  WLFI       $50.00  entry 0.006634 -> 0.006624 (-0.07, fnd +0.005)
  LONG  AERO       $50.00  entry 0.40448 -> 0.40655 (+0.26, fnd +0.002)
  SHORT LIT        $50.00  entry 2.433 -> 2.4438 (-0.22, fnd +0.001)
  SHORT ENA        $50.00  entry 0.12701 -> 0.12806 (-0.41, fnd +0.001)
  SHORT ZRO        $50.00  entry 0.62636 -> 0.62378 (+0.21, fnd +0.001)
  SHORT PUMP       $50.00  entry 0.003099 -> 0.003121 (-0.35, fnd +0.001)
  SHORT ZEC        $50.00  entry 798.06 -> 804.95 (-0.43, fnd +0.001)

================================================================
HYPERLIQUID PERPS BOOK N: Hyperliquid Regime Z-Score (short +2.5s; long -2.8s if BTC>EMA168)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-25 17:30 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | funding $+0.00 | max drawdown 0.0%
ledger reconciles: YES

CORESIGHT ARCHIVE (882 calls archived, 880 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             882   880     1.48x    33%     7%
tier 1                   179   179     1.50x    37%     8%
tier 2                   482   481     1.47x    30%     6%
tier 3                   164   163     1.34x    34%     9%
tier 5                    57    57     1.68x    40%     9%
bundler 0%               186   186     1.49x    36%     8%
bundler >0-20%           169   169     1.46x    31%     4%
bundler >20%             527   525     1.47x    33%     8%
smart money 0            283   282     1.50x    34%     9%
smart money 1-4          292   291     1.42x    31%     6%
smart money 5+           307   307     1.52x    34%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
