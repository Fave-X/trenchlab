# TrenchLab report

Updated: 2026-12-26 22:52 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           80839
passed SCOUT         179
  killed by SCORE    24
  killed by AUDIT    78
FINAL PASS           77

top kill reasons at first sighting (a pool can have several):
  too_young                    79548
  few_unique_buyers            76856
  liquidity_low                75097
  volume_below_liquidity       60307
  sells_dominate               23774
  wash_churn                   22672
  overheated                    8805
  missing                       2757
  too_old                        792
  coresight_call                  79

OUTCOMES (median price change from first sighting / first pass; 5193 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   77    -3.2%    -8.8%   -40.6%   -85.9%    57%
SCOUT PASS, killed later    102   +10.8%   +25.5%    -1.7%   -20.6%    56%
KILLED (tracked)           9016    +2.1%    -0.5%   -65.0%    -1.2%    26%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     265     +1.0%       -      13%
coresight_call                 78    -16.5%   +478.4%     5%
wash_churn                     60     +0.0%       -      17%
overheated                     24    -33.7%       -      29%
too_old                        20     -2.6%     +2.8%     5%
liquidity_low                  17     +0.0%    -69.7%    29%
volume_below_liquidity          8    +11.0%    -99.8%    50%
sells_dominate                  2    -48.6%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        87    -47.1%    -99.5%    64%
70-79      70    -20.9%    -75.9%    51%
60-69      14    -25.5%    -55.8%    36%
<60         8    -18.8%    -53.6%    50%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      732     +7.0%    -21.7%    -76.7%    36%
<15%      482     +3.6%     +0.4%     -0.6%    15%
15-30%      5    +13.5%     -9.7%     -3.5%    40%
30%+       15     +1.0%     -0.4%     -0.2%     0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      708     +1.3%     -5.2%    -45.6%    34%
<20%      469    +15.3%     +0.0%    -84.6%    19%
20%+       57    +31.4%     +1.1%       -       5%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%     1226     +4.4%     -4.0%    -48.3%    27%
20-40%      3   +149.9%   +201.9%       -      33%
40%+        5   +117.4%   +124.4%    +86.1%     0%
tokens analysed: 1006 | helius credits today: 9575/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   76    25%     -6.9%   -13.4%   -99.4%
   -6%     20%   76    25%     -7.2%   -13.8%   -99.4%
   -6%     30%   76    21%     -8.3%   -14.4%   -99.4%
  -10%     12%   76    28%     -5.5%   -15.0%   -99.4%
  -10%     20%   76    29%     -6.1%   -16.1%   -99.4%
  -10%     30%   76    24%     -7.8%   -17.6%   -99.4%
  -15%     12%   76    30%     -6.5%   -18.6%   -99.4%
  -15%     20%   76    32%     -7.6%   -19.8%   -99.4%
  -15%     30%   76    25%    -11.5%   -21.4%   -99.8%
  -25%     12%   76    32%     -9.0%   -12.7%   -99.4%
  -25%     20%   76    34%    -12.8%   -28.4%   -99.8%
  -25%     30%   76    28%    -18.9%   -30.1%   -99.8%
  best so far: stop -10%, trail from +12% -> avg -5.5% per trade over n=76
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J             K             L
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-18 14:50   12-18 14:50   12-20 09:30   12-20 09:30   12-20 09:40   12-22 13:00   12-22 13:00
equity                       $449.46       $373.06       $500.00       $318.01       $410.88       $395.46       $484.66       $471.50       $389.59       $491.90       $464.38       $372.64
return                        -10.1%        -25.4%         +0.0%        -36.4%        -17.8%        -20.9%         -3.1%         -5.7%        -22.1%         -1.6%         -7.1%        -25.5%
closed trades                     51            38             0            56            13            94             4            27            31            21            16            37
win rate                         25%           21%             -           20%            0%           27%            0%           22%           23%           24%           25%           24%
avg net / trade                -3.5%        -15.2%             -        -15.8%        -29.9%         -9.2%        -38.8%         -4.6%        -15.9%         -1.5%         -8.6%        -15.4%
expectancy $/trade            $-0.99        $-3.34             -        $-3.25        $-6.86        $-1.10        $-3.83        $-1.14        $-3.59        $-0.41        $-2.10        $-3.44
max drawdown                  -24.1%        -29.4%          0.0%        -38.6%        -18.9%        -23.1%         -3.8%         -6.9%        -23.8%         -7.9%         -7.3%        -26.8%
open now                           1             0             0             0             0             1             0             3             2             1             1             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $449.46 (-10.1%) | cash $426.99 | open 1 | max drawdown -24.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 51 | win 13/51 (25%) | avg net -3.5% | realized $-50.54 | expectancy $-0.99/trade
exits: stop 36, trail 15
  (n=51 < 100: noise, not evidence)
open:
  ZAPP         cost $22.47  now $22.47 (+0.0%)  held 0.0h
last trades:
  TAPP         $22.27 -> $18.20 (-18.3%)  stop  0.5h
  GOAT         $22.33 -> $19.23 (-13.9%)  stop  0.2h
  PEPE++       $21.91 -> $28.14 (+28.4%)  trail  0.4h
  JellyStocks  $22.22 -> $17.17 (-22.7%)  stop  0.5h
  FlyTrader    $21.97 -> $28.51 (+29.8%)  trail  0.7h
  Freenet      $22.30 -> $19.97 (-10.4%)  stop  0.5h
  ARRAKEEN     $22.18 -> $15.45 (-30.3%)  stop  0.2h
  INFR         $21.85 -> $34.41 (+57.5%)  trail  0.5h
signals skipped by the sizer/risk rules: already_traded_token 322, daily_loss_limit 147, cooldown_after_loss 9, max_open_positions 2

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $373.06 (-25.4%) | cash $373.06 | open 0 | max drawdown -29.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 38 | win 8/38 (21%) | avg net -15.2% | realized $-126.94 | expectancy $-3.34/trade
exits: stop 29, trail 9
  (n=38 < 100: noise, not evidence)
last trades:
  SI           $19.78 -> $24.63 (+24.5%)  trail  1.7h
  JELLYT       $19.88 -> $22.09 (+11.1%)  trail  0.5h
  JESUS        $19.99 -> $16.48 (-17.6%)  stop  0.2h
  SANT         $19.82 -> $16.29 (-17.8%)  stop  0.2h
  TAPP         $19.64 -> $17.37 (-11.6%)  stop  0.2h
  PEPE++       $19.53 -> $16.04 (-17.9%)  stop  0.2h
  JellyStocks  $19.53 -> $12.61 (-35.4%)  stop  0.3h
  2027         $19.01 -> $11.96 (-37.1%)  stop  0.2h
signals skipped by the sizer/risk rules: setup_rejected:lp_not_locked 137, setup_rejected:few_buyers_now 72, daily_loss_limit 53, setup_rejected:dumping_now 52, setup_rejected:sellers_dominate_now 50, setup_rejected:top10_concentrated 36, setup_rejected:volume_dried_up 12, setup_rejected:b_fresh 10, setup_rejected:rc_danger:Symbol Mismatch 5, setup_rejected:b_bundled 4, cooldown_after_loss 3, setup_rejected:rc_danger:Creator history of rugged tokens 2, setup_rejected:unknown:lp_lock 1, already_traded_token 1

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
equity $318.01 (-36.4%) | cash $318.01 | open 0 | max drawdown -38.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 56 | win 11/56 (20%) | avg net -15.8% | realized $-181.99 | expectancy $-3.25/trade
exits: stop 42, trail 13, time 1
  (n=56 < 100: noise, not evidence)
last trades:
  RUDOLPH      $17.25 -> $23.84 (+38.2%)  trail  0.7h
  S0NDER       $17.58 -> $20.91 (+19.0%)  trail  0.5h
  call         $17.74 -> $11.67 (-34.2%)  stop  0.3h
  JELLYT       $17.44 -> $12.56 (-28.0%)  stop  0.2h
  MrBeast      $17.20 -> $0.22 (-98.7%)  stop  0.3h
  CRM          $16.35 -> $13.57 (-17.0%)  stop  0.3h
  CC           $16.21 -> $12.55 (-22.6%)  stop  0.5h
  TOMMY        $16.03 -> $13.52 (-15.7%)  stop  0.5h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 69

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $410.88 (-17.8%) | cash $410.88 | open 0 | max drawdown -18.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 13 | win 0/13 (0%) | avg net -29.9% | realized $-89.12 | expectancy $-6.86/trade
exits: stop 12, trail 1
  (n=13 < 100: noise, not evidence)
last trades:
  Pablito      $22.86 -> $15.85 (-30.7%)  stop  0.8h
  MIRIN        $22.51 -> $18.55 (-17.6%)  stop  0.3h
  MIMIC        $22.31 -> $15.82 (-29.1%)  stop  0.2h
  FIESTA       $21.98 -> $14.45 (-34.3%)  stop  0.2h
  call         $21.61 -> $14.23 (-34.2%)  stop  0.3h
  JELLYT       $21.24 -> $15.31 (-27.9%)  stop  0.2h
  CC           $20.94 -> $16.22 (-22.6%)  stop  0.5h
  TOMMY        $20.71 -> $17.46 (-15.7%)  stop  0.5h
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 98, cs_e:bundler_high 9, cs_e:top10_high 2, cs_e:unknown:lp_lock 1, cs_e:top10_concentrated 1, cs_e:lp_not_locked 1

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $395.46 (-20.9%) | cash $386.40 | open 1 | max drawdown -23.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 94 | win 25/94 (27%) | avg net -9.2% | realized $-103.69 | expectancy $-1.10/trade
exits: stop 67, trail 26, time 1
  (n=94 < 100: noise, not evidence)
open:
  ZAPP         cost $9.91  now $9.06 (-8.6%)  held 0.2h
last trades:
  STARKT       $10.27 -> $3.38 (-67.1%)  stop  0.2h
  ARRAKEEN     $10.09 -> $15.55 (+54.1%)  trail  0.3h
  FlyTrader    $10.23 -> $7.21 (-29.5%)  stop  0.5h
  2027         $10.16 -> $6.69 (-34.2%)  stop  0.2h
  Freenet      $10.16 -> $7.26 (-28.5%)  stop  1.2h
  INFR         $10.03 -> $18.33 (+82.8%)  trail  1.0h
  FRIED        $10.20 -> $5.16 (-49.4%)  stop  0.2h
  1SOL         $10.08 -> $3.30 (-67.2%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 899, cooldown_after_loss 26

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
signals skipped by the sizer/risk rules: cs_g:tier_2_excluded 48, cs_g:liquidity_too_low 25, cs_g:tier_3_excluded 8

================================================================
PAPER BOOK H: Mature survivor rotation (age >= 24h, liq >= $100k, fixed TP +35%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $471.50 (-5.7%) | cash $398.78 | open 3 | max drawdown -6.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 27 | win 6/27 (22%) | avg net -4.6% | realized $-30.76 | expectancy $-1.14/trade
exits: stop 13, time 11, tp 3
  (n=27 < 100: noise, not evidence)
open:
  Punch        cost $23.48  now $22.03 (-6.2%)  held 26.5h
  GTFS         cost $23.46  now $26.65 (+13.6%)  held 7.5h
  $1           cost $23.52  now $24.04 (+2.2%)  held 1.5h
last trades:
  CATE         $24.32 -> $23.73 (-2.4%)  time  36.0h
  KM           $24.74 -> $19.92 (-19.5%)  stop  1.7h
  Imagine      $24.30 -> $20.31 (-16.4%)  stop  11.5h
  PINO         $24.24 -> $21.51 (-11.3%)  time  36.2h
  MEOWCIA      $23.70 -> $18.38 (-22.5%)  stop  0.2h
  baton        $24.39 -> $23.42 (-4.0%)  time  36.0h
  PIE          $23.68 -> $20.05 (-15.3%)  stop  1.2h
  three        $24.49 -> $26.30 (+7.4%)  time  36.0h
signals skipped by the sizer/risk rules: already_traded_token 1518, max_open_positions 20

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $389.59 (-22.1%) | cash $349.60 | open 2 | max drawdown -23.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 31 | win 7/31 (23%) | avg net -15.9% | realized $-111.23 | expectancy $-3.59/trade
exits: stop 16, time 12, tp 3
  (n=31 < 100: noise, not evidence)
open:
  UGR          cost $19.64  now $21.79 (+10.9%)  held 4.0h
  OpiumBird    cost $19.53  now $18.20 (-6.8%)  held 0.9h
last trades:
  Pilly        $21.67 -> $16.43 (-24.2%)  stop  3.2h
  CATE         $22.92 -> $22.47 (-2.0%)  time  24.2h
  DREGG        $22.89 -> $19.61 (-14.3%)  time  24.0h
  three        $21.40 -> $16.98 (-20.6%)  stop  16.4h
  USFF         $21.42 -> $4.77 (-77.7%)  stop  24.0h
  TAPP         $20.32 -> $15.31 (-24.7%)  stop  1.0h
  ARRAKEEN     $20.07 -> $11.48 (-42.8%)  stop  0.2h
  $1           $19.67 -> $15.60 (-20.7%)  stop  2.2h
signals skipped by the sizer/risk rules: already_traded_token 1007, max_open_positions 48

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-20 09:40 UTC
================================================================
equity $491.90 (-1.6%) | cash $466.77 | open 1 | max drawdown -7.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 21 | win 5/21 (24%) | avg net -1.5% | realized $-8.66 | expectancy $-0.41/trade
exits: stop 11, time 6, tp 4
  (n=21 < 100: noise, not evidence)
open:
  $1           cost $24.57  now $25.12 (+2.2%)  held 1.5h
last trades:
  PINO         $23.17 -> $18.46 (-20.3%)  stop  22.0h
  SI           $23.45 -> $18.73 (-20.1%)  stop  15.3h
  popferret    $23.36 -> $41.41 (+77.3%)  tp  4.3h
  crypto       $23.29 -> $23.17 (-0.5%)  time  36.0h
  Imagine      $24.34 -> $37.77 (+55.2%)  tp  5.2h
  MEOWCIA      $24.89 -> $19.30 (-22.4%)  stop  0.2h
  baton        $24.27 -> $23.31 (-4.0%)  time  36.0h
  Buttcoin     $24.25 -> $22.07 (-9.0%)  time  36.0h
signals skipped by the sizer/risk rules: already_traded_token 1273, max_open_positions 9

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $464.38 (-7.1%) | cash $443.10 | open 1 | max drawdown -7.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 16 | win 4/16 (25%) | avg net -8.6% | realized $-33.58 | expectancy $-2.10/trade
exits: stop 10, time 4, breakeven 1, trail 1
  (n=16 < 100: noise, not evidence)
open:
  Punch        cost $23.32  now $21.28 (-8.8%)  held 8.0h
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
equity $372.64 (-25.5%) | cash $372.64 | open 0 | max drawdown -26.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 37 | win 9/37 (24%) | avg net -15.4% | realized $-127.36 | expectancy $-3.44/trade
exits: stop 27, trail 10
  (n=37 < 100: noise, not evidence)
last trades:
  wobbles      $19.62 -> $23.60 (+20.3%)  trail  0.7h
  ARRAKEEN     $19.82 -> $30.65 (+54.6%)  trail  0.3h
  FlyTrader    $20.36 -> $17.10 (-16.0%)  stop  0.3h
  2027         $20.20 -> $13.37 (-33.8%)  stop  0.2h
  Freenet      $20.20 -> $14.51 (-28.2%)  stop  1.2h
  INFR         $19.71 -> $19.74 (+0.2%)  trail  0.3h
  FRIED        $19.57 -> $9.95 (-49.1%)  stop  0.2h
  GOAT         $19.09 -> $9.88 (-48.2%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 239

================================================================
HYPERLIQUID PERPS BOOK M: Hyperliquid Funding Carry (5L/5S dollar-neutral, 48h rebal)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-25 17:30 UTC
================================================================
equity $495.09 (-1.0%) | cash $499.70 | open 10 | funding $+6.34 | max drawdown -2.9%
ledger reconciles: YES
open:
  LONG  INIT       $50.00  entry 0.24626 -> 0.22861 (+1.90, fnd +5.484)
  LONG  SUPER      $50.00  entry 0.10138 -> 0.10138 (+0.51, fnd +0.506)
  LONG  GALA       $50.00  entry 0.000896 -> 0.000851 (-2.45, fnd +0.063)
  LONG  WLFI       $50.00  entry 0.006634 -> 0.006547 (-0.46, fnd +0.192)
  LONG  AERO       $50.00  entry 0.40448 -> 0.40948 (+0.62, fnd +0.003)
  SHORT LIT        $50.00  entry 2.433 -> 2.6195 (-3.81, fnd +0.018)
  SHORT ENA        $50.00  entry 0.12701 -> 0.12929 (-0.88, fnd +0.018)
  SHORT ZRO        $50.00  entry 0.62636 -> 0.61799 (+0.69, fnd +0.018)
  SHORT PUMP       $50.00  entry 0.003099 -> 0.003122 (-0.35, fnd +0.018)
  SHORT ZEC        $50.00  entry 798.06 -> 804.19 (-0.37, fnd +0.018)

================================================================
HYPERLIQUID PERPS BOOK N: Hyperliquid Regime Z-Score (short +2.5s; long -2.8s if BTC>EMA168)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-25 17:30 UTC
================================================================
equity $500.75 (+0.1%) | cash $499.70 | open 5 | funding $-6.61 | max drawdown -2.0%
ledger reconciles: YES
open:
  SHORT USELESS    $100.00  entry 0.12793 -> 0.12492 (+2.43, fnd +0.075)
  SHORT XMR        $99.69  entry 409.51 -> 390.07 (+4.68, fnd -0.056)
  SHORT TAO        $99.14  entry 176.93 -> 185.94 (-5.02, fnd +0.026)
  SHORT MOVE       $100.48  entry 0.004736 -> 0.004652 (-4.88, fnd -6.661)
  SHORT CHIP       $99.34  entry 0.021012 -> 0.020201 (+3.85, fnd +0.011)

CORESIGHT ARCHIVE (891 calls archived, 891 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             891   891     1.48x    33%     7%
tier 1                   180   180     1.50x    37%     8%
tier 2                   487   487     1.47x    30%     6%
tier 3                   167   167     1.34x    35%     8%
tier 5                    57    57     1.68x    40%     9%
bundler 0%               187   187     1.50x    36%     8%
bundler >0-20%           171   171     1.46x    31%     4%
bundler >20%             533   533     1.47x    33%     8%
smart money 0            285   285     1.50x    34%     9%
smart money 1-4          298   298     1.42x    31%     6%
smart money 5+           308   308     1.52x    34%     6%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
