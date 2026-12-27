# TrenchLab report

Updated: 2026-12-27 07:32 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           83651
passed SCOUT         188
  killed by SCORE    25
  killed by AUDIT    83
FINAL PASS           80

top kill reasons at first sighting (a pool can have several):
  too_young                    82316
  few_unique_buyers            79539
  liquidity_low                77769
  volume_below_liquidity       62511
  sells_dominate               24525
  wash_churn                   23661
  overheated                    9145
  missing                       2793
  too_old                        811
  coresight_call                  81

OUTCOMES (median price change from first sighting / first pass; 5369 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   80    -3.3%    -8.8%   -44.0%   -85.9%    57%
SCOUT PASS, killed later    108   +11.7%   +25.0%    -0.2%   -20.6%    56%
KILLED (tracked)           9354    +2.0%    -0.4%   -62.7%    -1.1%    26%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     270     +1.1%       -      13%
coresight_call                 80    -16.5%   +478.4%     5%
wash_churn                     67     +0.0%       -      18%
overheated                     24    -33.7%       -      29%
too_old                        20     -2.6%     +2.8%     5%
liquidity_low                  20     +0.0%    -69.7%    25%
volume_below_liquidity          8    +11.0%    -99.8%    50%
sells_dominate                  2    -48.6%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        92    -47.1%    -99.5%    63%
70-79      73    -20.9%    -75.9%    53%
60-69      15    -28.8%    -55.8%    40%
<60         8    -12.0%    -53.6%    50%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      762     +6.6%    -21.6%    -77.2%    35%
<15%      494     +3.4%     +0.5%     -1.0%    15%
15-30%      5     -0.6%    -18.8%     -3.5%    60%
30%+       15     +1.0%     -0.4%     -0.2%     0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      725     +1.3%     -5.5%    -47.2%    34%
<20%      491    +11.1%     +0.0%    -84.6%    19%
20%+       60    +34.9%     +1.1%       -       8%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%     1268     +4.2%     -3.9%    -53.4%    27%
20-40%      3   +149.9%   +201.9%       -      33%
40%+        5     +0.0%     +0.0%    +86.1%    20%
tokens analysed: 1033 | helius credits today: 2248/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   80    24%     -7.9%   -13.4%   -99.4%
   -6%     20%   80    24%     -8.2%   -14.1%   -99.4%
   -6%     30%   80    20%     -9.3%   -14.5%   -99.4%
  -10%     12%   80    26%     -6.6%   -15.5%   -99.4%
  -10%     20%   80    28%     -7.2%   -17.2%   -99.4%
  -10%     30%   80    22%     -8.9%   -17.8%   -99.4%
  -15%     12%   80    29%     -7.6%   -18.8%   -99.4%
  -15%     20%   80    30%     -9.3%   -20.3%   -99.4%
  -15%     30%   80    24%    -13.0%   -22.1%   -99.8%
  -25%     12%   80    30%    -10.1%   -14.2%   -99.4%
  -25%     20%   80    32%    -14.2%   -28.6%   -99.8%
  -25%     30%   80    26%    -20.1%   -30.2%   -99.8%
  best so far: stop -10%, trail from +12% -> avg -6.6% per trade over n=80
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J             K             L
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-18 14:50   12-18 14:50   12-20 09:30   12-20 09:30   12-20 09:40   12-22 13:00   12-22 13:00
equity                       $434.83       $370.89       $500.00       $315.80       $407.39       $384.37       $485.67       $471.17       $399.52       $485.51       $463.12       $372.64
return                        -13.0%        -25.8%         +0.0%        -36.8%        -18.5%        -23.1%         -2.9%         -5.8%        -20.1%         -2.9%         -7.4%        -25.5%
closed trades                     54            39             0            57            14           100             5            29            32            22            16            37
win rate                         24%           21%             -           19%            0%           26%           20%           24%           25%           23%           25%           24%
avg net / trade                -4.5%        -15.1%             -        -15.8%        -28.9%         -9.9%        -28.9%         -3.8%        -14.2%         -2.4%         -8.6%        -15.4%
expectancy $/trade            $-1.21        $-3.31             -        $-3.24        $-6.62        $-1.16        $-2.87        $-0.93        $-3.23        $-0.63        $-2.10        $-3.44
max drawdown                  -24.5%        -29.8%          0.0%        -39.3%        -19.6%        -25.3%         -4.2%         -7.1%        -23.8%         -7.9%         -7.9%        -26.8%
open now                           1             1             0             1             0             0             0             3             2             1             3             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $434.83 (-13.0%) | cash $413.09 | open 1 | max drawdown -24.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 54 | win 13/54 (24%) | avg net -4.5% | realized $-65.17 | expectancy $-1.21/trade
exits: stop 39, trail 15
  (n=54 < 100: noise, not evidence)
open:
  BUNKER       cost $21.74  now $21.74 (+0.0%)  held 0.0h
last trades:
  JellyStocks  $22.22 -> $17.17 (-22.7%)  stop  0.5h
  FlyTrader    $21.97 -> $28.51 (+29.8%)  trail  0.7h
  Freenet      $22.30 -> $19.97 (-10.4%)  stop  0.5h
  ARRAKEEN     $22.18 -> $15.45 (-30.3%)  stop  0.2h
  INFR         $21.85 -> $34.41 (+57.5%)  trail  0.5h
  ZAPP         $22.47 -> $14.01 (-37.7%)  stop  0.2h
  1SOL         $22.05 -> $18.35 (-16.8%)  stop  1.3h
  Hedwig       $21.86 -> $19.40 (-11.3%)  stop  0.3h
signals skipped by the sizer/risk rules: already_traded_token 327, daily_loss_limit 147, cooldown_after_loss 10, max_open_positions 2

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $370.89 (-25.8%) | cash $352.35 | open 1 | max drawdown -29.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 39 | win 8/39 (21%) | avg net -15.1% | realized $-129.11 | expectancy $-3.31/trade
exits: stop 30, trail 9
  (n=39 < 100: noise, not evidence)
open:
  BUNKER       cost $18.54  now $18.54 (+0.0%)  held 0.0h
last trades:
  JELLYT       $19.88 -> $22.09 (+11.1%)  trail  0.5h
  JESUS        $19.99 -> $16.48 (-17.6%)  stop  0.2h
  SANT         $19.82 -> $16.29 (-17.8%)  stop  0.2h
  TAPP         $19.64 -> $17.37 (-11.6%)  stop  0.2h
  PEPE++       $19.53 -> $16.04 (-17.9%)  stop  0.2h
  JellyStocks  $19.53 -> $12.61 (-35.4%)  stop  0.3h
  2027         $19.01 -> $11.96 (-37.1%)  stop  0.2h
  1SOL         $18.65 -> $16.48 (-11.6%)  stop  0.8h
signals skipped by the sizer/risk rules: setup_rejected:lp_not_locked 140, setup_rejected:few_buyers_now 91, setup_rejected:dumping_now 53, daily_loss_limit 53, setup_rejected:sellers_dominate_now 50, setup_rejected:top10_concentrated 36, setup_rejected:volume_dried_up 12, setup_rejected:b_fresh 10, setup_rejected:rc_danger:Symbol Mismatch 5, setup_rejected:b_bundled 4, cooldown_after_loss 3, setup_rejected:rc_danger:Creator history of rugged tokens 2, setup_rejected:unknown:lp_lock 1, already_traded_token 1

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
equity $315.80 (-36.8%) | cash $299.53 | open 1 | max drawdown -39.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 57 | win 11/57 (19%) | avg net -15.8% | realized $-184.71 | expectancy $-3.24/trade
exits: stop 43, trail 13, time 1
  (n=57 < 100: noise, not evidence)
open:
  QPUMP        cost $15.76  now $16.27 (+3.2%)  held 1.5h
last trades:
  S0NDER       $17.58 -> $20.91 (+19.0%)  trail  0.5h
  call         $17.74 -> $11.67 (-34.2%)  stop  0.3h
  JELLYT       $17.44 -> $12.56 (-28.0%)  stop  0.2h
  MrBeast      $17.20 -> $0.22 (-98.7%)  stop  0.3h
  CRM          $16.35 -> $13.57 (-17.0%)  stop  0.3h
  CC           $16.21 -> $12.55 (-22.6%)  stop  0.5h
  TOMMY        $16.03 -> $13.52 (-15.7%)  stop  0.5h
  Hedwig       $15.90 -> $13.18 (-17.1%)  stop  0.3h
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
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 100, cs_e:bundler_high 9, cs_e:top10_high 2, cs_e:unknown:lp_lock 1, cs_e:top10_concentrated 1, cs_e:lp_not_locked 1

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $384.37 (-23.1%) | cash $384.37 | open 0 | max drawdown -25.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 100 | win 26/100 (26%) | avg net -9.9% | realized $-115.63 | expectancy $-1.16/trade
exits: stop 72, trail 27, time 1
last trades:
  FRIED        $10.20 -> $5.16 (-49.4%)  stop  0.2h
  1SOL         $10.08 -> $3.30 (-67.2%)  stop  0.2h
  ZAPP         $9.91 -> $5.79 (-41.6%)  stop  0.3h
  $1T          $9.94 -> $5.52 (-44.5%)  stop  0.2h
  1SOL         $9.89 -> $14.63 (+48.0%)  trail  2.0h
  Rogalik      $9.81 -> $7.67 (-21.8%)  stop  0.2h
  BUNKER       $9.76 -> $6.38 (-34.6%)  stop  0.8h
  Hedwig       $9.76 -> $7.13 (-27.0%)  stop  0.7h
signals skipped by the sizer/risk rules: already_traded_token 934, cooldown_after_loss 29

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
signals skipped by the sizer/risk rules: cs_g:tier_2_excluded 49, cs_g:liquidity_too_low 26, cs_g:tier_3_excluded 8

================================================================
PAPER BOOK H: Mature survivor rotation (age >= 24h, liq >= $100k, fixed TP +35%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $471.17 (-5.8%) | cash $402.47 | open 3 | max drawdown -7.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 29 | win 7/29 (24%) | avg net -3.8% | realized $-27.08 | expectancy $-0.93/trade
exits: stop 14, time 11, tp 4
  (n=29 < 100: noise, not evidence)
open:
  Punch        cost $23.48  now $21.66 (-7.8%)  held 35.2h
  Pilly        cost $23.38  now $23.45 (+0.3%)  held 6.7h
  UGR          cost $23.59  now $23.59 (+0.0%)  held 0.0h
last trades:
  Imagine      $24.30 -> $20.31 (-16.4%)  stop  11.5h
  PINO         $24.24 -> $21.51 (-11.3%)  time  36.2h
  MEOWCIA      $23.70 -> $18.38 (-22.5%)  stop  0.2h
  baton        $24.39 -> $23.42 (-4.0%)  time  36.0h
  PIE          $23.68 -> $20.05 (-15.3%)  stop  1.2h
  three        $24.49 -> $26.30 (+7.4%)  time  36.0h
  $1           $23.52 -> $18.85 (-19.8%)  stop  2.2h
  GTFS         $23.46 -> $31.81 (+35.6%)  tp  15.3h
signals skipped by the sizer/risk rules: already_traded_token 1550, max_open_positions 20

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $399.52 (-20.1%) | cash $357.50 | open 2 | max drawdown -23.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 32 | win 8/32 (25%) | avg net -14.2% | realized $-103.24 | expectancy $-3.23/trade
exits: stop 16, time 12, tp 4
  (n=32 < 100: noise, not evidence)
open:
  OpiumBird    cost $19.53  now $22.05 (+12.9%)  held 9.5h
  UGR          cost $19.73  now $19.97 (+1.2%)  held 2.0h
last trades:
  CATE         $22.92 -> $22.47 (-2.0%)  time  24.2h
  DREGG        $22.89 -> $19.61 (-14.3%)  time  24.0h
  three        $21.40 -> $16.98 (-20.6%)  stop  16.4h
  USFF         $21.42 -> $4.77 (-77.7%)  stop  24.0h
  TAPP         $20.32 -> $15.31 (-24.7%)  stop  1.0h
  ARRAKEEN     $20.07 -> $11.48 (-42.8%)  stop  0.2h
  $1           $19.67 -> $15.60 (-20.7%)  stop  2.2h
  UGR          $19.64 -> $27.63 (+40.7%)  tp  12.3h
signals skipped by the sizer/risk rules: already_traded_token 1048, max_open_positions 48

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-20 09:40 UTC
================================================================
equity $485.51 (-2.9%) | cash $461.86 | open 1 | max drawdown -7.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 22 | win 5/22 (23%) | avg net -2.4% | realized $-13.83 | expectancy $-0.63/trade
exits: stop 12, time 6, tp 4
  (n=22 < 100: noise, not evidence)
open:
  Pilly        cost $24.31  now $23.65 (-2.7%)  held 5.7h
last trades:
  SI           $23.45 -> $18.73 (-20.1%)  stop  15.3h
  popferret    $23.36 -> $41.41 (+77.3%)  tp  4.3h
  crypto       $23.29 -> $23.17 (-0.5%)  time  36.0h
  Imagine      $24.34 -> $37.77 (+55.2%)  tp  5.2h
  MEOWCIA      $24.89 -> $19.30 (-22.4%)  stop  0.2h
  baton        $24.27 -> $23.31 (-4.0%)  time  36.0h
  Buttcoin     $24.25 -> $22.07 (-9.0%)  time  36.0h
  $1           $24.57 -> $19.40 (-21.0%)  stop  2.5h
signals skipped by the sizer/risk rules: already_traded_token 1313, max_open_positions 9

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $463.12 (-7.4%) | cash $396.82 | open 3 | max drawdown -7.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 16 | win 4/16 (25%) | avg net -8.6% | realized $-33.58 | expectancy $-2.10/trade
exits: stop 10, time 4, breakeven 1, trail 1
  (n=16 < 100: noise, not evidence)
open:
  Punch        cost $23.32  now $20.93 (-10.3%)  held 16.7h
  $1           cost $23.22  now $21.68 (-6.6%)  held 4.0h
  OpiumBird    cost $23.06  now $23.68 (+2.7%)  held 1.5h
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
equity $498.27 (-0.3%) | cash $499.70 | open 10 | funding $+8.60 | max drawdown -2.9%
ledger reconciles: YES
open:
  LONG  INIT       $50.00  entry 0.24626 -> 0.23528 (+5.42, fnd +7.651)
  LONG  SUPER      $50.00  entry 0.10138 -> 0.099922 (-0.18, fnd +0.535)
  LONG  GALA       $50.00  entry 0.000896 -> 0.000857 (-2.11, fnd +0.068)
  LONG  WLFI       $50.00  entry 0.006634 -> 0.006589 (-0.11, fnd +0.231)
  LONG  AERO       $50.00  entry 0.40448 -> 0.4057 (+0.15, fnd -0.000)
  SHORT LIT        $50.00  entry 2.433 -> 2.6263 (-3.95, fnd +0.024)
  SHORT ENA        $50.00  entry 0.12701 -> 0.12774 (-0.26, fnd +0.024)
  SHORT ZRO        $50.00  entry 0.62636 -> 0.61428 (+0.99, fnd +0.024)
  SHORT PUMP       $50.00  entry 0.003099 -> 0.003142 (-0.67, fnd +0.024)
  SHORT ZEC        $50.00  entry 798.06 -> 809.78 (-0.71, fnd +0.023)

================================================================
HYPERLIQUID PERPS BOOK N: Hyperliquid Regime Z-Score (short +2.5s; long -2.8s if BTC>EMA168)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-25 17:30 UTC
================================================================
equity $512.35 (+2.5%) | cash $499.70 | open 5 | funding $-7.80 | max drawdown -2.4%
ledger reconciles: YES
open:
  SHORT USELESS    $100.00  entry 0.12793 -> 0.12498 (+2.41, fnd +0.107)
  SHORT XMR        $99.69  entry 409.51 -> 389.81 (+4.74, fnd -0.060)
  SHORT TAO        $99.14  entry 176.93 -> 182.43 (-3.05, fnd +0.037)
  SHORT MOVE       $100.48  entry 0.004736 -> 0.004284 (+1.68, fnd -7.906)
  SHORT CHIP       $99.34  entry 0.021012 -> 0.019566 (+6.86, fnd +0.022)

CORESIGHT ARCHIVE (894 calls archived, 894 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             894   894     1.48x    33%     7%
tier 1                   181   181     1.50x    38%     8%
tier 2                   488   488     1.47x    30%     6%
tier 3                   167   167     1.34x    35%     8%
tier 5                    58    58     1.68x    40%     9%
bundler 0%               188   188     1.50x    37%     8%
bundler >0-20%           171   171     1.46x    31%     4%
bundler >20%             535   535     1.47x    33%     8%
smart money 0            288   288     1.50x    34%     9%
smart money 1-4          298   298     1.42x    31%     6%
smart money 5+           308   308     1.52x    34%     6%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
