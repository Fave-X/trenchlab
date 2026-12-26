# TrenchLab report

Updated: 2026-12-26 17:12 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           79110
passed SCOUT         173
  killed by SCORE    22
  killed by AUDIT    75
FINAL PASS           76

top kill reasons at first sighting (a pool can have several):
  too_young                    77852
  few_unique_buyers            75232
  liquidity_low                73489
  volume_below_liquidity       59010
  sells_dominate               23331
  wash_churn                   22181
  overheated                    8577
  missing                       2695
  too_old                        770
  coresight_call                  78

OUTCOMES (median price change from first sighting / first pass; 5106 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   76    -3.2%    -9.4%   -44.0%   -87.7%    57%
SCOUT PASS, killed later     97   +11.1%   +25.0%    -1.7%   -20.6%    58%
KILLED (tracked)           8814    +2.0%    -0.6%   -65.0%    -1.1%    26%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     257     +1.0%       -      13%
coresight_call                 77    -15.3%   +478.4%     5%
wash_churn                     60     +0.0%       -      17%
overheated                     23    -67.5%       -      30%
too_old                        20     -2.6%     +2.8%     5%
liquidity_low                  17     +0.0%    -69.7%    29%
volume_below_liquidity          8     +7.6%    -99.8%    50%
sells_dominate                  2    -48.6%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        85    -43.7%    -99.5%    65%
70-79      67    -36.7%    -78.5%    52%
60-69      14    -25.5%    -55.8%    36%
<60         7    -18.8%    -53.6%    57%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      713     +7.1%    -21.7%    -76.8%    35%
<15%      467     +3.2%     +0.4%     -0.1%    15%
15-30%      4    +13.5%     -9.7%     -3.5%    50%
30%+       15     +1.0%     -0.4%     -0.2%     0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      695     +1.2%     -4.7%    -45.6%    34%
<20%      454    +15.7%     -0.1%    -84.6%    19%
20%+       50    +22.8%     -3.7%       -       4%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%     1192     +4.2%     -4.0%    -48.3%    27%
20-40%      3   +149.9%   +201.9%       -      33%
40%+        4   +117.4%   +124.4%    +86.1%     0%
tokens analysed: 976 | helius credits today: 6973/25000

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
equity                       $449.46       $373.06       $500.00       $322.09       $416.16       $408.13       $484.66       $468.72       $392.84       $491.34       $464.98       $391.47
return                        -10.1%        -25.4%         +0.0%        -35.6%        -16.8%        -18.4%         -3.1%         -6.3%        -21.4%         -1.7%         -7.0%        -21.7%
closed trades                     51            38             0            54            11            92             4            27            30            21            16            35
win rate                         25%           21%             -           20%            0%           27%            0%           22%           23%           24%           25%           26%
avg net / trade                -3.5%        -15.2%             -        -15.6%        -31.8%         -8.2%        -38.8%         -4.6%        -15.8%         -1.5%         -8.6%        -13.5%
expectancy $/trade            $-0.99        $-3.34             -        $-3.26        $-7.38        $-1.00        $-3.83        $-1.14        $-3.57        $-0.41        $-2.10        $-3.10
max drawdown                  -24.1%        -29.4%          0.0%        -37.8%        -17.9%        -22.3%         -3.8%         -6.9%        -22.9%         -7.9%         -7.3%        -23.4%
open now                           0             0             0             1             1             0             0             2             0             0             1             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $449.46 (-10.1%) | cash $449.46 | open 0 | max drawdown -24.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 51 | win 13/51 (25%) | avg net -3.5% | realized $-50.54 | expectancy $-0.99/trade
exits: stop 36, trail 15
  (n=51 < 100: noise, not evidence)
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
signals skipped by the sizer/risk rules: setup_rejected:lp_not_locked 137, setup_rejected:few_buyers_now 67, setup_rejected:dumping_now 51, setup_rejected:sellers_dominate_now 49, daily_loss_limit 43, setup_rejected:top10_concentrated 36, setup_rejected:volume_dried_up 12, setup_rejected:b_fresh 10, setup_rejected:rc_danger:Symbol Mismatch 5, setup_rejected:b_bundled 4, cooldown_after_loss 3, setup_rejected:rc_danger:Creator history of rugged tokens 2, setup_rejected:unknown:lp_lock 1, already_traded_token 1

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
equity $322.09 (-35.6%) | cash $307.97 | open 1 | max drawdown -37.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 54 | win 11/54 (20%) | avg net -15.6% | realized $-175.82 | expectancy $-3.26/trade
exits: stop 40, trail 13, time 1
  (n=54 < 100: noise, not evidence)
open:
  CC           cost $16.21  now $14.12 (-12.9%)  held 0.2h
last trades:
  MERS         $17.20 -> $21.34 (+24.1%)  trail  1.8h
  Qora         $17.41 -> $14.21 (-18.4%)  stop  0.3h
  RUDOLPH      $17.25 -> $23.84 (+38.2%)  trail  0.7h
  S0NDER       $17.58 -> $20.91 (+19.0%)  trail  0.5h
  call         $17.74 -> $11.67 (-34.2%)  stop  0.3h
  JELLYT       $17.44 -> $12.56 (-28.0%)  stop  0.2h
  MrBeast      $17.20 -> $0.22 (-98.7%)  stop  0.3h
  CRM          $16.35 -> $13.57 (-17.0%)  stop  0.3h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 69

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $416.16 (-16.8%) | cash $397.91 | open 1 | max drawdown -17.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 11 | win 0/11 (0%) | avg net -31.8% | realized $-81.15 | expectancy $-7.38/trade
exits: stop 10, trail 1
  (n=11 < 100: noise, not evidence)
open:
  CC           cost $20.94  now $18.25 (-12.9%)  held 0.2h
last trades:
  KING         $24.53 -> $14.25 (-41.9%)  stop  0.8h
  REINAI       $24.01 -> $0.90 (-96.3%)  stop  0.2h
  Pablito      $22.86 -> $15.85 (-30.7%)  stop  0.8h
  MIRIN        $22.51 -> $18.55 (-17.6%)  stop  0.3h
  MIMIC        $22.31 -> $15.82 (-29.1%)  stop  0.2h
  FIESTA       $21.98 -> $14.45 (-34.3%)  stop  0.2h
  call         $21.61 -> $14.23 (-34.2%)  stop  0.3h
  JELLYT       $21.24 -> $15.31 (-27.9%)  stop  0.2h
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 98, cs_e:bundler_high 9, cs_e:top10_high 2, cs_e:unknown:lp_lock 1, cs_e:top10_concentrated 1, cs_e:lp_not_locked 1

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $408.13 (-18.4%) | cash $408.13 | open 0 | max drawdown -22.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 92 | win 25/92 (27%) | avg net -8.2% | realized $-91.87 | expectancy $-1.00/trade
exits: stop 65, trail 26, time 1
  (n=92 < 100: noise, not evidence)
last trades:
  PEPE++       $10.51 -> $7.45 (-29.1%)  stop  0.8h
  JellyStocks  $10.41 -> $6.60 (-36.6%)  stop  0.2h
  STARKT       $10.27 -> $3.38 (-67.1%)  stop  0.2h
  ARRAKEEN     $10.09 -> $15.55 (+54.1%)  trail  0.3h
  FlyTrader    $10.23 -> $7.21 (-29.5%)  stop  0.5h
  2027         $10.16 -> $6.69 (-34.2%)  stop  0.2h
  Freenet      $10.16 -> $7.26 (-28.5%)  stop  1.2h
  INFR         $10.03 -> $18.33 (+82.8%)  trail  1.0h
signals skipped by the sizer/risk rules: already_traded_token 890, cooldown_after_loss 25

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
signals skipped by the sizer/risk rules: cs_g:tier_2_excluded 47, cs_g:liquidity_too_low 25, cs_g:tier_3_excluded 8

================================================================
PAPER BOOK H: Mature survivor rotation (age >= 24h, liq >= $100k, fixed TP +35%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $468.72 (-6.3%) | cash $422.30 | open 2 | max drawdown -6.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 27 | win 6/27 (22%) | avg net -4.6% | realized $-30.76 | expectancy $-1.14/trade
exits: stop 13, time 11, tp 3
  (n=27 < 100: noise, not evidence)
open:
  Punch        cost $23.48  now $22.65 (-3.5%)  held 20.9h
  GTFS         cost $23.46  now $23.77 (+1.3%)  held 1.9h
last trades:
  CATE         $24.32 -> $23.73 (-2.4%)  time  36.0h
  KM           $24.74 -> $19.92 (-19.5%)  stop  1.7h
  Imagine      $24.30 -> $20.31 (-16.4%)  stop  11.5h
  PINO         $24.24 -> $21.51 (-11.3%)  time  36.2h
  MEOWCIA      $23.70 -> $18.38 (-22.5%)  stop  0.2h
  baton        $24.39 -> $23.42 (-4.0%)  time  36.0h
  PIE          $23.68 -> $20.05 (-15.3%)  stop  1.2h
  three        $24.49 -> $26.30 (+7.4%)  time  36.0h
signals skipped by the sizer/risk rules: already_traded_token 1506, max_open_positions 20

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $392.84 (-21.4%) | cash $392.84 | open 0 | max drawdown -22.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 30 | win 7/30 (23%) | avg net -15.8% | realized $-107.16 | expectancy $-3.57/trade
exits: stop 15, time 12, tp 3
  (n=30 < 100: noise, not evidence)
last trades:
  Imagine      $22.85 -> $32.68 (+43.0%)  tp  5.8h
  Pilly        $21.67 -> $16.43 (-24.2%)  stop  3.2h
  CATE         $22.92 -> $22.47 (-2.0%)  time  24.2h
  DREGG        $22.89 -> $19.61 (-14.3%)  time  24.0h
  three        $21.40 -> $16.98 (-20.6%)  stop  16.4h
  USFF         $21.42 -> $4.77 (-77.7%)  stop  24.0h
  TAPP         $20.32 -> $15.31 (-24.7%)  stop  1.0h
  ARRAKEEN     $20.07 -> $11.48 (-42.8%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 977, max_open_positions 48

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-20 09:40 UTC
================================================================
equity $491.34 (-1.7%) | cash $491.34 | open 0 | max drawdown -7.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 21 | win 5/21 (24%) | avg net -1.5% | realized $-8.66 | expectancy $-0.41/trade
exits: stop 11, time 6, tp 4
  (n=21 < 100: noise, not evidence)
last trades:
  PINO         $23.17 -> $18.46 (-20.3%)  stop  22.0h
  SI           $23.45 -> $18.73 (-20.1%)  stop  15.3h
  popferret    $23.36 -> $41.41 (+77.3%)  tp  4.3h
  crypto       $23.29 -> $23.17 (-0.5%)  time  36.0h
  Imagine      $24.34 -> $37.77 (+55.2%)  tp  5.2h
  MEOWCIA      $24.89 -> $19.30 (-22.4%)  stop  0.2h
  baton        $24.27 -> $23.31 (-4.0%)  time  36.0h
  Buttcoin     $24.25 -> $22.07 (-9.0%)  time  36.0h
signals skipped by the sizer/risk rules: already_traded_token 1261, max_open_positions 9

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $464.98 (-7.0%) | cash $443.10 | open 1 | max drawdown -7.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 16 | win 4/16 (25%) | avg net -8.6% | realized $-33.58 | expectancy $-2.10/trade
exits: stop 10, time 4, breakeven 1, trail 1
  (n=16 < 100: noise, not evidence)
open:
  Punch        cost $23.32  now $21.88 (-6.2%)  held 2.4h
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
equity $391.47 (-21.7%) | cash $391.47 | open 0 | max drawdown -23.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 35 | win 9/35 (26%) | avg net -13.5% | realized $-108.53 | expectancy $-3.10/trade
exits: stop 25, trail 10
  (n=35 < 100: noise, not evidence)
last trades:
  Pumpmas      $20.14 -> $13.79 (-31.5%)  stop  0.2h
  TAPP         $19.82 -> $15.81 (-20.2%)  stop  0.2h
  wobbles      $19.62 -> $23.60 (+20.3%)  trail  0.7h
  ARRAKEEN     $19.82 -> $30.65 (+54.6%)  trail  0.3h
  FlyTrader    $20.36 -> $17.10 (-16.0%)  stop  0.3h
  2027         $20.20 -> $13.37 (-33.8%)  stop  0.2h
  Freenet      $20.20 -> $14.51 (-28.2%)  stop  1.2h
  INFR         $19.71 -> $19.74 (+0.2%)  trail  0.3h
signals skipped by the sizer/risk rules: already_traded_token 231

================================================================
HYPERLIQUID PERPS BOOK M: Hyperliquid Funding Carry (5L/5S dollar-neutral, 48h rebal)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-25 17:30 UTC
================================================================
equity $496.59 (-0.7%) | cash $499.70 | open 10 | funding $+4.87 | max drawdown -2.9%
ledger reconciles: YES
open:
  LONG  INIT       $50.00  entry 0.24626 -> 0.22693 (+0.14, fnd +4.069)
  LONG  SUPER      $50.00  entry 0.10138 -> 0.10267 (+1.13, fnd +0.494)
  LONG  GALA       $50.00  entry 0.000896 -> 0.000859 (-2.00, fnd +0.062)
  LONG  WLFI       $50.00  entry 0.006634 -> 0.006549 (-0.48, fnd +0.165)
  LONG  AERO       $50.00  entry 0.40448 -> 0.41051 (+0.75, fnd +0.004)
  SHORT LIT        $50.00  entry 2.433 -> 2.5784 (-2.97, fnd +0.015)
  SHORT ENA        $50.00  entry 0.12701 -> 0.12847 (-0.56, fnd +0.015)
  SHORT ZRO        $50.00  entry 0.62636 -> 0.62035 (+0.49, fnd +0.015)
  SHORT PUMP       $50.00  entry 0.003099 -> 0.00305 (+0.81, fnd +0.015)
  SHORT ZEC        $50.00  entry 798.06 -> 805.04 (-0.42, fnd +0.015)

================================================================
HYPERLIQUID PERPS BOOK N: Hyperliquid Regime Z-Score (short +2.5s; long -2.8s if BTC>EMA168)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-25 17:30 UTC
================================================================
equity $507.34 (+1.5%) | cash $499.70 | open 5 | funding $-4.96 | max drawdown -1.9%
ledger reconciles: YES
open:
  SHORT USELESS    $100.00  entry 0.12793 -> 0.12457 (+2.69, fnd +0.059)
  SHORT XMR        $99.69  entry 409.51 -> 395.85 (+3.31, fnd -0.019)
  SHORT TAO        $99.14  entry 176.93 -> 177.72 (-0.42, fnd +0.019)
  SHORT MOVE       $100.48  entry 0.004736 -> 0.004688 (-4.01, fnd -5.027)
  SHORT CHIP       $99.34  entry 0.021012 -> 0.019726 (+6.08, fnd +0.004)

CORESIGHT ARCHIVE (890 calls archived, 888 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             890   888     1.48x    33%     7%
tier 1                   180   180     1.50x    37%     8%
tier 2                   486   485     1.47x    30%     6%
tier 3                   167   166     1.33x    34%     8%
tier 5                    57    57     1.68x    40%     9%
bundler 0%               187   187     1.50x    36%     8%
bundler >0-20%           170   169     1.46x    31%     4%
bundler >20%             533   532     1.47x    33%     8%
smart money 0            285   285     1.50x    34%     9%
smart money 1-4          297   296     1.42x    31%     6%
smart money 5+           308   307     1.52x    34%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
