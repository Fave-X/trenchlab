# TrenchLab report

Updated: 2026-12-28 22:12 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           95773
passed SCOUT         222
  killed by SCORE    27
  killed by AUDIT    103
FINAL PASS           92

top kill reasons at first sighting (a pool can have several):
  too_young                    94273
  few_unique_buyers            91107
  liquidity_low                88939
  volume_below_liquidity       71506
  sells_dominate               27931
  wash_churn                   27322
  overheated                   10275
  missing                       3276
  too_old                        902
  coresight_call                  84

OUTCOMES (median price change from first sighting / first pass; 6086 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   92    -3.2%    -9.0%   -40.0%   -81.5%    59%
SCOUT PASS, killed later    130   +12.1%   +25.5%    -0.4%   -20.6%    56%
KILLED (tracked)          10798    +1.7%    -0.4%   -61.8%    -1.4%    26%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     320     +0.4%    +14.9%    15%
coresight_call                 83    -16.5%   +478.4%     5%
wash_churn                     75     +0.0%       -      17%
overheated                     26    -33.7%       -      31%
too_old                        22     -1.8%     +2.8%     5%
liquidity_low                  22     +0.0%    -48.1%    27%
volume_below_liquidity          8    +11.0%    -17.1%    62%
sells_dominate                  2    -48.6%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+       113    -53.5%    -99.5%    63%
70-79      81    -19.7%    -75.9%    56%
60-69      20    -13.0%    -55.9%    35%
<60         8    -12.0%    -53.6%    50%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      958     +1.4%     -8.1%    -73.9%    33%
<15%      528     +4.5%     +0.7%     -1.3%    16%
15-30%      9     -0.5%     -0.5%     +8.3%    33%
30%+       19     +7.5%     -0.3%     -0.2%     5%
bundled     n   +1h med   +4h med  +24h med   rug%
none      837     +1.0%     -4.0%    -46.9%    34%
<20%      599     +3.4%     -0.1%    -85.8%    18%
20%+       78    +34.7%     +6.2%       -       9%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%     1506     +2.2%     -1.7%    -53.6%    27%
20-40%      3   +149.9%   +201.9%       -      33%
40%+        5     +0.0%     +0.0%    +86.1%    20%
tokens analysed: 1178 | helius credits today: 6828/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   92    26%     -6.9%   -12.7%   -99.7%
   -6%     20%   92    26%     -7.3%   -13.4%   -99.7%
   -6%     30%   92    23%     -8.2%   -14.2%   -99.7%
  -10%     12%   92    28%     -5.9%   -14.6%   -99.7%
  -10%     20%   92    29%     -6.5%   -16.1%   -99.7%
  -10%     30%   92    25%     -8.3%   -17.7%   -99.7%
  -15%     12%   92    30%     -6.6%   -16.4%   -99.7%
  -15%     20%   92    33%     -8.2%   -19.8%   -99.7%
  -15%     30%   92    27%    -11.8%   -21.7%   -99.8%
  -25%     12%   92    32%     -8.8%   -10.9%   -99.7%
  -25%     20%   92    35%    -12.5%   -28.3%   -99.8%
  -25%     30%   92    29%    -18.1%   -29.4%   -99.8%
  best so far: stop -10%, trail from +12% -> avg -5.9% per trade over n=92
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J             K             L
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-18 14:50   12-18 14:50   12-20 09:30   12-20 09:30   12-20 09:40   12-22 13:00   12-22 13:00
equity                       $397.65       $373.93       $500.00       $312.77       $407.39       $365.33       $485.67       $428.57       $364.58       $461.24       $446.63       $315.00
return                        -20.5%        -25.2%         +0.0%        -37.4%        -18.5%        -26.9%         -2.9%        -14.3%        -27.1%         -7.8%        -10.7%        -37.0%
closed trades                     64            44             0            60            14           118             5            36            39            25            20            51
win rate                         25%           23%             -           20%            0%           28%           20%           22%           26%           20%           25%           24%
avg net / trade                -6.5%        -12.9%             -        -15.3%        -28.9%        -10.7%        -28.9%         -7.8%        -16.2%         -5.5%        -11.6%        -19.1%
expectancy $/trade            $-1.60        $-2.87             -        $-3.12        $-6.62        $-1.20        $-2.87        $-1.84        $-3.57        $-1.38        $-2.78        $-3.87
max drawdown                  -30.9%        -33.7%          0.0%        -40.1%        -19.6%        -30.4%         -4.2%        -14.6%        -31.1%         -8.0%        -11.5%        -40.5%
open now                           0             0             0             0             0             2             0             2             3             2             1             1
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $397.65 (-20.5%) | cash $397.65 | open 0 | max drawdown -30.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 64 | win 16/64 (25%) | avg net -6.5% | realized $-102.35 | expectancy $-1.60/trade
exits: stop 46, trail 18
  (n=64 < 100: noise, not evidence)
last trades:
  MEOWZILLA    $20.56 -> $22.87 (+11.2%)  trail  1.0h
  RUSHMINE     $20.65 -> $18.53 (-10.3%)  stop  0.5h
  CLAVICULAR   $20.58 -> $29.37 (+42.7%)  trail  1.2h
  BONNIE       $20.91 -> $18.74 (-10.4%)  stop  0.3h
  PCT          $20.94 -> $18.26 (-12.8%)  stop  0.7h
  2027         $20.67 -> $25.34 (+22.6%)  trail  0.7h
  WAR          $20.97 -> $2.90 (-86.2%)  stop  0.2h
  ASC          $20.90 -> $18.59 (-11.0%)  stop  1.2h
signals skipped by the sizer/risk rules: already_traded_token 423, daily_loss_limit 165, cooldown_after_loss 13, max_open_positions 3

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $373.93 (-25.2%) | cash $373.93 | open 0 | max drawdown -33.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 44 | win 10/44 (23%) | avg net -12.9% | realized $-126.07 | expectancy $-2.87/trade
exits: stop 33, trail 11
  (n=44 < 100: noise, not evidence)
last trades:
  JellyStocks  $19.53 -> $12.61 (-35.4%)  stop  0.3h
  2027         $19.01 -> $11.96 (-37.1%)  stop  0.2h
  1SOL         $18.65 -> $16.48 (-11.6%)  stop  0.8h
  BUNKER       $18.54 -> $0.03 (-99.8%)  stop  0.2h
  Hedwig       $17.62 -> $15.49 (-12.1%)  stop  0.1h
  BONNIE       $17.69 -> $40.64 (+129.7%)  trail  0.7h
  MEOWZILLA    $17.51 -> $20.55 (+17.4%)  trail  1.8h
  NIFE         $18.81 -> $16.50 (-12.3%)  stop  0.2h
signals skipped by the sizer/risk rules: setup_rejected:lp_not_locked 143, setup_rejected:few_buyers_now 105, daily_loss_limit 63, setup_rejected:dumping_now 55, setup_rejected:sellers_dominate_now 51, setup_rejected:top10_concentrated 36, setup_rejected:volume_dried_up 12, setup_rejected:b_fresh 10, setup_rejected:rc_danger:Symbol Mismatch 5, setup_rejected:b_bundled 4, cooldown_after_loss 4, setup_rejected:rc_danger:Creator history of rugged tokens 2, setup_rejected:unknown:lp_lock 1, setup_rejected:rc_danger:Top 10 holders high ownership 1, already_traded_token 1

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
equity $312.77 (-37.4%) | cash $312.77 | open 0 | max drawdown -40.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 60 | win 12/60 (20%) | avg net -15.3% | realized $-187.23 | expectancy $-3.12/trade
exits: stop 45, trail 14, time 1
  (n=60 < 100: noise, not evidence)
last trades:
  MrBeast      $17.20 -> $0.22 (-98.7%)  stop  0.3h
  CRM          $16.35 -> $13.57 (-17.0%)  stop  0.3h
  CC           $16.21 -> $12.55 (-22.6%)  stop  0.5h
  TOMMY        $16.03 -> $13.52 (-15.7%)  stop  0.5h
  Hedwig       $15.90 -> $13.18 (-17.1%)  stop  0.3h
  QPUMP        $15.76 -> $13.35 (-15.3%)  stop  2.3h
  ZECC         $15.64 -> $13.16 (-15.9%)  stop  1.5h
  ORC          $15.52 -> $17.89 (+15.2%)  trail  0.3h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 73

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
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 105, cs_e:bundler_high 9, cs_e:top10_high 2, cs_e:unknown:lp_lock 1, cs_e:top10_concentrated 1, cs_e:lp_not_locked 1

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $365.33 (-26.9%) | cash $340.04 | open 2 | max drawdown -30.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 118 | win 33/118 (28%) | avg net -10.7% | realized $-141.86 | expectancy $-1.20/trade
exits: stop 83, trail 34, time 1
open:
  NIFE         cost $8.95  now $16.14 (+80.3%)  held 0.7h
  warcoin      cost $9.15  now $9.15 (+0.0%)  held 0.0h
last trades:
  PCT          $9.01 -> $6.93 (-23.1%)  stop  2.3h
  2027         $9.06 -> $18.43 (+103.4%)  trail  1.5h
  RUSHMINE     $9.42 -> $11.27 (+19.6%)  trail  6.2h
  CTO          $9.34 -> $6.76 (-27.6%)  stop  1.0h
  Max          $9.20 -> $7.03 (-23.6%)  stop  4.2h
  WAR          $9.18 -> $9.71 (+5.7%)  trail  0.5h
  ASC          $9.15 -> $9.73 (+6.3%)  trail  1.5h
  cubano       $9.17 -> $0.34 (-96.3%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 1141, cooldown_after_loss 38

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
signals skipped by the sizer/risk rules: cs_g:tier_2_excluded 53, cs_g:liquidity_too_low 27, cs_g:tier_3_excluded 8

================================================================
PAPER BOOK H: Mature survivor rotation (age >= 24h, liq >= $100k, fixed TP +35%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $428.57 (-14.3%) | cash $390.00 | open 2 | max drawdown -14.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 36 | win 8/36 (22%) | avg net -7.8% | realized $-66.39 | expectancy $-1.84/trade
exits: stop 19, time 12, tp 5
  (n=36 < 100: noise, not evidence)
open:
  PAID         cost $22.03  now $19.84 (-10.0%)  held 21.5h
  MEOWZILLA    cost $21.58  now $18.74 (-13.2%)  held 2.5h
last trades:
  GTFS         $23.46 -> $31.81 (+35.6%)  tp  15.3h
  PRECIOUS     $23.44 -> $12.87 (-45.1%)  stop  0.2h
  Punch        $23.48 -> $21.69 (-7.6%)  time  36.0h
  Pilly        $23.38 -> $19.72 (-15.7%)  stop  10.8h
  FCR          $23.02 -> $0.00 (-100.0%)  stop  1.5h
  OpiumBird    $21.74 -> $17.33 (-20.3%)  stop  10.0h
  LOOKSMAX     $21.82 -> $17.64 (-19.1%)  stop  0.2h
  UGR          $23.59 -> $31.90 (+35.2%)  tp  19.0h
signals skipped by the sizer/risk rules: already_traded_token 1879, max_open_positions 20

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $364.58 (-27.1%) | cash $306.99 | open 3 | max drawdown -31.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 39 | win 10/39 (26%) | avg net -16.2% | realized $-139.04 | expectancy $-3.57/trade
exits: stop 21, time 12, tp 6
  (n=39 < 100: noise, not evidence)
open:
  PAID         cost $18.07  now $15.62 (-13.6%)  held 21.7h
  USOV         cost $17.94  now $19.03 (+6.1%)  held 9.2h
  DOF          cost $17.96  now $22.94 (+27.7%)  held 2.0h
last trades:
  UGR          $19.64 -> $27.63 (+40.7%)  tp  12.3h
  USOV         $20.04 -> $0.00 (-100.0%)  stop  4.8h
  OpiumBird    $19.53 -> $27.72 (+41.9%)  tp  17.0h
  UGR          $19.73 -> $1.82 (-90.8%)  stop  14.2h
  FCR          $19.48 -> $13.84 (-29.0%)  stop  1.7h
  LOOKSMAX     $18.00 -> $13.82 (-23.2%)  stop  0.3h
  Punch        $17.79 -> $13.82 (-22.3%)  stop  1.3h
  MEOWZILLA    $17.58 -> $25.34 (+44.1%)  tp  1.8h
signals skipped by the sizer/risk rules: already_traded_token 1262, max_open_positions 48

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-20 09:40 UTC
================================================================
equity $461.24 (-7.8%) | cash $418.98 | open 2 | max drawdown -8.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 25 | win 5/25 (20%) | avg net -5.5% | realized $-34.55 | expectancy $-1.38/trade
exits: stop 15, time 6, tp 4
  (n=25 < 100: noise, not evidence)
open:
  MEOWZILLA    cost $23.27  now $20.21 (-13.1%)  held 2.5h
  WOJAK        cost $23.20  now $22.05 (-4.9%)  held 0.4h
last trades:
  Imagine      $24.34 -> $37.77 (+55.2%)  tp  5.2h
  MEOWCIA      $24.89 -> $19.30 (-22.4%)  stop  0.2h
  baton        $24.27 -> $23.31 (-4.0%)  time  36.0h
  Buttcoin     $24.25 -> $22.07 (-9.0%)  time  36.0h
  $1           $24.57 -> $19.40 (-21.0%)  stop  2.5h
  PRECIOUS     $24.17 -> $13.27 (-45.1%)  stop  0.2h
  Pilly        $24.31 -> $19.24 (-20.9%)  stop  10.0h
  OpiumBird    $23.51 -> $18.75 (-20.3%)  stop  10.0h
signals skipped by the sizer/risk rules: already_traded_token 1491, max_open_positions 9

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $446.63 (-10.7%) | cash $421.04 | open 1 | max drawdown -11.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 20 | win 5/20 (25%) | avg net -11.6% | realized $-55.56 | expectancy $-2.78/trade
exits: stop 13, time 4, trail 2, breakeven 1
  (n=20 < 100: noise, not evidence)
open:
  TROLL        cost $23.40  now $25.59 (+9.4%)  held 24.5h
last trades:
  three        $24.59 -> $19.52 (-20.6%)  stop  16.4h
  PIE          $23.59 -> $18.52 (-21.5%)  stop  1.3h
  baton        $24.57 -> $19.65 (-20.0%)  stop  31.2h
  fone         $24.38 -> $22.70 (-6.9%)  time  36.2h
  $1           $23.22 -> $18.57 (-20.0%)  stop  7.3h
  OpiumBird    $23.06 -> $29.75 (+29.0%)  trail  18.4h
  Punch        $23.32 -> $18.29 (-21.6%)  stop  34.3h
  UGR          $23.32 -> $4.33 (-81.5%)  stop  14.8h
signals skipped by the sizer/risk rules: max_open_positions 5

================================================================
PAPER BOOK L: EU/US velocity breakout (08-22 UTC, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $315.00 (-37.0%) | cash $287.62 | open 1 | max drawdown -40.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 51 | win 12/51 (24%) | avg net -19.1% | realized $-197.24 | expectancy $-3.87/trade
exits: stop 37, trail 13, breakeven 1
  (n=51 < 100: noise, not evidence)
open:
  NIFE         cost $15.14  now $27.38 (+80.9%)  held 0.7h
last trades:
  CTO          $17.26 -> $14.01 (-18.8%)  stop  0.2h
  CLAVICULAR   $17.29 -> $5.27 (-69.5%)  stop  0.7h
  BONNIE       $16.26 -> $12.55 (-22.8%)  stop  0.2h
  Max          $16.08 -> $12.96 (-19.4%)  stop  0.2h
  PCT          $15.92 -> $13.49 (-15.2%)  stop  0.3h
  WAR          $16.02 -> $17.00 (+6.1%)  trail  0.5h
  ASC          $15.92 -> $17.00 (+6.8%)  trail  1.5h
  cubano       $15.90 -> $0.63 (-96.0%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 375

================================================================
HYPERLIQUID PERPS BOOK M: Hyperliquid Funding Carry (5L/5S dollar-neutral, 48h rebal)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-25 17:30 UTC
================================================================
equity $498.88 (-0.2%) | cash $492.14 | open 10 | funding $+15.56 | max drawdown -2.9%
ledger reconciles: YES
closed 7 | win 2/7 (29%) | avg net -2.16% | realized $-7.56
  (n=7 < 100: forward verification in progress)
open:
  LONG  INIT       $50.00  entry 0.24626 -> 0.22518 (+8.52, fnd +12.797)
  SHORT PUMP       $50.00  entry 0.003099 -> 0.003466 (-5.87, fnd +0.055)
  SHORT ZEC        $50.00  entry 798.06 -> 804.11 (-0.34, fnd +0.044)
  LONG  BIGTIME    $49.65  entry 0.004902 -> 0.004363 (-3.92, fnd +1.536)
  LONG  ONDO       $49.65  entry 0.15379 -> 0.14663 (-2.28, fnd +0.032)
  LONG  kPEPE      $49.65  entry 0.003806 -> 0.003711 (-1.20, fnd +0.044)
  LONG  ADA        $49.65  entry 0.12583 -> 0.12235 (-1.34, fnd +0.031)
  SHORT PONS       $49.65  entry 0.12409 -> 0.11389 (+4.10, fnd +0.016)
  SHORT CASHCAT    $49.65  entry 0.050594 -> 0.047782 (+2.78, fnd +0.018)
  SHORT USELESS    $49.65  entry 0.12332 -> 0.10777 (+6.29, fnd +0.026)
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
equity $534.37 (+6.9%) | cash $534.82 | open 5 | funding $-8.00 | max drawdown -3.1%
ledger reconciles: YES
closed 4 | win 4/4 (100%) | avg net +8.71% | realized $+35.13
  (n=4 < 100: forward verification in progress)
open:
  SHORT TAO        $99.14  entry 176.93 -> 176.19 (+0.50, fnd +0.081)
  SHORT CHIP       $99.34  entry 0.021012 -> 0.019096 (+9.13, fnd +0.070)
  SHORT PUMP       $105.16  entry 0.00325 -> 0.003466 (-6.94, fnd +0.046)
  LONG  ZRO        $107.19  entry 0.57901 -> 0.55467 (-4.53, fnd -0.029)
  SHORT VVV        $106.73  entry 36.718 -> 36.237 (+1.40, fnd +0.000)
last trades:
  [S] MOVE       +4.20 (+4.2%)  tp
  [L] INIT       +14.37 (+14.1%)  tp
  [S] USELESS    +12.43 (+12.4%)  tp
  [S] XMR        +4.14 (+4.2%)  time

CORESIGHT ARCHIVE (902 calls archived, 902 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             902   902     1.48x    33%     7%
tier 1                   182   182     1.50x    37%     9%
tier 2                   495   495     1.47x    30%     6%
tier 3                   167   167     1.34x    35%     8%
tier 5                    58    58     1.68x    40%     9%
bundler 0%               189   189     1.50x    37%     8%
bundler >0-20%           172   172     1.46x    31%     4%
bundler >20%             541   541     1.46x    33%     8%
smart money 0            294   294     1.50x    34%     9%
smart money 1-4          300   300     1.42x    31%     6%
smart money 5+           308   308     1.52x    34%     6%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
