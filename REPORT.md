# TrenchLab report

Updated: 2026-12-28 10:32 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           92163
passed SCOUT         213
  killed by SCORE    25
  killed by AUDIT    99
FINAL PASS           89

top kill reasons at first sighting (a pool can have several):
  too_young                    90706
  few_unique_buyers            87635
  liquidity_low                85635
  volume_below_liquidity       68812
  sells_dominate               26843
  wash_churn                   26315
  overheated                    9979
  missing                       3074
  too_old                        878
  coresight_call                  83

OUTCOMES (median price change from first sighting / first pass; 5869 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   89    -3.3%    -9.5%   -40.4%   -83.7%    55%
SCOUT PASS, killed later    124   +12.1%   +27.5%    -0.4%   -20.6%    56%
KILLED (tracked)          10394    +1.8%    -0.4%   -60.1%    -1.3%    26%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     313     +0.0%    +14.9%    15%
coresight_call                 82    -16.5%   +478.4%     5%
wash_churn                     72     +0.0%       -      18%
overheated                     26    -33.7%       -      31%
too_old                        21     -1.8%     +2.8%     5%
liquidity_low                  21     +0.0%    -48.1%    24%
volume_below_liquidity          8    +11.0%    -17.1%    62%
sells_dominate                  2    -48.6%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+       109    -50.8%    -99.5%    61%
70-79      77    -20.9%    -77.2%    55%
60-69      19    -22.1%    -55.9%    32%
<60         8    -12.0%    -53.6%    50%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      917     +2.0%    -11.2%    -76.7%    33%
<15%      528     +4.1%     +0.8%     -1.2%    15%
15-30%      9     -0.5%     -0.5%     +8.3%    33%
30%+       17     +1.1%     -0.3%     -0.2%     0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      815     +1.1%     -4.3%    -47.8%    34%
<20%      580     +3.7%     -0.1%    -79.2%    18%
20%+       76    +34.9%     +6.2%       -       8%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%     1463     +2.4%     -1.7%    -53.8%    26%
20-40%      3   +149.9%   +201.9%       -      33%
40%+        5     +0.0%     +0.0%    +86.1%    20%
tokens analysed: 1153 | helius credits today: 3781/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   89    26%     -6.5%   -13.0%   -99.7%
   -6%     20%   89    26%     -6.9%   -13.6%   -99.7%
   -6%     30%   89    22%     -7.9%   -14.3%   -99.7%
  -10%     12%   89    28%     -5.4%   -14.8%   -99.7%
  -10%     20%   89    29%     -6.1%   -16.4%   -99.7%
  -10%     30%   89    25%     -7.5%   -17.7%   -99.7%
  -15%     12%   89    30%     -6.2%   -18.5%   -99.7%
  -15%     20%   89    33%     -7.8%   -20.0%   -99.7%
  -15%     30%   89    27%    -11.1%   -21.5%   -99.8%
  -25%     12%   89    31%     -8.5%   -10.5%   -99.7%
  -25%     20%   89    35%    -12.3%   -28.3%   -99.8%
  -25%     30%   89    29%    -17.6%   -29.4%   -99.8%
  best so far: stop -10%, trail from +12% -> avg -5.4% per trade over n=89
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J             K             L
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-18 14:50   12-18 14:50   12-20 09:30   12-20 09:30   12-20 09:40   12-22 13:00   12-22 13:00
equity                       $419.04       $376.24       $500.00       $310.40       $407.39       $367.71       $485.67       $432.14       $352.75       $465.45       $469.76       $318.40
return                        -16.2%        -24.8%         +0.0%        -37.9%        -18.5%        -26.5%         -2.9%        -13.6%        -29.4%         -6.9%         -6.0%        -36.3%
closed trades                     61            43             0            59            14           114             5            36            38            25            19            47
win rate                         25%           23%             -           19%            0%           27%           20%           22%           24%           20%           26%           21%
avg net / trade                -5.6%        -12.9%             -        -15.8%        -28.9%        -10.2%        -28.9%         -7.8%        -17.8%         -5.5%         -7.9%        -18.7%
expectancy $/trade            $-1.42        $-2.88             -        $-3.21        $-6.62        $-1.16        $-2.87        $-1.84        $-3.86        $-1.38        $-1.92        $-3.86
max drawdown                  -29.0%        -33.7%          0.0%        -40.1%        -19.6%        -30.4%         -4.2%        -13.9%        -31.1%         -7.9%         -8.6%        -37.5%
open now                           1             0             0             0             0             1             0             1             2             0             2             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $419.04 (-16.2%) | cash $392.68 | open 1 | max drawdown -29.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 61 | win 15/61 (25%) | avg net -5.6% | realized $-86.65 | expectancy $-1.42/trade
exits: stop 44, trail 17
  (n=61 < 100: noise, not evidence)
open:
  2027         cost $20.67  now $26.35 (+27.5%)  held 0.5h
last trades:
  Hedwig       $21.86 -> $19.40 (-11.3%)  stop  0.3h
  BUNKER       $21.74 -> $0.08 (-99.7%)  stop  0.2h
  PERC         $20.66 -> $16.71 (-19.1%)  stop  0.5h
  MEOWZILLA    $20.56 -> $22.87 (+11.2%)  trail  1.0h
  RUSHMINE     $20.65 -> $18.53 (-10.3%)  stop  0.5h
  CLAVICULAR   $20.58 -> $29.37 (+42.7%)  trail  1.2h
  BONNIE       $20.91 -> $18.74 (-10.4%)  stop  0.3h
  PCT          $20.94 -> $18.26 (-12.8%)  stop  0.7h
signals skipped by the sizer/risk rules: already_traded_token 400, daily_loss_limit 158, cooldown_after_loss 12, max_open_positions 2

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $376.24 (-24.8%) | cash $376.24 | open 0 | max drawdown -33.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 43 | win 10/43 (23%) | avg net -12.9% | realized $-123.76 | expectancy $-2.88/trade
exits: stop 32, trail 11
  (n=43 < 100: noise, not evidence)
last trades:
  PEPE++       $19.53 -> $16.04 (-17.9%)  stop  0.2h
  JellyStocks  $19.53 -> $12.61 (-35.4%)  stop  0.3h
  2027         $19.01 -> $11.96 (-37.1%)  stop  0.2h
  1SOL         $18.65 -> $16.48 (-11.6%)  stop  0.8h
  BUNKER       $18.54 -> $0.03 (-99.8%)  stop  0.2h
  Hedwig       $17.62 -> $15.49 (-12.1%)  stop  0.1h
  BONNIE       $17.69 -> $40.64 (+129.7%)  trail  0.7h
  MEOWZILLA    $17.51 -> $20.55 (+17.4%)  trail  1.8h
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
equity $367.71 (-26.5%) | cash $358.83 | open 1 | max drawdown -30.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 114 | win 31/114 (27%) | avg net -10.2% | realized $-131.97 | expectancy $-1.16/trade
exits: stop 81, trail 32, time 1
open:
  Max          cost $9.20  now $8.88 (-3.5%)  held 0.4h
last trades:
  BONNIE       $9.28 -> $7.11 (-23.4%)  stop  0.5h
  MEOWZILLA    $9.30 -> $12.28 (+32.0%)  trail  3.5h
  CLAVICULAR   $9.31 -> $12.50 (+34.2%)  trail  1.0h
  POTTER       $9.19 -> $3.07 (-66.6%)  stop  0.3h
  PCT          $9.01 -> $6.93 (-23.1%)  stop  2.3h
  2027         $9.06 -> $18.43 (+103.4%)  trail  1.5h
  RUSHMINE     $9.42 -> $11.27 (+19.6%)  trail  6.2h
  CTO          $9.34 -> $6.76 (-27.6%)  stop  1.0h
signals skipped by the sizer/risk rules: already_traded_token 1092, cooldown_after_loss 38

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
equity $432.14 (-13.6%) | cash $411.58 | open 1 | max drawdown -13.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 36 | win 8/36 (22%) | avg net -7.8% | realized $-66.39 | expectancy $-1.84/trade
exits: stop 19, time 12, tp 5
  (n=36 < 100: noise, not evidence)
open:
  PAID         cost $22.03  now $20.56 (-6.7%)  held 9.9h
last trades:
  GTFS         $23.46 -> $31.81 (+35.6%)  tp  15.3h
  PRECIOUS     $23.44 -> $12.87 (-45.1%)  stop  0.2h
  Punch        $23.48 -> $21.69 (-7.6%)  time  36.0h
  Pilly        $23.38 -> $19.72 (-15.7%)  stop  10.8h
  FCR          $23.02 -> $0.00 (-100.0%)  stop  1.5h
  OpiumBird    $21.74 -> $17.33 (-20.3%)  stop  10.0h
  LOOKSMAX     $21.82 -> $17.64 (-19.1%)  stop  0.2h
  UGR          $23.59 -> $31.90 (+35.2%)  tp  19.0h
signals skipped by the sizer/risk rules: already_traded_token 1795, max_open_positions 20

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $352.75 (-29.4%) | cash $317.55 | open 2 | max drawdown -31.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 38 | win 9/38 (24%) | avg net -17.8% | realized $-146.80 | expectancy $-3.86/trade
exits: stop 21, time 12, tp 5
  (n=38 < 100: noise, not evidence)
open:
  PAID         cost $18.07  now $16.19 (-10.4%)  held 10.0h
  MEOWZILLA    cost $17.58  now $19.01 (+8.1%)  held 1.0h
last trades:
  $1           $19.67 -> $15.60 (-20.7%)  stop  2.2h
  UGR          $19.64 -> $27.63 (+40.7%)  tp  12.3h
  USOV         $20.04 -> $0.00 (-100.0%)  stop  4.8h
  OpiumBird    $19.53 -> $27.72 (+41.9%)  tp  17.0h
  UGR          $19.73 -> $1.82 (-90.8%)  stop  14.2h
  FCR          $19.48 -> $13.84 (-29.0%)  stop  1.7h
  LOOKSMAX     $18.00 -> $13.82 (-23.2%)  stop  0.3h
  Punch        $17.79 -> $13.82 (-22.3%)  stop  1.3h
signals skipped by the sizer/risk rules: already_traded_token 1221, max_open_positions 48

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
signals skipped by the sizer/risk rules: already_traded_token 1455, max_open_positions 9

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $469.76 (-6.0%) | cash $416.72 | open 2 | max drawdown -8.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 19 | win 5/19 (26%) | avg net -7.9% | realized $-36.56 | expectancy $-1.92/trade
exits: stop 12, time 4, trail 2, breakeven 1
  (n=19 < 100: noise, not evidence)
open:
  UGR          cost $23.32  now $30.57 (+31.1%)  held 14.0h
  TROLL        cost $23.40  now $22.47 (-4.0%)  held 12.9h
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
equity $318.40 (-36.3%) | cash $318.40 | open 0 | max drawdown -37.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 47 | win 10/47 (21%) | avg net -18.7% | realized $-181.60 | expectancy $-3.86/trade
exits: stop 35, trail 11, breakeven 1
  (n=47 < 100: noise, not evidence)
last trades:
  LEAN         $18.45 -> $0.00 (-100.0%)  stop  1.2h
  clark        $17.74 -> $8.79 (-50.4%)  stop  0.2h
  2027         $17.29 -> $12.54 (-27.5%)  stop  0.3h
  RUSHMINE     $17.29 -> $16.67 (-3.6%)  breakeven  0.5h
  CTO          $17.26 -> $14.01 (-18.8%)  stop  0.2h
  CLAVICULAR   $17.29 -> $5.27 (-69.5%)  stop  0.7h
  BONNIE       $16.26 -> $12.55 (-22.8%)  stop  0.2h
  Max          $16.08 -> $12.96 (-19.4%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 331

================================================================
HYPERLIQUID PERPS BOOK M: Hyperliquid Funding Carry (5L/5S dollar-neutral, 48h rebal)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-25 17:30 UTC
================================================================
equity $508.15 (+1.6%) | cash $492.14 | open 10 | funding $+14.21 | max drawdown -2.9%
ledger reconciles: YES
closed 7 | win 2/7 (29%) | avg net -2.16% | realized $-7.56
  (n=7 < 100: forward verification in progress)
open:
  LONG  INIT       $50.00  entry 0.24626 -> 0.23002 (+8.43, fnd +11.723)
  SHORT PUMP       $50.00  entry 0.003099 -> 0.003062 (+0.64, fnd +0.047)
  SHORT ZEC        $50.00  entry 798.06 -> 778.75 (+1.25, fnd +0.036)
  LONG  BIGTIME    $49.65  entry 0.004902 -> 0.004457 (-3.19, fnd +1.320)
  LONG  ONDO       $49.65  entry 0.15379 -> 0.14462 (-2.93, fnd +0.034)
  LONG  kPEPE      $49.65  entry 0.003806 -> 0.003751 (-0.70, fnd +0.016)
  LONG  ADA        $49.65  entry 0.12583 -> 0.12311 (-1.04, fnd +0.030)
  SHORT PONS       $49.65  entry 0.12409 -> 0.11444 (+3.87, fnd +0.010)
  SHORT CASHCAT    $49.65  entry 0.050594 -> 0.04719 (+3.35, fnd +0.010)
  SHORT USELESS    $49.65  entry 0.12332 -> 0.10765 (+6.33, fnd +0.018)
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
equity $545.08 (+9.0%) | cash $530.69 | open 5 | funding $-8.05 | max drawdown -2.4%
ledger reconciles: YES
closed 3 | win 3/3 (100%) | avg net +10.23% | realized $+31.00
  (n=3 < 100: forward verification in progress)
open:
  SHORT XMR        $99.69  entry 409.51 -> 380.69 (+6.89, fnd -0.127)
  SHORT TAO        $99.14  entry 176.93 -> 175.55 (+0.84, fnd +0.066)
  SHORT CHIP       $99.34  entry 0.021012 -> 0.020018 (+4.75, fnd +0.055)
  SHORT PUMP       $105.16  entry 0.00325 -> 0.003062 (+6.11, fnd +0.031)
  LONG  ZRO        $107.19  entry 0.57901 -> 0.55637 (-4.20, fnd -0.013)
last trades:
  [S] MOVE       +4.20 (+4.2%)  tp
  [L] INIT       +14.37 (+14.1%)  tp
  [S] USELESS    +12.43 (+12.4%)  tp

CORESIGHT ARCHIVE (900 calls archived, 900 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             900   900     1.48x    33%     7%
tier 1                   181   181     1.50x    38%     9%
tier 2                   494   494     1.47x    30%     6%
tier 3                   167   167     1.34x    35%     8%
tier 5                    58    58     1.68x    40%     9%
bundler 0%               188   188     1.50x    37%     9%
bundler >0-20%           172   172     1.46x    31%     4%
bundler >20%             540   540     1.46x    33%     8%
smart money 0            292   292     1.49x    34%     9%
smart money 1-4          300   300     1.42x    31%     6%
smart money 5+           308   308     1.52x    34%     6%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
