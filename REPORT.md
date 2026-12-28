# TrenchLab report

Updated: 2026-12-28 00:22 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           88929
passed SCOUT         204
  killed by SCORE    25
  killed by AUDIT    96
FINAL PASS           83

top kill reasons at first sighting (a pool can have several):
  too_young                    87534
  few_unique_buyers            84528
  liquidity_low                82657
  volume_below_liquidity       66488
  sells_dominate               25881
  wash_churn                   25346
  overheated                    9677
  missing                       2958
  too_old                        850
  coresight_call                  82

OUTCOMES (median price change from first sighting / first pass; 5691 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   83    -3.3%   -10.8%   -44.0%   -85.9%    58%
SCOUT PASS, killed later    121   +11.9%   +25.5%    -0.2%   -20.6%    56%
KILLED (tracked)          10001    +2.0%    -0.4%   -60.7%    -1.2%    26%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     304     +1.1%    +14.9%    14%
coresight_call                 81    -16.5%   +478.4%     5%
wash_churn                     68     -6.0%       -      19%
overheated                     26    -33.7%       -      31%
too_old                        21     -1.8%     +2.8%     5%
liquidity_low                  20     +0.0%    -69.7%    25%
volume_below_liquidity          8    +11.0%    -17.1%    62%
sells_dominate                  2    -48.6%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+       104    -48.9%    -99.5%    62%
70-79      76    -21.3%    -77.2%    54%
60-69      16    -28.8%    -55.9%    38%
<60         8    -12.0%    -53.6%    50%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      862     +2.9%    -15.4%    -77.1%    34%
<15%      529     +3.3%     +0.8%     -1.2%    15%
15-30%      7     -0.6%     -9.7%     +8.3%    43%
30%+       16     +1.0%     -0.4%     -0.2%     0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      794     +1.2%     -5.1%    -48.3%    34%
<20%      546     +4.4%     -0.1%    -79.2%    18%
20%+       74    +34.6%     +6.2%       -       8%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%     1406     +2.8%     -1.8%    -54.0%    26%
20-40%      3   +149.9%   +201.9%       -      33%
40%+        5     +0.0%     +0.0%    +86.1%    20%
tokens analysed: 1117 | helius credits today: 81/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   83    24%     -8.6%   -13.6%   -99.7%
   -6%     20%   83    24%     -9.0%   -14.3%   -99.7%
   -6%     30%   83    20%    -10.0%   -14.5%   -99.7%
  -10%     12%   83    27%     -7.4%   -15.8%   -99.7%
  -10%     20%   83    28%     -8.0%   -17.7%   -99.7%
  -10%     30%   83    23%     -9.6%   -18.0%   -99.7%
  -15%     12%   83    29%     -8.4%   -19.0%   -99.7%
  -15%     20%   83    30%    -10.0%   -20.4%   -99.7%
  -15%     30%   83    24%    -13.6%   -22.0%   -99.8%
  -25%     12%   83    30%    -10.8%   -14.3%   -99.7%
  -25%     20%   83    33%    -14.8%   -28.5%   -99.8%
  -25%     30%   83    27%    -20.5%   -30.1%   -99.8%
  best so far: stop -10%, trail from +12% -> avg -7.4% per trade over n=83
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J             K             L
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-18 14:50   12-18 14:50   12-20 09:30   12-20 09:30   12-20 09:40   12-22 13:00   12-22 13:00
equity                       $417.15       $352.38       $500.00       $310.40       $407.39       $372.13       $485.67       $441.17       $361.36       $470.29       $464.02       $345.87
return                        -16.6%        -29.5%         +0.0%        -37.9%        -18.5%        -25.6%         -2.9%        -11.8%        -27.7%         -5.9%         -7.2%        -30.8%
closed trades                     55            40             0            59            14           104             5            33            36            24            17            41
win rate                         24%           20%             -           19%            0%           26%           20%           21%           25%           21%           24%           24%
avg net / trade                -6.2%        -17.2%             -        -15.8%        -28.9%        -11.0%        -28.9%         -8.4%        -17.5%         -4.9%         -9.3%        -17.5%
expectancy $/trade            $-1.58        $-3.69             -        $-3.21        $-6.62        $-1.25        $-2.87        $-2.00        $-3.85        $-1.24        $-2.25        $-3.76
max drawdown                  -28.6%        -33.3%          0.0%        -40.1%        -19.6%        -28.2%         -4.2%        -13.6%        -29.1%         -7.9%         -8.6%        -32.1%
open now                           2             1             0             0             0             1             0             2             0             1             4             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $417.15 (-16.6%) | cash $371.95 | open 2 | max drawdown -28.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 55 | win 13/55 (24%) | avg net -6.2% | realized $-86.83 | expectancy $-1.58/trade
exits: stop 40, trail 15
  (n=55 < 100: noise, not evidence)
open:
  PERC         cost $20.66  now $24.64 (+19.3%)  held 0.4h
  MEOWZILLA    cost $20.56  now $20.56 (+0.0%)  held 0.0h
last trades:
  FlyTrader    $21.97 -> $28.51 (+29.8%)  trail  0.7h
  Freenet      $22.30 -> $19.97 (-10.4%)  stop  0.5h
  ARRAKEEN     $22.18 -> $15.45 (-30.3%)  stop  0.2h
  INFR         $21.85 -> $34.41 (+57.5%)  trail  0.5h
  ZAPP         $22.47 -> $14.01 (-37.7%)  stop  0.2h
  1SOL         $22.05 -> $18.35 (-16.8%)  stop  1.3h
  Hedwig       $21.86 -> $19.40 (-11.3%)  stop  0.3h
  BUNKER       $21.74 -> $0.08 (-99.7%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 358, daily_loss_limit 158, cooldown_after_loss 10, max_open_positions 2

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $352.38 (-29.5%) | cash $334.76 | open 1 | max drawdown -33.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 40 | win 8/40 (20%) | avg net -17.2% | realized $-147.62 | expectancy $-3.69/trade
exits: stop 31, trail 9
  (n=40 < 100: noise, not evidence)
open:
  Hedwig       cost $17.62  now $17.62 (+0.0%)  held 0.0h
last trades:
  JESUS        $19.99 -> $16.48 (-17.6%)  stop  0.2h
  SANT         $19.82 -> $16.29 (-17.8%)  stop  0.2h
  TAPP         $19.64 -> $17.37 (-11.6%)  stop  0.2h
  PEPE++       $19.53 -> $16.04 (-17.9%)  stop  0.2h
  JellyStocks  $19.53 -> $12.61 (-35.4%)  stop  0.3h
  2027         $19.01 -> $11.96 (-37.1%)  stop  0.2h
  1SOL         $18.65 -> $16.48 (-11.6%)  stop  0.8h
  BUNKER       $18.54 -> $0.03 (-99.8%)  stop  0.2h
signals skipped by the sizer/risk rules: setup_rejected:lp_not_locked 141, setup_rejected:few_buyers_now 105, daily_loss_limit 63, setup_rejected:dumping_now 54, setup_rejected:sellers_dominate_now 51, setup_rejected:top10_concentrated 36, setup_rejected:volume_dried_up 12, setup_rejected:b_fresh 10, setup_rejected:rc_danger:Symbol Mismatch 5, setup_rejected:b_bundled 4, cooldown_after_loss 3, setup_rejected:rc_danger:Creator history of rugged tokens 2, setup_rejected:unknown:lp_lock 1, setup_rejected:rc_danger:Top 10 holders high ownership 1, already_traded_token 1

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
signals skipped by the sizer/risk rules: cs:liquidity_too_low 71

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
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 102, cs_e:bundler_high 9, cs_e:top10_high 2, cs_e:unknown:lp_lock 1, cs_e:top10_concentrated 1, cs_e:lp_not_locked 1

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $372.13 (-25.6%) | cash $360.48 | open 1 | max drawdown -28.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 104 | win 27/104 (26%) | avg net -11.0% | realized $-130.22 | expectancy $-1.25/trade
exits: stop 75, trail 28, time 1
open:
  MEOWZILLA    cost $9.30  now $11.65 (+25.3%)  held 1.5h
last trades:
  1SOL         $9.89 -> $14.63 (+48.0%)  trail  2.0h
  Rogalik      $9.81 -> $7.67 (-21.8%)  stop  0.2h
  BUNKER       $9.76 -> $6.38 (-34.6%)  stop  0.8h
  Hedwig       $9.76 -> $7.13 (-27.0%)  stop  0.7h
  $1           $9.61 -> $11.82 (+23.0%)  trail  0.3h
  LEAN         $9.61 -> $0.00 (-100.0%)  stop  1.2h
  clark        $9.42 -> $4.64 (-50.8%)  stop  0.2h
  TESTNET      $9.30 -> $6.89 (-25.9%)  stop  0.7h
signals skipped by the sizer/risk rules: already_traded_token 1004, cooldown_after_loss 29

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
signals skipped by the sizer/risk rules: cs_g:tier_2_excluded 51, cs_g:liquidity_too_low 26, cs_g:tier_3_excluded 8

================================================================
PAPER BOOK H: Mature survivor rotation (age >= 24h, liq >= $100k, fixed TP +35%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $441.17 (-11.8%) | cash $388.55 | open 2 | max drawdown -13.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 33 | win 7/33 (21%) | avg net -8.4% | realized $-66.12 | expectancy $-2.00/trade
exits: stop 17, time 12, tp 4
  (n=33 < 100: noise, not evidence)
open:
  UGR          cost $23.59  now $30.82 (+30.6%)  held 16.9h
  OpiumBird    cost $21.74  now $21.81 (+0.3%)  held 9.4h
last trades:
  PIE          $23.68 -> $20.05 (-15.3%)  stop  1.2h
  three        $24.49 -> $26.30 (+7.4%)  time  36.0h
  $1           $23.52 -> $18.85 (-19.8%)  stop  2.2h
  GTFS         $23.46 -> $31.81 (+35.6%)  tp  15.3h
  PRECIOUS     $23.44 -> $12.87 (-45.1%)  stop  0.2h
  Punch        $23.48 -> $21.69 (-7.6%)  time  36.0h
  Pilly        $23.38 -> $19.72 (-15.7%)  stop  10.8h
  FCR          $23.02 -> $0.00 (-100.0%)  stop  1.5h
signals skipped by the sizer/risk rules: already_traded_token 1686, max_open_positions 20

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $361.36 (-27.7%) | cash $361.36 | open 0 | max drawdown -29.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 36 | win 9/36 (25%) | avg net -17.5% | realized $-138.64 | expectancy $-3.85/trade
exits: stop 19, time 12, tp 5
  (n=36 < 100: noise, not evidence)
last trades:
  TAPP         $20.32 -> $15.31 (-24.7%)  stop  1.0h
  ARRAKEEN     $20.07 -> $11.48 (-42.8%)  stop  0.2h
  $1           $19.67 -> $15.60 (-20.7%)  stop  2.2h
  UGR          $19.64 -> $27.63 (+40.7%)  tp  12.3h
  USOV         $20.04 -> $0.00 (-100.0%)  stop  4.8h
  OpiumBird    $19.53 -> $27.72 (+41.9%)  tp  17.0h
  UGR          $19.73 -> $1.82 (-90.8%)  stop  14.2h
  FCR          $19.48 -> $13.84 (-29.0%)  stop  1.7h
signals skipped by the sizer/risk rules: already_traded_token 1187, max_open_positions 48

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-20 09:40 UTC
================================================================
equity $470.29 (-5.9%) | cash $446.70 | open 1 | max drawdown -7.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 24 | win 5/24 (21%) | avg net -4.9% | realized $-29.79 | expectancy $-1.24/trade
exits: stop 14, time 6, tp 4
  (n=24 < 100: noise, not evidence)
open:
  OpiumBird    cost $23.51  now $23.59 (+0.3%)  held 9.4h
last trades:
  crypto       $23.29 -> $23.17 (-0.5%)  time  36.0h
  Imagine      $24.34 -> $37.77 (+55.2%)  tp  5.2h
  MEOWCIA      $24.89 -> $19.30 (-22.4%)  stop  0.2h
  baton        $24.27 -> $23.31 (-4.0%)  time  36.0h
  Buttcoin     $24.25 -> $22.07 (-9.0%)  time  36.0h
  $1           $24.57 -> $19.40 (-21.0%)  stop  2.5h
  PRECIOUS     $24.17 -> $13.27 (-45.1%)  stop  0.2h
  Pilly        $24.31 -> $19.24 (-20.9%)  stop  10.0h
signals skipped by the sizer/risk rules: already_traded_token 1418, max_open_positions 9

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $464.02 (-7.2%) | cash $368.67 | open 4 | max drawdown -8.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 17 | win 4/17 (24%) | avg net -9.3% | realized $-38.23 | expectancy $-2.25/trade
exits: stop 11, time 4, breakeven 1, trail 1
  (n=17 < 100: noise, not evidence)
open:
  Punch        cost $23.32  now $19.29 (-17.3%)  held 33.5h
  OpiumBird    cost $23.06  now $30.63 (+32.8%)  held 18.4h
  UGR          cost $23.32  now $23.93 (+2.6%)  held 3.9h
  TROLL        cost $23.40  now $21.50 (-8.1%)  held 2.7h
last trades:
  Imagine      $24.03 -> $33.31 (+38.6%)  trail  7.8h
  Pilly        $24.33 -> $19.20 (-21.1%)  stop  4.3h
  PsyopAnime   $24.48 -> $24.23 (-1.0%)  time  36.2h
  three        $24.59 -> $19.52 (-20.6%)  stop  16.4h
  PIE          $23.59 -> $18.52 (-21.5%)  stop  1.3h
  baton        $24.57 -> $19.65 (-20.0%)  stop  31.2h
  fone         $24.38 -> $22.70 (-6.9%)  time  36.2h
  $1           $23.22 -> $18.57 (-20.0%)  stop  7.3h
signals skipped by the sizer/risk rules: max_open_positions 5

================================================================
PAPER BOOK L: EU/US velocity breakout (08-22 UTC, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $345.87 (-30.8%) | cash $345.87 | open 0 | max drawdown -32.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 41 | win 10/41 (24%) | avg net -17.5% | realized $-154.13 | expectancy $-3.76/trade
exits: stop 30, trail 11
  (n=41 < 100: noise, not evidence)
last trades:
  Freenet      $20.20 -> $14.51 (-28.2%)  stop  1.2h
  INFR         $19.71 -> $19.74 (+0.2%)  trail  0.3h
  FRIED        $19.57 -> $9.95 (-49.1%)  stop  0.2h
  GOAT         $19.09 -> $9.88 (-48.2%)  stop  0.2h
  Hedwig       $18.63 -> $14.94 (-19.8%)  stop  0.7h
  $1           $18.44 -> $22.76 (+23.4%)  trail  0.3h
  LEAN         $18.45 -> $0.00 (-100.0%)  stop  1.2h
  clark        $17.74 -> $8.79 (-50.4%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 300

================================================================
HYPERLIQUID PERPS BOOK M: Hyperliquid Funding Carry (5L/5S dollar-neutral, 48h rebal)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-25 17:30 UTC
================================================================
equity $497.63 (-0.5%) | cash $492.14 | open 10 | funding $+12.94 | max drawdown -2.9%
ledger reconciles: YES
closed 7 | win 2/7 (29%) | avg net -2.16% | realized $-7.56
  (n=7 < 100: forward verification in progress)
open:
  LONG  INIT       $50.00  entry 0.24626 -> 0.23247 (+8.08, fnd +10.881)
  SHORT PUMP       $50.00  entry 0.003099 -> 0.003323 (-3.57, fnd +0.041)
  SHORT ZEC        $50.00  entry 798.06 -> 793.77 (+0.30, fnd +0.033)
  LONG  BIGTIME    $49.65  entry 0.004902 -> 0.004521 (-2.89, fnd +0.965)
  LONG  ONDO       $49.65  entry 0.15379 -> 0.15171 (-0.66, fnd +0.015)
  LONG  kPEPE      $49.65  entry 0.003806 -> 0.003758 (-0.62, fnd +0.010)
  LONG  ADA        $49.65  entry 0.12583 -> 0.12374 (-0.81, fnd +0.011)
  SHORT PONS       $49.65  entry 0.12409 -> 0.12084 (+1.30, fnd +0.004)
  SHORT CASHCAT    $49.65  entry 0.050594 -> 0.050494 (+0.10, fnd +0.004)
  SHORT USELESS    $49.65  entry 0.12332 -> 0.11279 (+4.25, fnd +0.010)
last trades:
  [L] SUPER      -0.83 (-1.7%)  rebalance
  [L] GALA       -2.33 (-4.7%)  rebalance
  [L] WLFI       -0.18 (-0.4%)  rebalance
  [L] AERO       +1.44 (+2.9%)  rebalance
  [S] LIT        -4.68 (-9.4%)  rebalance
  [S] ENA        -1.51 (-3.0%)  rebalance
  [S] ZRO        +0.53 (+1.1%)  rebalance

================================================================
HYPERLIQUID PERPS BOOK N: Hyperliquid Regime Z-Score (short +2.5s; long -2.8s if BTC>EMA168)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-25 17:30 UTC
================================================================
equity $534.57 (+6.9%) | cash $518.26 | open 5 | funding $-8.04 | max drawdown -2.4%
ledger reconciles: YES
closed 2 | win 2/2 (100%) | avg net +9.12% | realized $+18.56
  (n=2 < 100: forward verification in progress)
open:
  SHORT USELESS    $100.00  entry 0.12793 -> 0.11279 (+12.00, fnd +0.163)
  SHORT XMR        $99.69  entry 409.51 -> 400.5 (+2.09, fnd -0.104)
  SHORT TAO        $99.14  entry 176.93 -> 182.55 (-3.09, fnd +0.058)
  SHORT CHIP       $99.34  entry 0.021012 -> 0.019402 (+7.65, fnd +0.043)
  SHORT PUMP       $105.16  entry 0.00325 -> 0.003323 (-2.34, fnd +0.017)
last trades:
  [S] MOVE       +4.20 (+4.2%)  tp
  [L] INIT       +14.37 (+14.1%)  tp

CORESIGHT ARCHIVE (898 calls archived, 898 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             898   898     1.48x    33%     7%
tier 1                   181   181     1.50x    38%     9%
tier 2                   492   492     1.47x    30%     6%
tier 3                   167   167     1.34x    35%     8%
tier 5                    58    58     1.68x    40%     9%
bundler 0%               188   188     1.50x    37%     9%
bundler >0-20%           172   172     1.46x    31%     4%
bundler >20%             538   538     1.47x    33%     8%
smart money 0            290   290     1.50x    34%     9%
smart money 1-4          300   300     1.42x    31%     6%
smart money 5+           308   308     1.52x    34%     6%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
