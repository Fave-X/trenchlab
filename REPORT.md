# TrenchLab report

Updated: 2026-12-26 15:26 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           78600
passed SCOUT         172
  killed by SCORE    22
  killed by AUDIT    75
FINAL PASS           75

top kill reasons at first sighting (a pool can have several):
  too_young                    77347
  few_unique_buyers            74749
  liquidity_low                73016
  volume_below_liquidity       58601
  sells_dominate               23214
  wash_churn                   22053
  overheated                    8496
  missing                       2681
  too_old                        767
  coresight_call                  78

OUTCOMES (median price change from first sighting / first pass; 5068 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   75    -3.3%    -9.4%   -40.8%   -87.7%    57%
SCOUT PASS, killed later     97   +11.1%   +25.0%    -0.4%   -20.6%    58%
KILLED (tracked)           8742    +2.0%    -0.6%   -65.3%    -1.0%    26%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     256     +1.0%       -      13%
coresight_call                 77    -15.3%   +478.4%     5%
wash_churn                     60     +0.0%       -      17%
overheated                     23    -67.5%       -      30%
too_old                        20     -2.6%     +2.8%     5%
liquidity_low                  17     +0.0%    -69.7%    29%
volume_below_liquidity          7     +7.6%    -99.8%    57%
sells_dominate                  2    -48.6%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        85    -43.7%    -99.5%    65%
70-79      66    -21.3%    -78.5%    53%
60-69      14    -25.5%    -55.8%    36%
<60         7    -18.8%    -53.6%    57%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      708     +7.2%    -21.3%    -76.8%    36%
<15%      465     +3.2%     +0.4%     +1.7%    15%
15-30%      4    +13.5%     -9.7%     -3.5%    50%
30%+       15     +1.0%     -0.4%     -0.2%     0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      692     +1.2%     -4.2%    -45.6%    34%
<20%      451    +15.7%     +0.0%    -76.7%    19%
20%+       49    +22.8%     -3.7%       -       4%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%     1185     +4.3%     -4.0%    -47.8%    27%
20-40%      3   +149.9%   +201.9%       -      33%
40%+        4   +117.4%   +124.4%    +86.1%     0%
tokens analysed: 969 | helius credits today: 6449/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   75    24%     -7.8%   -13.6%   -99.4%
   -6%     20%   75    24%     -8.0%   -14.0%   -99.4%
   -6%     30%   75    20%     -9.2%   -14.5%   -99.4%
  -10%     12%   75    27%     -6.4%   -15.3%   -99.4%
  -10%     20%   75    28%     -6.9%   -16.4%   -99.4%
  -10%     30%   75    23%     -8.6%   -17.7%   -99.4%
  -15%     12%   75    29%     -7.3%   -18.7%   -99.4%
  -15%     20%   75    31%     -8.5%   -20.0%   -99.4%
  -15%     30%   75    24%    -12.4%   -21.5%   -99.8%
  -25%     12%   75    31%     -9.9%   -14.0%   -99.4%
  -25%     20%   75    33%    -13.7%   -28.4%   -99.8%
  -25%     30%   75    27%    -19.9%   -30.1%   -99.8%
  best so far: stop -10%, trail from +12% -> avg -6.4% per trade over n=75
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J             K             L
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-18 14:50   12-18 14:50   12-20 09:30   12-20 09:30   12-20 09:40   12-22 13:00   12-22 13:00
equity                       $436.90       $380.11       $500.00       $324.18       $418.85       $401.40       $484.66       $468.72       $401.43       $491.34       $465.81       $394.56
return                        -12.6%        -24.0%         +0.0%        -35.2%        -16.2%        -19.7%         -3.1%         -6.3%        -19.7%         -1.7%         -6.8%        -21.1%
closed trades                     50            37             0            54            11            90             4            27            29            21            16            33
win rate                         24%           22%             -           20%            0%           27%            0%           22%           24%           24%           25%           24%
avg net / trade                -4.7%        -14.6%             -        -15.6%        -31.8%         -8.9%        -38.8%         -4.6%        -14.8%         -1.5%         -8.6%        -13.4%
expectancy $/trade            $-1.26        $-3.24             -        $-3.26        $-7.38        $-1.08        $-3.83        $-1.14        $-3.40        $-0.41        $-2.10        $-3.12
max drawdown                  -24.1%        -28.0%          0.0%        -37.4%        -17.3%        -22.0%         -3.8%         -6.9%        -21.2%         -7.9%         -7.3%        -23.4%
open now                           0             0             0             0             0             1             0             2             0             0             1             1
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $436.90 (-12.6%) | cash $436.90 | open 0 | max drawdown -24.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 50 | win 12/50 (24%) | avg net -4.7% | realized $-63.10 | expectancy $-1.26/trade
exits: stop 36, trail 14
  (n=50 < 100: noise, not evidence)
last trades:
  JESUS        $22.43 -> $19.28 (-14.1%)  stop  0.2h
  TAPP         $22.27 -> $18.20 (-18.3%)  stop  0.5h
  GOAT         $22.33 -> $19.23 (-13.9%)  stop  0.2h
  PEPE++       $21.91 -> $28.14 (+28.4%)  trail  0.4h
  JellyStocks  $22.22 -> $17.17 (-22.7%)  stop  0.5h
  FlyTrader    $21.97 -> $28.51 (+29.8%)  trail  0.7h
  Freenet      $22.30 -> $19.97 (-10.4%)  stop  0.5h
  ARRAKEEN     $22.18 -> $15.45 (-30.3%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 318, daily_loss_limit 147, cooldown_after_loss 9, max_open_positions 2

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $380.11 (-24.0%) | cash $380.11 | open 0 | max drawdown -28.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 37 | win 8/37 (22%) | avg net -14.6% | realized $-119.89 | expectancy $-3.24/trade
exits: stop 28, trail 9
  (n=37 < 100: noise, not evidence)
last trades:
  ZECT         $19.74 -> $17.75 (-10.1%)  stop  2.2h
  SI           $19.78 -> $24.63 (+24.5%)  trail  1.7h
  JELLYT       $19.88 -> $22.09 (+11.1%)  trail  0.5h
  JESUS        $19.99 -> $16.48 (-17.6%)  stop  0.2h
  SANT         $19.82 -> $16.29 (-17.8%)  stop  0.2h
  TAPP         $19.64 -> $17.37 (-11.6%)  stop  0.2h
  PEPE++       $19.53 -> $16.04 (-17.9%)  stop  0.2h
  JellyStocks  $19.53 -> $12.61 (-35.4%)  stop  0.3h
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
equity $324.18 (-35.2%) | cash $324.18 | open 0 | max drawdown -37.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 54 | win 11/54 (20%) | avg net -15.6% | realized $-175.82 | expectancy $-3.26/trade
exits: stop 40, trail 13, time 1
  (n=54 < 100: noise, not evidence)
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
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 98, cs_e:bundler_high 9, cs_e:top10_high 2, cs_e:unknown:lp_lock 1, cs_e:top10_concentrated 1, cs_e:lp_not_locked 1

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $401.40 (-19.7%) | cash $392.57 | open 1 | max drawdown -22.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 90 | win 24/90 (27%) | avg net -8.9% | realized $-97.27 | expectancy $-1.08/trade
exits: stop 64, trail 25, time 1
  (n=90 < 100: noise, not evidence)
open:
  Freenet      cost $10.16  now $8.83 (-13.1%)  held 0.9h
last trades:
  TAPP         $10.38 -> $13.83 (+33.2%)  trail  2.0h
  GOAT         $10.52 -> $7.37 (-30.0%)  stop  0.5h
  PEPE++       $10.51 -> $7.45 (-29.1%)  stop  0.8h
  JellyStocks  $10.41 -> $6.60 (-36.6%)  stop  0.2h
  STARKT       $10.27 -> $3.38 (-67.1%)  stop  0.2h
  ARRAKEEN     $10.09 -> $15.55 (+54.1%)  trail  0.3h
  FlyTrader    $10.23 -> $7.21 (-29.5%)  stop  0.5h
  2027         $10.16 -> $6.69 (-34.2%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 878, cooldown_after_loss 25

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
signals skipped by the sizer/risk rules: cs_g:tier_2_excluded 46, cs_g:liquidity_too_low 25, cs_g:tier_3_excluded 8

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
  Punch        cost $23.48  now $23.50 (+0.1%)  held 19.1h
  GTFS         cost $23.46  now $22.91 (-2.3%)  held 0.1h
last trades:
  CATE         $24.32 -> $23.73 (-2.4%)  time  36.0h
  KM           $24.74 -> $19.92 (-19.5%)  stop  1.7h
  Imagine      $24.30 -> $20.31 (-16.4%)  stop  11.5h
  PINO         $24.24 -> $21.51 (-11.3%)  time  36.2h
  MEOWCIA      $23.70 -> $18.38 (-22.5%)  stop  0.2h
  baton        $24.39 -> $23.42 (-4.0%)  time  36.0h
  PIE          $23.68 -> $20.05 (-15.3%)  stop  1.2h
  three        $24.49 -> $26.30 (+7.4%)  time  36.0h
signals skipped by the sizer/risk rules: already_traded_token 1500, max_open_positions 20

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $401.43 (-19.7%) | cash $401.43 | open 0 | max drawdown -21.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 29 | win 7/29 (24%) | avg net -14.8% | realized $-98.57 | expectancy $-3.40/trade
exits: stop 14, time 12, tp 3
  (n=29 < 100: noise, not evidence)
last trades:
  JUNE         $21.76 -> $12.71 (-41.6%)  stop  0.3h
  Imagine      $22.85 -> $32.68 (+43.0%)  tp  5.8h
  Pilly        $21.67 -> $16.43 (-24.2%)  stop  3.2h
  CATE         $22.92 -> $22.47 (-2.0%)  time  24.2h
  DREGG        $22.89 -> $19.61 (-14.3%)  time  24.0h
  three        $21.40 -> $16.98 (-20.6%)  stop  16.4h
  USFF         $21.42 -> $4.77 (-77.7%)  stop  24.0h
  TAPP         $20.32 -> $15.31 (-24.7%)  stop  1.0h
signals skipped by the sizer/risk rules: already_traded_token 975, max_open_positions 48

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
signals skipped by the sizer/risk rules: already_traded_token 1256, max_open_positions 9

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $465.81 (-6.8%) | cash $443.10 | open 1 | max drawdown -7.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 16 | win 4/16 (25%) | avg net -8.6% | realized $-33.58 | expectancy $-2.10/trade
exits: stop 10, time 4, breakeven 1, trail 1
  (n=16 < 100: noise, not evidence)
open:
  Punch        cost $23.32  now $22.71 (-2.6%)  held 0.6h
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
equity $394.56 (-21.1%) | cash $376.93 | open 1 | max drawdown -23.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 33 | win 8/33 (24%) | avg net -13.4% | realized $-102.87 | expectancy $-3.12/trade
exits: stop 24, trail 9
  (n=33 < 100: noise, not evidence)
open:
  Freenet      cost $20.20  now $17.63 (-12.7%)  held 0.9h
last trades:
  2099         $20.51 -> $21.09 (+2.8%)  trail  0.7h
  JESUS        $20.35 -> $16.21 (-20.4%)  stop  0.2h
  Pumpmas      $20.14 -> $13.79 (-31.5%)  stop  0.2h
  TAPP         $19.82 -> $15.81 (-20.2%)  stop  0.2h
  wobbles      $19.62 -> $23.60 (+20.3%)  trail  0.7h
  ARRAKEEN     $19.82 -> $30.65 (+54.6%)  trail  0.3h
  FlyTrader    $20.36 -> $17.10 (-16.0%)  stop  0.3h
  2027         $20.20 -> $13.37 (-33.8%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 219

================================================================
HYPERLIQUID PERPS BOOK M: Hyperliquid Funding Carry (5L/5S dollar-neutral, 48h rebal)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-25 17:30 UTC
================================================================
equity $491.43 (-1.7%) | cash $499.70 | open 10 | funding $+4.63 | max drawdown -2.0%
ledger reconciles: YES
open:
  LONG  INIT       $50.00  entry 0.24626 -> 0.21783 (-1.92, fnd +3.854)
  LONG  SUPER      $50.00  entry 0.10138 -> 0.10133 (+0.46, fnd +0.488)
  LONG  GALA       $50.00  entry 0.000896 -> 0.000861 (-1.89, fnd +0.063)
  LONG  WLFI       $50.00  entry 0.006634 -> 0.006531 (-0.62, fnd +0.157)
  LONG  AERO       $50.00  entry 0.40448 -> 0.40969 (+0.65, fnd +0.004)
  SHORT LIT        $50.00  entry 2.433 -> 2.5942 (-3.30, fnd +0.014)
  SHORT ENA        $50.00  entry 0.12701 -> 0.12989 (-1.12, fnd +0.014)
  SHORT ZRO        $50.00  entry 0.62636 -> 0.62842 (-0.15, fnd +0.014)
  SHORT PUMP       $50.00  entry 0.003099 -> 0.003083 (+0.27, fnd +0.014)
  SHORT ZEC        $50.00  entry 798.06 -> 808.8 (-0.66, fnd +0.014)

================================================================
HYPERLIQUID PERPS BOOK N: Hyperliquid Regime Z-Score (short +2.5s; long -2.8s if BTC>EMA168)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-25 17:30 UTC
================================================================
equity $507.26 (+1.5%) | cash $499.70 | open 5 | funding $-4.17 | max drawdown -1.9%
ledger reconciles: YES
open:
  SHORT USELESS    $100.00  entry 0.12793 -> 0.12401 (+3.11, fnd +0.050)
  SHORT XMR        $99.69  entry 409.51 -> 393.07 (+3.99, fnd -0.015)
  SHORT TAO        $99.14  entry 176.93 -> 178.74 (-1.00, fnd +0.017)
  SHORT MOVE       $100.48  entry 0.004736 -> 0.004727 (-4.03, fnd -4.221)
  SHORT CHIP       $99.34  entry 0.021012 -> 0.019852 (+5.49, fnd +0.002)

CORESIGHT ARCHIVE (888 calls archived, 887 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             888   887     1.48x    33%     7%
tier 1                   180   180     1.50x    37%     8%
tier 2                   485   485     1.47x    30%     6%
tier 3                   166   165     1.34x    34%     8%
tier 5                    57    57     1.68x    40%     9%
bundler 0%               187   187     1.50x    36%     8%
bundler >0-20%           169   169     1.46x    31%     4%
bundler >20%             532   531     1.47x    32%     8%
smart money 0            285   285     1.50x    34%     9%
smart money 1-4          296   295     1.42x    31%     6%
smart money 5+           307   307     1.52x    34%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
