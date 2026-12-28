# TrenchLab report

Updated: 2026-12-28 04:02 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           90144
passed SCOUT         209
  killed by SCORE    25
  killed by AUDIT    98
FINAL PASS           86

top kill reasons at first sighting (a pool can have several):
  too_young                    88707
  few_unique_buyers            85684
  liquidity_low                83791
  volume_below_liquidity       67384
  sells_dominate               26230
  wash_churn                   25718
  overheated                    9806
  missing                       2990
  too_old                        867
  coresight_call                  83

OUTCOMES (median price change from first sighting / first pass; 5767 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   86    -3.4%    -9.5%   -40.8%   -85.9%    56%
SCOUT PASS, killed later    123   +12.1%   +26.5%    -0.4%   -20.6%    56%
KILLED (tracked)          10148    +1.9%    -0.4%   -60.9%    -1.3%    26%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     305     +0.9%    +14.9%    14%
coresight_call                 82    -16.5%   +478.4%     5%
wash_churn                     71     +0.0%       -      18%
overheated                     26    -33.7%       -      31%
too_old                        21     -1.8%     +2.8%     5%
liquidity_low                  21     +0.0%    -69.7%    24%
volume_below_liquidity          8    +11.0%    -17.1%    62%
sells_dominate                  2    -48.6%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+       107    -50.8%    -99.5%    62%
70-79      77    -21.3%    -77.2%    53%
60-69      17    -25.5%    -55.9%    35%
<60         8    -12.0%    -53.6%    50%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      883     +2.2%    -15.4%    -77.0%    33%
<15%      530     +3.5%     +0.8%     -1.1%    15%
15-30%      7     -0.6%     -1.4%     +8.3%    43%
30%+       16     +1.0%     -0.4%     -0.2%     0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      810     +1.2%     -5.2%    -48.3%    33%
<20%      551     +4.4%     -0.1%    -79.2%    18%
20%+       75    +34.7%     +1.1%       -       8%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%     1428     +2.5%     -1.8%    -54.0%    26%
20-40%      3   +149.9%   +201.9%       -      33%
40%+        5     +0.0%     +0.0%    +86.1%    20%
tokens analysed: 1133 | helius credits today: 1400/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   86    26%     -6.9%   -13.2%   -99.7%
   -6%     20%   86    26%     -7.2%   -13.8%   -99.7%
   -6%     30%   86    22%     -8.2%   -14.4%   -99.7%
  -10%     12%   86    28%     -5.8%   -15.5%   -99.7%
  -10%     20%   86    29%     -6.4%   -17.2%   -99.7%
  -10%     30%   86    24%     -7.9%   -17.7%   -99.7%
  -15%     12%   86    30%     -6.6%   -18.6%   -99.7%
  -15%     20%   86    31%     -8.2%   -20.1%   -99.7%
  -15%     30%   86    26%    -11.6%   -21.7%   -99.8%
  -25%     12%   86    31%     -8.9%   -12.7%   -99.7%
  -25%     20%   86    34%    -12.8%   -28.4%   -99.8%
  -25%     30%   86    28%    -18.2%   -29.8%   -99.8%
  best so far: stop -10%, trail from +12% -> avg -5.8% per trade over n=86
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J             K             L
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-18 14:50   12-18 14:50   12-20 09:30   12-20 09:30   12-20 09:40   12-22 13:00   12-22 13:00
equity                       $418.20       $379.56       $500.00       $310.40       $407.39       $361.47       $485.67       $432.55       $355.62       $465.45       $465.18       $345.87
return                        -16.4%        -24.1%         +0.0%        -37.9%        -18.5%        -27.7%         -2.9%        -13.5%        -28.9%         -6.9%         -7.0%        -30.8%
closed trades                     59            42             0            59            14           110             5            36            37            25            19            41
win rate                         25%           21%             -           19%            0%           26%           20%           22%           24%           20%           26%           24%
avg net / trade                -5.4%        -13.6%             -        -15.8%        -28.9%        -11.2%        -28.9%         -7.8%        -17.7%         -5.5%         -7.9%        -17.5%
expectancy $/trade            $-1.39        $-3.02             -        $-3.21        $-6.62        $-1.26        $-2.87        $-1.84        $-3.86        $-1.38        $-1.92        $-3.76
max drawdown                  -29.0%        -33.7%          0.0%        -40.1%        -19.6%        -30.4%         -4.2%        -13.9%        -30.2%         -7.9%         -8.6%        -32.1%
open now                           1             1             0             0             0             2             0             1             1             0             2             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $418.20 (-16.4%) | cash $397.29 | open 1 | max drawdown -29.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 59 | win 15/59 (25%) | avg net -5.4% | realized $-81.80 | expectancy $-1.39/trade
exits: stop 42, trail 17
  (n=59 < 100: noise, not evidence)
open:
  BONNIE       cost $20.91  now $20.91 (+0.0%)  held 0.0h
last trades:
  ZAPP         $22.47 -> $14.01 (-37.7%)  stop  0.2h
  1SOL         $22.05 -> $18.35 (-16.8%)  stop  1.3h
  Hedwig       $21.86 -> $19.40 (-11.3%)  stop  0.3h
  BUNKER       $21.74 -> $0.08 (-99.7%)  stop  0.2h
  PERC         $20.66 -> $16.71 (-19.1%)  stop  0.5h
  MEOWZILLA    $20.56 -> $22.87 (+11.2%)  trail  1.0h
  RUSHMINE     $20.65 -> $18.53 (-10.3%)  stop  0.5h
  CLAVICULAR   $20.58 -> $29.37 (+42.7%)  trail  1.2h
signals skipped by the sizer/risk rules: already_traded_token 373, daily_loss_limit 158, cooldown_after_loss 11, max_open_positions 2

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $379.56 (-24.1%) | cash $355.69 | open 1 | max drawdown -33.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 42 | win 9/42 (21%) | avg net -13.6% | realized $-126.80 | expectancy $-3.02/trade
exits: stop 32, trail 10
  (n=42 < 100: noise, not evidence)
open:
  MEOWZILLA    cost $17.51  now $23.86 (+36.3%)  held 1.7h
last trades:
  TAPP         $19.64 -> $17.37 (-11.6%)  stop  0.2h
  PEPE++       $19.53 -> $16.04 (-17.9%)  stop  0.2h
  JellyStocks  $19.53 -> $12.61 (-35.4%)  stop  0.3h
  2027         $19.01 -> $11.96 (-37.1%)  stop  0.2h
  1SOL         $18.65 -> $16.48 (-11.6%)  stop  0.8h
  BUNKER       $18.54 -> $0.03 (-99.8%)  stop  0.2h
  Hedwig       $17.62 -> $15.49 (-12.1%)  stop  0.1h
  BONNIE       $17.69 -> $40.64 (+129.7%)  trail  0.7h
signals skipped by the sizer/risk rules: setup_rejected:lp_not_locked 141, setup_rejected:few_buyers_now 105, daily_loss_limit 63, setup_rejected:dumping_now 54, setup_rejected:sellers_dominate_now 51, setup_rejected:top10_concentrated 36, setup_rejected:volume_dried_up 12, setup_rejected:b_fresh 10, setup_rejected:rc_danger:Symbol Mismatch 5, setup_rejected:b_bundled 4, cooldown_after_loss 4, setup_rejected:rc_danger:Creator history of rugged tokens 2, setup_rejected:unknown:lp_lock 1, setup_rejected:rc_danger:Top 10 holders high ownership 1, already_traded_token 1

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
signals skipped by the sizer/risk rules: cs:liquidity_too_low 72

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
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 103, cs_e:bundler_high 9, cs_e:top10_high 2, cs_e:unknown:lp_lock 1, cs_e:top10_concentrated 1, cs_e:lp_not_locked 1

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $361.47 (-27.7%) | cash $343.06 | open 2 | max drawdown -30.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 110 | win 29/110 (26%) | avg net -11.2% | realized $-138.51 | expectancy $-1.26/trade
exits: stop 79, trail 30, time 1
open:
  RUSHMINE     cost $9.42  now $8.88 (-5.7%)  held 1.7h
  PCT          cost $9.01  now $9.53 (+5.8%)  held 0.5h
last trades:
  clark        $9.42 -> $4.64 (-50.8%)  stop  0.2h
  TESTNET      $9.30 -> $6.89 (-25.9%)  stop  0.7h
  PERC         $9.30 -> $6.56 (-29.4%)  stop  0.1h
  LOOKSMAX     $9.28 -> $5.86 (-36.9%)  stop  0.3h
  BONNIE       $9.28 -> $7.11 (-23.4%)  stop  0.5h
  MEOWZILLA    $9.30 -> $12.28 (+32.0%)  trail  3.5h
  CLAVICULAR   $9.31 -> $12.50 (+34.2%)  trail  1.0h
  POTTER       $9.19 -> $3.07 (-66.6%)  stop  0.3h
signals skipped by the sizer/risk rules: already_traded_token 1040, cooldown_after_loss 37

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
signals skipped by the sizer/risk rules: cs_g:tier_2_excluded 52, cs_g:liquidity_too_low 26, cs_g:tier_3_excluded 8

================================================================
PAPER BOOK H: Mature survivor rotation (age >= 24h, liq >= $100k, fixed TP +35%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $432.55 (-13.5%) | cash $411.58 | open 1 | max drawdown -13.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 36 | win 8/36 (22%) | avg net -7.8% | realized $-66.39 | expectancy $-1.84/trade
exits: stop 19, time 12, tp 5
  (n=36 < 100: noise, not evidence)
open:
  PAID         cost $22.03  now $20.97 (-4.8%)  held 3.4h
last trades:
  GTFS         $23.46 -> $31.81 (+35.6%)  tp  15.3h
  PRECIOUS     $23.44 -> $12.87 (-45.1%)  stop  0.2h
  Punch        $23.48 -> $21.69 (-7.6%)  time  36.0h
  Pilly        $23.38 -> $19.72 (-15.7%)  stop  10.8h
  FCR          $23.02 -> $0.00 (-100.0%)  stop  1.5h
  OpiumBird    $21.74 -> $17.33 (-20.3%)  stop  10.0h
  LOOKSMAX     $21.82 -> $17.64 (-19.1%)  stop  0.2h
  UGR          $23.59 -> $31.90 (+35.2%)  tp  19.0h
signals skipped by the sizer/risk rules: already_traded_token 1717, max_open_positions 20

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $355.62 (-28.9%) | cash $339.11 | open 1 | max drawdown -30.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 37 | win 9/37 (24%) | avg net -17.7% | realized $-142.82 | expectancy $-3.86/trade
exits: stop 20, time 12, tp 5
  (n=37 < 100: noise, not evidence)
open:
  PAID         cost $18.07  now $16.51 (-8.6%)  held 3.5h
last trades:
  ARRAKEEN     $20.07 -> $11.48 (-42.8%)  stop  0.2h
  $1           $19.67 -> $15.60 (-20.7%)  stop  2.2h
  UGR          $19.64 -> $27.63 (+40.7%)  tp  12.3h
  USOV         $20.04 -> $0.00 (-100.0%)  stop  4.8h
  OpiumBird    $19.53 -> $27.72 (+41.9%)  tp  17.0h
  UGR          $19.73 -> $1.82 (-90.8%)  stop  14.2h
  FCR          $19.48 -> $13.84 (-29.0%)  stop  1.7h
  LOOKSMAX     $18.00 -> $13.82 (-23.2%)  stop  0.3h
signals skipped by the sizer/risk rules: already_traded_token 1196, max_open_positions 48

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-20 09:40 UTC
================================================================
equity $465.45 (-6.9%) | cash $465.45 | open 0 | max drawdown -7.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 25 | win 5/25 (20%) | avg net -5.5% | realized $-34.55 | expectancy $-1.38/trade
exits: stop 15, time 6, tp 4
  (n=25 < 100: noise, not evidence)
last trades:
  Imagine      $24.34 -> $37.77 (+55.2%)  tp  5.2h
  MEOWCIA      $24.89 -> $19.30 (-22.4%)  stop  0.2h
  baton        $24.27 -> $23.31 (-4.0%)  time  36.0h
  Buttcoin     $24.25 -> $22.07 (-9.0%)  time  36.0h
  $1           $24.57 -> $19.40 (-21.0%)  stop  2.5h
  PRECIOUS     $24.17 -> $13.27 (-45.1%)  stop  0.2h
  Pilly        $24.31 -> $19.24 (-20.9%)  stop  10.0h
  OpiumBird    $23.51 -> $18.75 (-20.3%)  stop  10.0h
signals skipped by the sizer/risk rules: already_traded_token 1424, max_open_positions 9

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $465.18 (-7.0%) | cash $416.72 | open 2 | max drawdown -8.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 19 | win 5/19 (26%) | avg net -7.9% | realized $-36.56 | expectancy $-1.92/trade
exits: stop 12, time 4, trail 2, breakeven 1
  (n=19 < 100: noise, not evidence)
open:
  UGR          cost $23.32  now $25.38 (+8.8%)  held 7.5h
  TROLL        cost $23.40  now $23.09 (-1.3%)  held 6.4h
last trades:
  PsyopAnime   $24.48 -> $24.23 (-1.0%)  time  36.2h
  three        $24.59 -> $19.52 (-20.6%)  stop  16.4h
  PIE          $23.59 -> $18.52 (-21.5%)  stop  1.3h
  baton        $24.57 -> $19.65 (-20.0%)  stop  31.2h
  fone         $24.38 -> $22.70 (-6.9%)  time  36.2h
  $1           $23.22 -> $18.57 (-20.0%)  stop  7.3h
  OpiumBird    $23.06 -> $29.75 (+29.0%)  trail  18.4h
  Punch        $23.32 -> $18.29 (-21.6%)  stop  34.3h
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
equity $500.93 (+0.2%) | cash $492.14 | open 10 | funding $+13.57 | max drawdown -2.9%
ledger reconciles: YES
closed 7 | win 2/7 (29%) | avg net -2.16% | realized $-7.56
  (n=7 < 100: forward verification in progress)
open:
  LONG  INIT       $50.00  entry 0.24626 -> 0.235 (+9.01, fnd +11.301)
  SHORT PUMP       $50.00  entry 0.003099 -> 0.003253 (-2.44, fnd +0.043)
  SHORT ZEC        $50.00  entry 798.06 -> 795.44 (+0.20, fnd +0.033)
  LONG  BIGTIME    $49.65  entry 0.004902 -> 0.004506 (-2.87, fnd +1.144)
  LONG  ONDO       $49.65  entry 0.15379 -> 0.15106 (-0.86, fnd +0.026)
  LONG  kPEPE      $49.65  entry 0.003806 -> 0.003735 (-0.91, fnd +0.014)
  LONG  ADA        $49.65  entry 0.12583 -> 0.12345 (-0.92, fnd +0.019)
  SHORT PONS       $49.65  entry 0.12409 -> 0.11807 (+2.41, fnd +0.006)
  SHORT CASHCAT    $49.65  entry 0.050594 -> 0.050568 (+0.03, fnd +0.006)
  SHORT USELESS    $49.65  entry 0.12332 -> 0.11063 (+5.12, fnd +0.014)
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
equity $538.01 (+7.6%) | cash $530.69 | open 5 | funding $-8.07 | max drawdown -2.4%
ledger reconciles: YES
closed 3 | win 3/3 (100%) | avg net +10.23% | realized $+31.00
  (n=3 < 100: forward verification in progress)
open:
  SHORT XMR        $99.69  entry 409.51 -> 390.49 (+4.50, fnd -0.135)
  SHORT TAO        $99.14  entry 176.93 -> 180.48 (-1.93, fnd +0.062)
  SHORT CHIP       $99.34  entry 0.021012 -> 0.01926 (+8.33, fnd +0.047)
  SHORT PUMP       $105.16  entry 0.00325 -> 0.003253 (-0.07, fnd +0.022)
  LONG  ZRO        $107.19  entry 0.57901 -> 0.56012 (-3.50, fnd -0.004)
last trades:
  [S] MOVE       +4.20 (+4.2%)  tp
  [L] INIT       +14.37 (+14.1%)  tp
  [S] USELESS    +12.43 (+12.4%)  tp

CORESIGHT ARCHIVE (899 calls archived, 899 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             899   899     1.48x    33%     7%
tier 1                   181   181     1.50x    38%     9%
tier 2                   493   493     1.47x    30%     6%
tier 3                   167   167     1.34x    35%     8%
tier 5                    58    58     1.68x    40%     9%
bundler 0%               188   188     1.50x    37%     9%
bundler >0-20%           172   172     1.46x    31%     4%
bundler >20%             539   539     1.46x    33%     8%
smart money 0            291   291     1.50x    34%     9%
smart money 1-4          300   300     1.42x    31%     6%
smart money 5+           308   308     1.52x    34%     6%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
