# TrenchLab report

Updated: 2026-12-26 04:22 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           75134
passed SCOUT         164
  killed by SCORE    22
  killed by AUDIT    70
FINAL PASS           72

top kill reasons at first sighting (a pool can have several):
  too_young                    73923
  few_unique_buyers            71498
  liquidity_low                69754
  volume_below_liquidity       56045
  sells_dominate               22373
  wash_churn                   20859
  overheated                    8041
  missing                       2633
  too_old                        746
  coresight_call                  76

OUTCOMES (median price change from first sighting / first pass; 4856 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   72    -3.3%   -10.8%   -40.6%   -87.7%    57%
SCOUT PASS, killed later     92   +10.7%   +23.1%    -1.7%   -53.6%    58%
KILLED (tracked)           8282    +1.8%    -0.9%   -69.1%    -0.9%    27%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     236     -2.8%       -      14%
coresight_call                 75    -15.3%   +478.4%     5%
wash_churn                     57     +0.0%       -      18%
overheated                     23    -67.5%       -      30%
too_old                        19     -3.4%     +2.8%     5%
liquidity_low                  17     +0.0%    -69.7%    29%
volume_below_liquidity          7     +7.6%    -99.8%    57%
sells_dominate                  2    -48.6%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        82    -40.4%    -99.5%    62%
70-79      61    -28.6%    -82.2%    56%
60-69      14    -25.5%    -55.8%    36%
<60         7    -18.8%    -53.6%    57%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      678     +4.2%    -19.0%    -76.4%    35%
<15%      423     +3.7%     +0.2%     -0.1%    16%
15-30%      4    +13.5%     -9.7%     -3.5%    50%
30%+       14     +0.5%     -0.4%     -0.2%     0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      664     +1.0%     -3.9%    -41.6%    33%
<20%      408    +16.7%     -6.5%    -92.5%    21%
20%+       47    +20.2%     -3.7%       -       4%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%     1112     +3.7%     -4.0%    -45.6%    27%
20-40%      3   +149.9%   +201.9%       -      33%
40%+        4   +117.4%   +124.4%       -       0%
tokens analysed: 907 | helius credits today: 1806/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   72    24%     -7.9%   -13.8%   -99.4%
   -6%     20%   72    24%     -8.1%   -14.1%   -99.4%
   -6%     30%   72    19%     -9.3%   -14.5%   -99.4%
  -10%     12%   72    26%     -6.5%   -15.5%   -99.4%
  -10%     20%   72    28%     -7.1%   -16.6%   -99.4%
  -10%     30%   72    22%     -8.9%   -17.7%   -99.4%
  -15%     12%   72    29%     -7.5%   -18.8%   -99.4%
  -15%     20%   72    31%     -8.7%   -20.1%   -99.4%
  -15%     30%   72    24%    -12.8%   -21.7%   -99.8%
  -25%     12%   72    31%    -10.2%   -14.2%   -99.4%
  -25%     20%   72    33%    -14.2%   -28.4%   -99.8%
  -25%     30%   72    26%    -20.7%   -30.2%   -99.8%
  best so far: stop -10%, trail from +12% -> avg -6.5% per trade over n=72
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J             K             L
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-18 14:50   12-18 14:50   12-20 09:30   12-20 09:30   12-20 09:40   12-22 13:00   12-22 13:00
equity                       $439.42       $390.52       $500.00       $324.18       $418.85       $403.76       $484.66       $469.43       $430.57       $490.81       $469.81       $396.39
return                        -12.1%        -21.9%         +0.0%        -35.2%        -16.2%        -19.2%         -3.1%         -6.1%        -13.9%         -1.8%         -6.0%        -20.7%
closed trades                     47            35             0            54            11            87             4            27            27            20            13            30
win rate                         23%           23%             -           20%            0%           26%            0%           22%           26%           25%           31%           23%
avg net / trade                -4.8%        -13.9%             -        -15.6%        -31.8%         -9.1%        -38.8%         -4.6%        -12.2%         -1.1%         -6.8%        -15.0%
expectancy $/trade            $-1.29        $-3.13             -        $-3.26        $-7.38        $-1.11        $-3.83        $-1.14        $-2.85        $-0.32        $-1.69        $-3.45
max drawdown                  -24.1%        -26.0%          0.0%        -37.4%        -17.3%        -21.5%         -3.8%         -6.9%        -16.4%         -7.9%         -6.2%        -23.4%
open now                           0             2             0             0             0             0             0             1             1             1             3             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $439.42 (-12.1%) | cash $439.42 | open 0 | max drawdown -24.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 47 | win 11/47 (23%) | avg net -4.8% | realized $-60.58 | expectancy $-1.29/trade
exits: stop 34, trail 13
  (n=47 < 100: noise, not evidence)
last trades:
  JELLYT       $23.02 -> $18.82 (-18.2%)  stop  0.2h
  2099         $23.02 -> $20.28 (-11.9%)  stop  0.8h
  SANT         $22.67 -> $17.87 (-21.2%)  stop  0.3h
  JESUS        $22.43 -> $19.28 (-14.1%)  stop  0.2h
  TAPP         $22.27 -> $18.20 (-18.3%)  stop  0.5h
  GOAT         $22.33 -> $19.23 (-13.9%)  stop  0.2h
  PEPE++       $21.91 -> $28.14 (+28.4%)  trail  0.4h
  JellyStocks  $22.22 -> $17.17 (-22.7%)  stop  0.5h
signals skipped by the sizer/risk rules: already_traded_token 293, daily_loss_limit 147, cooldown_after_loss 9, max_open_positions 2

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $390.52 (-21.9%) | cash $351.46 | open 2 | max drawdown -26.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 35 | win 8/35 (23%) | avg net -13.9% | realized $-109.48 | expectancy $-3.13/trade
exits: stop 26, trail 9
  (n=35 < 100: noise, not evidence)
open:
  JellyStocks  cost $19.53  now $19.53 (+0.0%)  held 0.0h
  PEPE++       cost $19.53  now $19.53 (+0.0%)  held 0.0h
last trades:
  GPRO         $20.55 -> $16.78 (-18.4%)  stop  1.0h
  XMAS         $20.36 -> $7.89 (-61.2%)  stop  0.2h
  ZECT         $19.74 -> $17.75 (-10.1%)  stop  2.2h
  SI           $19.78 -> $24.63 (+24.5%)  trail  1.7h
  JELLYT       $19.88 -> $22.09 (+11.1%)  trail  0.5h
  JESUS        $19.99 -> $16.48 (-17.6%)  stop  0.2h
  SANT         $19.82 -> $16.29 (-17.8%)  stop  0.2h
  TAPP         $19.64 -> $17.37 (-11.6%)  stop  0.2h
signals skipped by the sizer/risk rules: setup_rejected:lp_not_locked 137, setup_rejected:few_buyers_now 67, setup_rejected:dumping_now 51, setup_rejected:sellers_dominate_now 49, daily_loss_limit 43, setup_rejected:top10_concentrated 32, setup_rejected:volume_dried_up 10, setup_rejected:b_fresh 10, setup_rejected:rc_danger:Symbol Mismatch 5, setup_rejected:b_bundled 4, cooldown_after_loss 3, setup_rejected:rc_danger:Creator history of rugged tokens 2, setup_rejected:unknown:lp_lock 1, already_traded_token 1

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
signals skipped by the sizer/risk rules: cs:liquidity_too_low 67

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
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 96, cs_e:bundler_high 9, cs_e:top10_high 2, cs_e:unknown:lp_lock 1, cs_e:top10_concentrated 1, cs_e:lp_not_locked 1

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $403.76 (-19.2%) | cash $403.76 | open 0 | max drawdown -21.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 87 | win 23/87 (26%) | avg net -9.1% | realized $-96.24 | expectancy $-1.11/trade
exits: stop 62, trail 24, time 1
  (n=87 < 100: noise, not evidence)
last trades:
  SANT         $10.43 -> $13.85 (+32.8%)  trail  4.7h
  Pumpmas      $10.46 -> $7.13 (-31.8%)  stop  0.2h
  wobbles      $10.38 -> $12.45 (+20.0%)  trail  0.7h
  TAPP         $10.38 -> $13.83 (+33.2%)  trail  2.0h
  GOAT         $10.52 -> $7.37 (-30.0%)  stop  0.5h
  PEPE++       $10.51 -> $7.45 (-29.1%)  stop  0.8h
  JellyStocks  $10.41 -> $6.60 (-36.6%)  stop  0.2h
  STARKT       $10.27 -> $3.38 (-67.1%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 853, cooldown_after_loss 25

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
signals skipped by the sizer/risk rules: cs_g:tier_2_excluded 45, cs_g:liquidity_too_low 25, cs_g:tier_3_excluded 7

================================================================
PAPER BOOK H: Mature survivor rotation (age >= 24h, liq >= $100k, fixed TP +35%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $469.43 (-6.1%) | cash $445.76 | open 1 | max drawdown -6.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 27 | win 6/27 (22%) | avg net -4.6% | realized $-30.76 | expectancy $-1.14/trade
exits: stop 13, time 11, tp 3
  (n=27 < 100: noise, not evidence)
open:
  Punch        cost $23.48  now $23.67 (+0.8%)  held 8.0h
last trades:
  CATE         $24.32 -> $23.73 (-2.4%)  time  36.0h
  KM           $24.74 -> $19.92 (-19.5%)  stop  1.7h
  Imagine      $24.30 -> $20.31 (-16.4%)  stop  11.5h
  PINO         $24.24 -> $21.51 (-11.3%)  time  36.2h
  MEOWCIA      $23.70 -> $18.38 (-22.5%)  stop  0.2h
  baton        $24.39 -> $23.42 (-4.0%)  time  36.0h
  PIE          $23.68 -> $20.05 (-15.3%)  stop  1.2h
  three        $24.49 -> $26.30 (+7.4%)  time  36.0h
signals skipped by the sizer/risk rules: already_traded_token 1470, max_open_positions 20

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $430.57 (-13.9%) | cash $401.67 | open 1 | max drawdown -16.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 27 | win 7/27 (26%) | avg net -12.2% | realized $-76.91 | expectancy $-2.85/trade
exits: stop 12, time 12, tp 3
  (n=27 < 100: noise, not evidence)
open:
  USFF         cost $21.42  now $28.90 (+34.9%)  held 21.7h
last trades:
  JOB          $23.77 -> $18.98 (-20.2%)  stop  8.7h
  GTFS         $22.76 -> $0.00 (-100.0%)  stop  1.8h
  JUNE         $21.76 -> $12.71 (-41.6%)  stop  0.3h
  Imagine      $22.85 -> $32.68 (+43.0%)  tp  5.8h
  Pilly        $21.67 -> $16.43 (-24.2%)  stop  3.2h
  CATE         $22.92 -> $22.47 (-2.0%)  time  24.2h
  DREGG        $22.89 -> $19.61 (-14.3%)  time  24.0h
  three        $21.40 -> $16.98 (-20.6%)  stop  16.4h
signals skipped by the sizer/risk rules: already_traded_token 947, max_open_positions 48

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-20 09:40 UTC
================================================================
equity $490.81 (-1.8%) | cash $469.27 | open 1 | max drawdown -7.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 20 | win 5/20 (25%) | avg net -1.1% | realized $-6.48 | expectancy $-0.32/trade
exits: stop 11, time 5, tp 4
  (n=20 < 100: noise, not evidence)
open:
  Buttcoin     cost $24.25  now $21.54 (-11.2%)  held 33.5h
last trades:
  mihao        $23.40 -> $18.64 (-20.3%)  stop  30.3h
  PINO         $23.17 -> $18.46 (-20.3%)  stop  22.0h
  SI           $23.45 -> $18.73 (-20.1%)  stop  15.3h
  popferret    $23.36 -> $41.41 (+77.3%)  tp  4.3h
  crypto       $23.29 -> $23.17 (-0.5%)  time  36.0h
  Imagine      $24.34 -> $37.77 (+55.2%)  tp  5.2h
  MEOWCIA      $24.89 -> $19.30 (-22.4%)  stop  0.2h
  baton        $24.27 -> $23.31 (-4.0%)  time  36.0h
signals skipped by the sizer/risk rules: already_traded_token 1241, max_open_positions 9

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $469.81 (-6.0%) | cash $405.55 | open 3 | max drawdown -6.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 13 | win 4/13 (31%) | avg net -6.8% | realized $-21.91 | expectancy $-1.69/trade
exits: stop 8, time 3, breakeven 1, trail 1
  (n=13 < 100: noise, not evidence)
open:
  baton        cost $24.57  now $20.23 (-17.7%)  held 27.9h
  fone         cost $24.38  now $21.59 (-11.4%)  held 26.7h
  PIE          cost $23.59  now $22.44 (-4.9%)  held 0.2h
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
equity $396.39 (-20.7%) | cash $396.39 | open 0 | max drawdown -23.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 30 | win 7/30 (23%) | avg net -15.0% | realized $-103.61 | expectancy $-3.45/trade
exits: stop 22, trail 8
  (n=30 < 100: noise, not evidence)
last trades:
  ONLYPUMP     $19.51 -> $17.65 (-9.5%)  trail  0.7h
  SI           $19.51 -> $41.41 (+112.3%)  trail  1.2h
  SANT         $20.51 -> $16.61 (-19.0%)  stop  0.2h
  2099         $20.51 -> $21.09 (+2.8%)  trail  0.7h
  JESUS        $20.35 -> $16.21 (-20.4%)  stop  0.2h
  Pumpmas      $20.14 -> $13.79 (-31.5%)  stop  0.2h
  TAPP         $19.82 -> $15.81 (-20.2%)  stop  0.2h
  wobbles      $19.62 -> $23.60 (+20.3%)  trail  0.7h
signals skipped by the sizer/risk rules: already_traded_token 198

================================================================
HYPERLIQUID PERPS BOOK M: Hyperliquid Funding Carry (5L/5S dollar-neutral, 48h rebal)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-25 17:30 UTC
================================================================
equity $498.50 (-0.3%) | cash $499.70 | open 10 | funding $+2.44 | max drawdown -1.9%
ledger reconciles: YES
open:
  LONG  INIT       $50.00  entry 0.24626 -> 0.25045 (+2.81, fnd +1.954)
  LONG  SUPER      $50.00  entry 0.10138 -> 0.09873 (-0.96, fnd +0.345)
  LONG  GALA       $50.00  entry 0.000896 -> 0.000882 (-0.75, fnd +0.029)
  LONG  WLFI       $50.00  entry 0.006634 -> 0.006534 (-0.68, fnd +0.071)
  LONG  AERO       $50.00  entry 0.40448 -> 0.4102 (+0.71, fnd +0.007)
  SHORT LIT        $50.00  entry 2.433 -> 2.57 (-2.81, fnd +0.007)
  SHORT ENA        $50.00  entry 0.12701 -> 0.12723 (-0.08, fnd +0.007)
  SHORT ZRO        $50.00  entry 0.62636 -> 0.62049 (+0.48, fnd +0.007)
  SHORT PUMP       $50.00  entry 0.003099 -> 0.003114 (-0.24, fnd +0.007)
  SHORT ZEC        $50.00  entry 798.06 -> 792.96 (+0.33, fnd +0.007)

================================================================
HYPERLIQUID PERPS BOOK N: Hyperliquid Regime Z-Score (short +2.5s; long -2.8s if BTC>EMA168)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-25 17:30 UTC
================================================================
equity $503.01 (+0.6%) | cash $499.82 | open 3 | funding $+0.01 | max drawdown -1.1%
ledger reconciles: YES
open:
  SHORT USELESS    $100.00  entry 0.12793 -> 0.12942 (-1.14, fnd +0.023)
  SHORT XMR        $99.69  entry 409.51 -> 404.21 (+1.27, fnd -0.019)
  SHORT TAO        $99.14  entry 176.93 -> 171.48 (+3.06, fnd +0.003)

CORESIGHT ARCHIVE (885 calls archived, 885 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             885   885     1.48x    33%     7%
tier 1                   180   180     1.50x    37%     8%
tier 2                   484   484     1.47x    30%     6%
tier 3                   164   164     1.33x    34%     9%
tier 5                    57    57     1.68x    40%     9%
bundler 0%               187   187     1.50x    36%     8%
bundler >0-20%           169   169     1.46x    31%     4%
bundler >20%             529   529     1.47x    32%     8%
smart money 0            285   285     1.50x    34%     9%
smart money 1-4          293   293     1.42x    31%     6%
smart money 5+           307   307     1.52x    34%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
