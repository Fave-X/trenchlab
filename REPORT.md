# TrenchLab report

Updated: 2026-12-27 06:52 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           83448
passed SCOUT         186
  killed by SCORE    25
  killed by AUDIT    82
FINAL PASS           79

top kill reasons at first sighting (a pool can have several):
  too_young                    82123
  few_unique_buyers            79352
  liquidity_low                77586
  volume_below_liquidity       62369
  sells_dominate               24476
  wash_churn                   23584
  overheated                    9125
  missing                       2789
  too_old                        807
  coresight_call                  81

OUTCOMES (median price change from first sighting / first pass; 5354 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   79    -3.2%    -8.8%   -44.0%   -85.9%    58%
SCOUT PASS, killed later    107   +11.5%   +25.0%    -0.2%   -20.6%    57%
KILLED (tracked)           9323    +2.0%    -0.4%   -62.8%    -1.1%    26%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     269     +1.1%       -      13%
coresight_call                 80    -16.5%   +478.4%     5%
wash_churn                     66     +0.0%       -      18%
overheated                     24    -33.7%       -      29%
too_old                        20     -2.6%     +2.8%     5%
liquidity_low                  19     +0.0%    -69.7%    26%
volume_below_liquidity          8    +11.0%    -99.8%    50%
sells_dominate                  2    -48.6%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        90    -47.1%    -99.5%    64%
70-79      72    -21.3%    -75.9%    54%
60-69      16    -25.5%    -55.8%    38%
<60         8    -12.0%    -53.6%    50%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      756     +6.6%    -21.6%    -77.2%    35%
<15%      493     +3.4%     +0.5%     -1.0%    15%
15-30%      5     -0.6%    -18.8%     -3.5%    60%
30%+       15     +1.0%     -0.4%     -0.2%     0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      725     +1.2%     -5.2%    -47.2%    34%
<20%      484    +12.8%     +0.0%    -84.6%    19%
20%+       60    +34.9%     +1.1%       -       8%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%     1261     +4.2%     -3.9%    -53.4%    27%
20-40%      3   +149.9%   +201.9%       -      33%
40%+        5     +0.0%     +0.0%    +86.1%    20%
tokens analysed: 1029 | helius credits today: 2012/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   79    24%     -7.3%   -13.3%   -99.4%
   -6%     20%   79    24%     -7.7%   -14.0%   -99.4%
   -6%     30%   79    20%     -8.8%   -14.5%   -99.4%
  -10%     12%   79    27%     -6.0%   -14.8%   -99.4%
  -10%     20%   79    28%     -6.6%   -16.4%   -99.4%
  -10%     30%   79    23%     -8.3%   -17.7%   -99.4%
  -15%     12%   79    29%     -6.9%   -18.5%   -99.4%
  -15%     20%   79    30%     -8.6%   -20.0%   -99.4%
  -15%     30%   79    24%    -12.3%   -21.5%   -99.8%
  -25%     12%   79    30%     -9.4%   -11.3%   -99.4%
  -25%     20%   79    33%    -13.6%   -28.4%   -99.8%
  -25%     30%   79    27%    -19.5%   -30.1%   -99.8%
  best so far: stop -10%, trail from +12% -> avg -6.0% per trade over n=79
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J             K             L
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-18 14:50   12-18 14:50   12-20 09:30   12-20 09:30   12-20 09:40   12-22 13:00   12-22 13:00
equity                       $436.18       $370.89       $500.00       $315.11       $407.39       $390.35       $489.16       $472.38       $398.54       $486.20       $465.77       $372.64
return                        -12.8%        -25.8%         +0.0%        -37.0%        -18.5%        -21.9%         -2.2%         -5.5%        -20.3%         -2.8%         -6.8%        -25.5%
closed trades                     53            39             0            57            14            98             4            29            31            22            16            37
win rate                         25%           21%             -           19%            0%           27%            0%           24%           23%           23%           25%           24%
avg net / trade                -4.4%        -15.1%             -        -15.8%        -28.9%         -9.5%        -38.8%         -3.8%        -15.9%         -2.4%         -8.6%        -15.4%
expectancy $/trade            $-1.18        $-3.31             -        $-3.24        $-6.62        $-1.12        $-3.83        $-0.93        $-3.59        $-0.63        $-2.10        $-3.44
max drawdown                  -24.2%        -29.8%          0.0%        -39.3%        -19.6%        -24.1%         -4.2%         -7.1%        -23.8%         -7.9%         -7.9%        -26.8%
open now                           1             0             0             1             0             2             1             2             3             1             3             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $436.18 (-12.8%) | cash $415.44 | open 1 | max drawdown -24.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 53 | win 13/53 (25%) | avg net -4.4% | realized $-62.70 | expectancy $-1.18/trade
exits: stop 38, trail 15
  (n=53 < 100: noise, not evidence)
open:
  Hedwig       cost $21.86  now $20.74 (-5.1%)  held 0.2h
last trades:
  PEPE++       $21.91 -> $28.14 (+28.4%)  trail  0.4h
  JellyStocks  $22.22 -> $17.17 (-22.7%)  stop  0.5h
  FlyTrader    $21.97 -> $28.51 (+29.8%)  trail  0.7h
  Freenet      $22.30 -> $19.97 (-10.4%)  stop  0.5h
  ARRAKEEN     $22.18 -> $15.45 (-30.3%)  stop  0.2h
  INFR         $21.85 -> $34.41 (+57.5%)  trail  0.5h
  ZAPP         $22.47 -> $14.01 (-37.7%)  stop  0.2h
  1SOL         $22.05 -> $18.35 (-16.8%)  stop  1.3h
signals skipped by the sizer/risk rules: already_traded_token 327, daily_loss_limit 147, cooldown_after_loss 9, max_open_positions 2

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $370.89 (-25.8%) | cash $370.89 | open 0 | max drawdown -29.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 39 | win 8/39 (21%) | avg net -15.1% | realized $-129.11 | expectancy $-3.31/trade
exits: stop 30, trail 9
  (n=39 < 100: noise, not evidence)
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
equity $315.11 (-37.0%) | cash $299.53 | open 1 | max drawdown -39.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 57 | win 11/57 (19%) | avg net -15.8% | realized $-184.71 | expectancy $-3.24/trade
exits: stop 43, trail 13, time 1
  (n=57 < 100: noise, not evidence)
open:
  QPUMP        cost $15.76  now $15.58 (-1.2%)  held 0.9h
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
equity $390.35 (-21.9%) | cash $370.86 | open 2 | max drawdown -24.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 98 | win 26/98 (27%) | avg net -9.5% | realized $-109.62 | expectancy $-1.12/trade
exits: stop 70, trail 27, time 1
  (n=98 < 100: noise, not evidence)
open:
  BUNKER       cost $9.76  now $9.74 (-0.2%)  held 0.2h
  Hedwig       cost $9.76  now $9.76 (+0.0%)  held 0.0h
last trades:
  Freenet      $10.16 -> $7.26 (-28.5%)  stop  1.2h
  INFR         $10.03 -> $18.33 (+82.8%)  trail  1.0h
  FRIED        $10.20 -> $5.16 (-49.4%)  stop  0.2h
  1SOL         $10.08 -> $3.30 (-67.2%)  stop  0.2h
  ZAPP         $9.91 -> $5.79 (-41.6%)  stop  0.3h
  $1T          $9.94 -> $5.52 (-44.5%)  stop  0.2h
  1SOL         $9.89 -> $14.63 (+48.0%)  trail  2.0h
  Rogalik      $9.81 -> $7.67 (-21.8%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 925, cooldown_after_loss 29

================================================================
PAPER BOOK G: CoreSight Tier 1/5 clean (wide -25% stop, +50% trail)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $489.16 (-2.2%) | cash $474.97 | open 1 | max drawdown -4.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 4 | win 0/4 (0%) | avg net -38.8% | realized $-15.34 | expectancy $-3.83/trade
exits: stop 4
  (n=4 < 100: noise, not evidence)
open:
  Hedwig       cost $9.69  now $14.18 (+46.4%)  held 2.4h
last trades:
  MIRIN        $10.00 -> $4.22 (-57.8%)  stop  2.3h
  FIESTA       $9.88 -> $6.47 (-34.6%)  stop  0.2h
  call         $9.82 -> $6.43 (-34.5%)  stop  0.3h
  JELLYT       $9.75 -> $6.99 (-28.3%)  stop  0.2h
signals skipped by the sizer/risk rules: cs_g:tier_2_excluded 49, cs_g:liquidity_too_low 26, cs_g:tier_3_excluded 8

================================================================
PAPER BOOK H: Mature survivor rotation (age >= 24h, liq >= $100k, fixed TP +35%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $472.38 (-5.5%) | cash $426.06 | open 2 | max drawdown -7.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 29 | win 7/29 (24%) | avg net -3.8% | realized $-27.08 | expectancy $-0.93/trade
exits: stop 14, time 11, tp 4
  (n=29 < 100: noise, not evidence)
open:
  Punch        cost $23.48  now $22.18 (-5.5%)  held 34.5h
  Pilly        cost $23.38  now $24.14 (+3.2%)  held 6.0h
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
equity $398.54 (-20.3%) | cash $329.87 | open 3 | max drawdown -23.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 31 | win 7/31 (23%) | avg net -15.9% | realized $-111.23 | expectancy $-3.59/trade
exits: stop 16, time 12, tp 3
  (n=31 < 100: noise, not evidence)
open:
  UGR          cost $19.64  now $26.12 (+33.0%)  held 12.0h
  OpiumBird    cost $19.53  now $22.86 (+17.0%)  held 8.9h
  UGR          cost $19.73  now $19.70 (-0.2%)  held 1.4h
last trades:
  Pilly        $21.67 -> $16.43 (-24.2%)  stop  3.2h
  CATE         $22.92 -> $22.47 (-2.0%)  time  24.2h
  DREGG        $22.89 -> $19.61 (-14.3%)  time  24.0h
  three        $21.40 -> $16.98 (-20.6%)  stop  16.4h
  USFF         $21.42 -> $4.77 (-77.7%)  stop  24.0h
  TAPP         $20.32 -> $15.31 (-24.7%)  stop  1.0h
  ARRAKEEN     $20.07 -> $11.48 (-42.8%)  stop  0.2h
  $1           $19.67 -> $15.60 (-20.7%)  stop  2.2h
signals skipped by the sizer/risk rules: already_traded_token 1046, max_open_positions 48

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-20 09:40 UTC
================================================================
equity $486.20 (-2.8%) | cash $461.86 | open 1 | max drawdown -7.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 22 | win 5/22 (23%) | avg net -2.4% | realized $-13.83 | expectancy $-0.63/trade
exits: stop 12, time 6, tp 4
  (n=22 < 100: noise, not evidence)
open:
  Pilly        cost $24.31  now $24.34 (+0.1%)  held 5.0h
last trades:
  SI           $23.45 -> $18.73 (-20.1%)  stop  15.3h
  popferret    $23.36 -> $41.41 (+77.3%)  tp  4.3h
  crypto       $23.29 -> $23.17 (-0.5%)  time  36.0h
  Imagine      $24.34 -> $37.77 (+55.2%)  tp  5.2h
  MEOWCIA      $24.89 -> $19.30 (-22.4%)  stop  0.2h
  baton        $24.27 -> $23.31 (-4.0%)  time  36.0h
  Buttcoin     $24.25 -> $22.07 (-9.0%)  time  36.0h
  $1           $24.57 -> $19.40 (-21.0%)  stop  2.5h
signals skipped by the sizer/risk rules: already_traded_token 1312, max_open_positions 9

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $465.77 (-6.8%) | cash $396.82 | open 3 | max drawdown -7.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 16 | win 4/16 (25%) | avg net -8.6% | realized $-33.58 | expectancy $-2.10/trade
exits: stop 10, time 4, breakeven 1, trail 1
  (n=16 < 100: noise, not evidence)
open:
  Punch        cost $23.32  now $21.43 (-8.1%)  held 16.0h
  $1           cost $23.22  now $22.98 (-1.0%)  held 3.4h
  OpiumBird    cost $23.06  now $24.55 (+6.4%)  held 0.9h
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
equity $496.95 (-0.6%) | cash $499.70 | open 10 | funding $+8.43 | max drawdown -2.9%
ledger reconciles: YES
open:
  LONG  INIT       $50.00  entry 0.24626 -> 0.23373 (+4.94, fnd +7.484)
  LONG  SUPER      $50.00  entry 0.10138 -> 0.10001 (-0.14, fnd +0.534)
  LONG  GALA       $50.00  entry 0.000896 -> 0.000858 (-2.05, fnd +0.066)
  LONG  WLFI       $50.00  entry 0.006634 -> 0.006574 (-0.22, fnd +0.230)
  LONG  AERO       $50.00  entry 0.40448 -> 0.40503 (+0.07, fnd +0.000)
  SHORT LIT        $50.00  entry 2.433 -> 2.6639 (-4.72, fnd +0.023)
  SHORT ENA        $50.00  entry 0.12701 -> 0.12807 (-0.39, fnd +0.023)
  SHORT ZRO        $50.00  entry 0.62636 -> 0.61726 (+0.75, fnd +0.023)
  SHORT PUMP       $50.00  entry 0.003099 -> 0.003119 (-0.30, fnd +0.023)
  SHORT ZEC        $50.00  entry 798.06 -> 809.24 (-0.68, fnd +0.023)

================================================================
HYPERLIQUID PERPS BOOK N: Hyperliquid Regime Z-Score (short +2.5s; long -2.8s if BTC>EMA168)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-25 17:30 UTC
================================================================
equity $514.29 (+2.9%) | cash $499.70 | open 5 | funding $-7.77 | max drawdown -2.4%
ledger reconciles: YES
open:
  SHORT USELESS    $100.00  entry 0.12793 -> 0.12522 (+2.22, fnd +0.103)
  SHORT XMR        $99.69  entry 409.51 -> 388.33 (+5.10, fnd -0.059)
  SHORT TAO        $99.14  entry 176.93 -> 180.75 (-2.10, fnd +0.036)
  SHORT MOVE       $100.48  entry 0.004736 -> 0.004231 (+2.85, fnd -7.867)
  SHORT CHIP       $99.34  entry 0.021012 -> 0.019635 (+6.53, fnd +0.021)

CORESIGHT ARCHIVE (894 calls archived, 894 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             894   894     1.48x    33%     7%
tier 1                   181   181     1.50x    38%     8%
tier 2                   488   488     1.47x    30%     6%
tier 3                   167   167     1.34x    35%     8%
tier 5                    58    58     1.68x    40%     9%
bundler 0%               188   188     1.50x    37%     8%
bundler >0-20%           171   171     1.46x    31%     4%
bundler >20%             535   535     1.46x    33%     8%
smart money 0            288   288     1.50x    34%     9%
smart money 1-4          298   298     1.42x    31%     6%
smart money 5+           308   308     1.52x    34%     6%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
