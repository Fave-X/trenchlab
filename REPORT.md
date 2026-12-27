# TrenchLab report

Updated: 2026-12-27 10:32 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           84651
passed SCOUT         190
  killed by SCORE    25
  killed by AUDIT    84
FINAL PASS           81

top kill reasons at first sighting (a pool can have several):
  too_young                    83306
  few_unique_buyers            80462
  liquidity_low                78709
  volume_below_liquidity       63288
  sells_dominate               24767
  wash_churn                   24044
  overheated                    9255
  missing                       2806
  too_old                        815
  coresight_call                  81

OUTCOMES (median price change from first sighting / first pass; 5442 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   81    -3.3%    -9.5%   -44.0%   -83.7%    58%
SCOUT PASS, killed later    109   +11.8%   +25.5%    +0.0%   -20.6%    57%
KILLED (tracked)           9504    +2.0%    -0.4%   -62.3%    -1.1%    26%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     280     +1.1%    +14.9%    13%
coresight_call                 80    -16.5%   +478.4%     5%
wash_churn                     67     +0.0%       -      19%
overheated                     25    -33.7%       -      28%
too_old                        20     -2.6%     +2.8%     5%
liquidity_low                  20     +0.0%    -69.7%    25%
volume_below_liquidity          8    +11.0%    -99.8%    50%
sells_dominate                  2    -48.6%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        95    -43.7%    -99.5%    62%
70-79      72    -20.9%    -75.8%    56%
60-69      15    -28.8%    -55.8%    40%
<60         8    -12.0%    -53.6%    50%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      780     +4.4%    -20.5%    -77.0%    35%
<15%      506     +3.4%     +0.5%     -0.6%    15%
15-30%      5     -0.6%    -18.8%     -3.5%    60%
30%+       15     +1.0%     -0.4%     -0.2%     0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      734     +1.2%     -5.5%    -48.3%    35%
<20%      510     +8.6%     +0.0%    -76.7%    18%
20%+       62    +35.1%     +1.1%       -       8%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%     1298     +3.7%     -3.9%    -53.6%    27%
20-40%      3   +149.9%   +201.9%       -      33%
40%+        5     +0.0%     +0.0%    +86.1%    20%
tokens analysed: 1053 | helius credits today: 3724/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   81    23%     -7.8%   -13.3%   -99.4%
   -6%     20%   81    23%     -8.2%   -14.0%   -99.4%
   -6%     30%   81    20%     -9.2%   -14.5%   -99.4%
  -10%     12%   81    26%     -6.6%   -15.3%   -99.4%
  -10%     20%   81    27%     -7.2%   -16.8%   -99.4%
  -10%     30%   81    22%     -8.8%   -17.7%   -99.4%
  -15%     12%   81    28%     -7.6%   -18.7%   -99.4%
  -15%     20%   81    30%     -9.3%   -20.3%   -99.4%
  -15%     30%   81    23%    -12.9%   -21.9%   -99.8%
  -25%     12%   81    30%    -10.0%   -14.0%   -99.4%
  -25%     20%   81    32%    -14.1%   -28.5%   -99.8%
  -25%     30%   81    26%    -19.9%   -30.1%   -99.8%
  best so far: stop -10%, trail from +12% -> avg -6.6% per trade over n=81
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J             K             L
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-18 14:50   12-18 14:50   12-20 09:30   12-20 09:30   12-20 09:40   12-22 13:00   12-22 13:00
equity                       $413.17       $352.38       $500.00       $310.40       $407.39       $388.77       $485.67       $459.64       $398.61       $472.48       $459.41       $377.56
return                        -17.4%        -29.5%         +0.0%        -37.9%        -18.5%        -22.2%         -2.9%         -8.1%        -20.3%         -5.5%         -8.1%        -24.5%
closed trades                     55            40             0            59            14           100             5            31            32            23            16            38
win rate                         24%           20%             -           19%            0%           26%           20%           23%           25%           22%           25%           24%
avg net / trade                -6.2%        -17.2%             -        -15.8%        -28.9%         -9.9%        -28.9%         -5.2%        -14.2%         -4.2%         -8.6%        -15.5%
expectancy $/trade            $-1.58        $-3.69             -        $-3.21        $-6.62        $-1.16        $-2.87        $-1.27        $-3.23        $-1.07        $-2.10        $-3.45
max drawdown                  -28.2%        -33.3%          0.0%        -40.1%        -19.6%        -25.4%         -4.2%         -8.7%        -23.8%         -7.9%         -8.3%        -27.7%
open now                           0             0             0             0             0             2             0             2             3             1             3             2
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $413.17 (-17.4%) | cash $413.17 | open 0 | max drawdown -28.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 55 | win 13/55 (24%) | avg net -6.2% | realized $-86.83 | expectancy $-1.58/trade
exits: stop 40, trail 15
  (n=55 < 100: noise, not evidence)
last trades:
  FlyTrader    $21.97 -> $28.51 (+29.8%)  trail  0.7h
  Freenet      $22.30 -> $19.97 (-10.4%)  stop  0.5h
  ARRAKEEN     $22.18 -> $15.45 (-30.3%)  stop  0.2h
  INFR         $21.85 -> $34.41 (+57.5%)  trail  0.5h
  ZAPP         $22.47 -> $14.01 (-37.7%)  stop  0.2h
  1SOL         $22.05 -> $18.35 (-16.8%)  stop  1.3h
  Hedwig       $21.86 -> $19.40 (-11.3%)  stop  0.3h
  BUNKER       $21.74 -> $0.08 (-99.7%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 336, daily_loss_limit 149, cooldown_after_loss 10, max_open_positions 2

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $352.38 (-29.5%) | cash $352.38 | open 0 | max drawdown -33.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 40 | win 8/40 (20%) | avg net -17.2% | realized $-147.62 | expectancy $-3.69/trade
exits: stop 31, trail 9
  (n=40 < 100: noise, not evidence)
last trades:
  JESUS        $19.99 -> $16.48 (-17.6%)  stop  0.2h
  SANT         $19.82 -> $16.29 (-17.8%)  stop  0.2h
  TAPP         $19.64 -> $17.37 (-11.6%)  stop  0.2h
  PEPE++       $19.53 -> $16.04 (-17.9%)  stop  0.2h
  JellyStocks  $19.53 -> $12.61 (-35.4%)  stop  0.3h
  2027         $19.01 -> $11.96 (-37.1%)  stop  0.2h
  1SOL         $18.65 -> $16.48 (-11.6%)  stop  0.8h
  BUNKER       $18.54 -> $0.03 (-99.8%)  stop  0.2h
signals skipped by the sizer/risk rules: setup_rejected:lp_not_locked 140, setup_rejected:few_buyers_now 98, setup_rejected:dumping_now 53, daily_loss_limit 53, setup_rejected:sellers_dominate_now 50, setup_rejected:top10_concentrated 36, setup_rejected:volume_dried_up 12, setup_rejected:b_fresh 10, setup_rejected:rc_danger:Symbol Mismatch 5, setup_rejected:b_bundled 4, cooldown_after_loss 3, setup_rejected:rc_danger:Creator history of rugged tokens 2, setup_rejected:unknown:lp_lock 1, already_traded_token 1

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
equity $310.40 (-37.9%) | cash $310.40 | open 0 | max drawdown -40.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 59 | win 11/59 (19%) | avg net -15.8% | realized $-189.60 | expectancy $-3.21/trade
exits: stop 45, trail 13, time 1
  (n=59 < 100: noise, not evidence)
last trades:
  JELLYT       $17.44 -> $12.56 (-28.0%)  stop  0.2h
  MrBeast      $17.20 -> $0.22 (-98.7%)  stop  0.3h
  CRM          $16.35 -> $13.57 (-17.0%)  stop  0.3h
  CC           $16.21 -> $12.55 (-22.6%)  stop  0.5h
  TOMMY        $16.03 -> $13.52 (-15.7%)  stop  0.5h
  Hedwig       $15.90 -> $13.18 (-17.1%)  stop  0.3h
  QPUMP        $15.76 -> $13.35 (-15.3%)  stop  2.3h
  ZECC         $15.64 -> $13.16 (-15.9%)  stop  1.5h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 70

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $407.39 (-18.5%) | cash $407.39 | open 0 | max drawdown -19.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 14 | win 0/14 (0%) | avg net -28.9% | realized $-92.61 | expectancy $-6.62/trade
exits: stop 13, trail 1
  (n=14 < 100: noise, not evidence)
last trades:
  MIRIN        $22.51 -> $18.55 (-17.6%)  stop  0.3h
  MIMIC        $22.31 -> $15.82 (-29.1%)  stop  0.2h
  FIESTA       $21.98 -> $14.45 (-34.3%)  stop  0.2h
  call         $21.61 -> $14.23 (-34.2%)  stop  0.3h
  JELLYT       $21.24 -> $15.31 (-27.9%)  stop  0.2h
  CC           $20.94 -> $16.22 (-22.6%)  stop  0.5h
  TOMMY        $20.71 -> $17.46 (-15.7%)  stop  0.5h
  Hedwig       $20.54 -> $17.04 (-17.0%)  stop  0.3h
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 101, cs_e:bundler_high 9, cs_e:top10_high 2, cs_e:unknown:lp_lock 1, cs_e:top10_concentrated 1, cs_e:lp_not_locked 1

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $388.77 (-22.2%) | cash $365.15 | open 2 | max drawdown -25.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 100 | win 26/100 (26%) | avg net -9.9% | realized $-115.63 | expectancy $-1.16/trade
exits: stop 72, trail 27, time 1
open:
  LEAN         cost $9.61  now $9.48 (-1.3%)  held 0.9h
  $1           cost $9.61  now $14.13 (+47.1%)  held 0.2h
last trades:
  FRIED        $10.20 -> $5.16 (-49.4%)  stop  0.2h
  1SOL         $10.08 -> $3.30 (-67.2%)  stop  0.2h
  ZAPP         $9.91 -> $5.79 (-41.6%)  stop  0.3h
  $1T          $9.94 -> $5.52 (-44.5%)  stop  0.2h
  1SOL         $9.89 -> $14.63 (+48.0%)  trail  2.0h
  Rogalik      $9.81 -> $7.67 (-21.8%)  stop  0.2h
  BUNKER       $9.76 -> $6.38 (-34.6%)  stop  0.8h
  Hedwig       $9.76 -> $7.13 (-27.0%)  stop  0.7h
signals skipped by the sizer/risk rules: already_traded_token 947, cooldown_after_loss 29

================================================================
PAPER BOOK G: CoreSight Tier 1/5 clean (wide -25% stop, +50% trail)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $485.67 (-2.9%) | cash $485.67 | open 0 | max drawdown -4.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 5 | win 1/5 (20%) | avg net -28.9% | realized $-14.33 | expectancy $-2.87/trade
exits: stop 4, trail 1
  (n=5 < 100: noise, not evidence)
last trades:
  MIRIN        $10.00 -> $4.22 (-57.8%)  stop  2.3h
  FIESTA       $9.88 -> $6.47 (-34.6%)  stop  0.2h
  call         $9.82 -> $6.43 (-34.5%)  stop  0.3h
  JELLYT       $9.75 -> $6.99 (-28.3%)  stop  0.2h
  Hedwig       $9.69 -> $10.70 (+10.5%)  trail  3.0h
signals skipped by the sizer/risk rules: cs_g:tier_2_excluded 50, cs_g:liquidity_too_low 26, cs_g:tier_3_excluded 8

================================================================
PAPER BOOK H: Mature survivor rotation (age >= 24h, liq >= $100k, fixed TP +35%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $459.64 (-8.1%) | cash $413.59 | open 2 | max drawdown -8.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 31 | win 7/31 (23%) | avg net -5.2% | realized $-39.44 | expectancy $-1.27/trade
exits: stop 15, time 12, tp 4
  (n=31 < 100: noise, not evidence)
open:
  Pilly        cost $23.38  now $21.33 (-8.8%)  held 9.7h
  UGR          cost $23.59  now $24.71 (+4.8%)  held 3.0h
last trades:
  MEOWCIA      $23.70 -> $18.38 (-22.5%)  stop  0.2h
  baton        $24.39 -> $23.42 (-4.0%)  time  36.0h
  PIE          $23.68 -> $20.05 (-15.3%)  stop  1.2h
  three        $24.49 -> $26.30 (+7.4%)  time  36.0h
  $1           $23.52 -> $18.85 (-19.8%)  stop  2.2h
  GTFS         $23.46 -> $31.81 (+35.6%)  tp  15.3h
  PRECIOUS     $23.44 -> $12.87 (-45.1%)  stop  0.2h
  Punch        $23.48 -> $21.69 (-7.6%)  time  36.0h
signals skipped by the sizer/risk rules: already_traded_token 1562, max_open_positions 20

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $398.61 (-20.3%) | cash $337.46 | open 3 | max drawdown -23.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 32 | win 8/32 (25%) | avg net -14.2% | realized $-103.24 | expectancy $-3.23/trade
exits: stop 16, time 12, tp 4
  (n=32 < 100: noise, not evidence)
open:
  OpiumBird    cost $19.53  now $20.20 (+3.4%)  held 12.5h
  UGR          cost $19.73  now $20.95 (+6.2%)  held 5.0h
  USOV         cost $20.04  now $20.00 (-0.2%)  held 2.5h
last trades:
  CATE         $22.92 -> $22.47 (-2.0%)  time  24.2h
  DREGG        $22.89 -> $19.61 (-14.3%)  time  24.0h
  three        $21.40 -> $16.98 (-20.6%)  stop  16.4h
  USFF         $21.42 -> $4.77 (-77.7%)  stop  24.0h
  TAPP         $20.32 -> $15.31 (-24.7%)  stop  1.0h
  ARRAKEEN     $20.07 -> $11.48 (-42.8%)  stop  0.2h
  $1           $19.67 -> $15.60 (-20.7%)  stop  2.2h
  UGR          $19.64 -> $27.63 (+40.7%)  tp  12.3h
signals skipped by the sizer/risk rules: already_traded_token 1078, max_open_positions 48

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-20 09:40 UTC
================================================================
equity $472.48 (-5.5%) | cash $450.97 | open 1 | max drawdown -7.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 23 | win 5/23 (22%) | avg net -4.2% | realized $-24.72 | expectancy $-1.07/trade
exits: stop 13, time 6, tp 4
  (n=23 < 100: noise, not evidence)
open:
  Pilly        cost $24.31  now $21.51 (-11.5%)  held 8.7h
last trades:
  popferret    $23.36 -> $41.41 (+77.3%)  tp  4.3h
  crypto       $23.29 -> $23.17 (-0.5%)  time  36.0h
  Imagine      $24.34 -> $37.77 (+55.2%)  tp  5.2h
  MEOWCIA      $24.89 -> $19.30 (-22.4%)  stop  0.2h
  baton        $24.27 -> $23.31 (-4.0%)  time  36.0h
  Buttcoin     $24.25 -> $22.07 (-9.0%)  time  36.0h
  $1           $24.57 -> $19.40 (-21.0%)  stop  2.5h
  PRECIOUS     $24.17 -> $13.27 (-45.1%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 1324, max_open_positions 9

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $459.41 (-8.1%) | cash $396.82 | open 3 | max drawdown -8.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 16 | win 4/16 (25%) | avg net -8.6% | realized $-33.58 | expectancy $-2.10/trade
exits: stop 10, time 4, breakeven 1, trail 1
  (n=16 < 100: noise, not evidence)
open:
  Punch        cost $23.32  now $20.72 (-11.2%)  held 19.7h
  $1           cost $23.22  now $20.18 (-13.1%)  held 7.0h
  OpiumBird    cost $23.06  now $21.69 (-5.9%)  held 4.5h
last trades:
  JOB          $24.23 -> $19.17 (-20.9%)  stop  16.5h
  Imagine      $24.03 -> $33.31 (+38.6%)  trail  7.8h
  Pilly        $24.33 -> $19.20 (-21.1%)  stop  4.3h
  PsyopAnime   $24.48 -> $24.23 (-1.0%)  time  36.2h
  three        $24.59 -> $19.52 (-20.6%)  stop  16.4h
  PIE          $23.59 -> $18.52 (-21.5%)  stop  1.3h
  baton        $24.57 -> $19.65 (-20.0%)  stop  31.2h
  fone         $24.38 -> $22.70 (-6.9%)  time  36.2h
signals skipped by the sizer/risk rules: max_open_positions 5

================================================================
PAPER BOOK L: EU/US velocity breakout (08-22 UTC, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $377.56 (-24.5%) | cash $332.06 | open 2 | max drawdown -27.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 38 | win 9/38 (24%) | avg net -15.5% | realized $-131.05 | expectancy $-3.45/trade
exits: stop 28, trail 10
  (n=38 < 100: noise, not evidence)
open:
  LEAN         cost $18.45  now $18.28 (-0.9%)  held 0.9h
  $1           cost $18.44  now $27.21 (+47.5%)  held 0.2h
last trades:
  ARRAKEEN     $19.82 -> $30.65 (+54.6%)  trail  0.3h
  FlyTrader    $20.36 -> $17.10 (-16.0%)  stop  0.3h
  2027         $20.20 -> $13.37 (-33.8%)  stop  0.2h
  Freenet      $20.20 -> $14.51 (-28.2%)  stop  1.2h
  INFR         $19.71 -> $19.74 (+0.2%)  trail  0.3h
  FRIED        $19.57 -> $9.95 (-49.1%)  stop  0.2h
  GOAT         $19.09 -> $9.88 (-48.2%)  stop  0.2h
  Hedwig       $18.63 -> $14.94 (-19.8%)  stop  0.7h
signals skipped by the sizer/risk rules: already_traded_token 249

================================================================
HYPERLIQUID PERPS BOOK M: Hyperliquid Funding Carry (5L/5S dollar-neutral, 48h rebal)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-25 17:30 UTC
================================================================
equity $499.39 (-0.1%) | cash $499.70 | open 10 | funding $+9.38 | max drawdown -2.9%
ledger reconciles: YES
open:
  LONG  INIT       $50.00  entry 0.24626 -> 0.24176 (+7.49, fnd +8.401)
  LONG  SUPER      $50.00  entry 0.10138 -> 0.10001 (-0.13, fnd +0.544)
  LONG  GALA       $50.00  entry 0.000896 -> 0.000865 (-1.66, fnd +0.068)
  LONG  WLFI       $50.00  entry 0.006634 -> 0.006558 (-0.33, fnd +0.239)
  LONG  AERO       $50.00  entry 0.40448 -> 0.41374 (+1.14, fnd -0.002)
  SHORT LIT        $50.00  entry 2.433 -> 2.6524 (-4.48, fnd +0.026)
  SHORT ENA        $50.00  entry 0.12701 -> 0.13125 (-1.64, fnd +0.026)
  SHORT ZRO        $50.00  entry 0.62636 -> 0.61912 (+0.60, fnd +0.026)
  SHORT PUMP       $50.00  entry 0.003099 -> 0.003144 (-0.70, fnd +0.026)
  SHORT ZEC        $50.00  entry 798.06 -> 807.9 (-0.59, fnd +0.025)

================================================================
HYPERLIQUID PERPS BOOK N: Hyperliquid Regime Z-Score (short +2.5s; long -2.8s if BTC>EMA168)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-25 17:30 UTC
================================================================
equity $507.30 (+1.5%) | cash $499.70 | open 5 | funding $-7.98 | max drawdown -2.4%
ledger reconciles: YES
open:
  SHORT USELESS    $100.00  entry 0.12793 -> 0.1271 (+0.77, fnd +0.121)
  SHORT XMR        $99.69  entry 409.51 -> 390.38 (+4.60, fnd -0.061)
  SHORT TAO        $99.14  entry 176.93 -> 185.1 (-4.54, fnd +0.040)
  SHORT MOVE       $100.48  entry 0.004736 -> 0.004318 (+0.76, fnd -8.111)
  SHORT CHIP       $99.34  entry 0.021012 -> 0.019745 (+6.02, fnd +0.025)

CORESIGHT ARCHIVE (896 calls archived, 896 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             896   896     1.48x    33%     7%
tier 1                   181   181     1.50x    38%     8%
tier 2                   490   490     1.47x    30%     6%
tier 3                   167   167     1.34x    35%     8%
tier 5                    58    58     1.68x    40%     9%
bundler 0%               188   188     1.50x    37%     8%
bundler >0-20%           171   171     1.46x    31%     4%
bundler >20%             537   537     1.46x    33%     8%
smart money 0            289   289     1.50x    34%     9%
smart money 1-4          299   299     1.42x    31%     6%
smart money 5+           308   308     1.52x    34%     6%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
