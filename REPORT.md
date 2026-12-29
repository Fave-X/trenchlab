# TrenchLab report

Updated: 2026-12-29 08:12 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           98815
passed SCOUT         227
  killed by SCORE    27
  killed by AUDIT    104
FINAL PASS           96

top kill reasons at first sighting (a pool can have several):
  too_young                    97292
  few_unique_buyers            94047
  liquidity_low                91792
  volume_below_liquidity       73899
  sells_dominate               28779
  wash_churn                   28356
  overheated                   10538
  missing                       3370
  too_old                        914
  coresight_call                  84

OUTCOMES (median price change from first sighting / first pass; 6290 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   96    -3.1%    -9.4%   -40.8%   -83.7%    58%
SCOUT PASS, killed later    131   +12.2%   +25.3%    -0.3%   -20.6%    56%
KILLED (tracked)          11102    +1.7%    -0.4%   -62.2%    -1.2%    27%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     325     +0.0%    +14.9%    15%
coresight_call                 83    -16.5%   +478.4%     5%
wash_churn                     77     +0.0%       -      18%
overheated                     26    -33.7%       -      31%
liquidity_low                  23     +0.0%    -48.1%    30%
too_old                        22     -1.5%     +2.8%     5%
volume_below_liquidity          8    +11.0%    -17.1%    62%
sells_dominate                  2    -48.6%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+       116    -53.5%    -99.5%    63%
70-79      83    -20.5%    -77.2%    55%
60-69      20     -4.8%    -55.9%    35%
<60         8    -12.0%    -53.6%    50%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      999     +1.5%     -7.6%    -74.8%    33%
<15%      531     +5.3%     +0.8%     -1.3%    16%
15-30%      9     -0.5%     -0.5%    +11.5%    33%
30%+       19     +7.5%     -0.4%     -0.2%     5%
bundled     n   +1h med   +4h med  +24h med   rug%
none      851     +1.1%     -4.2%    -46.9%    35%
<20%      625     +2.8%     -0.1%    -85.8%    18%
20%+       82    +34.6%     +6.2%       -       9%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%     1549     +2.2%     -1.7%    -53.6%    27%
20-40%      4    +42.3%   +146.3%       -      50%
40%+        5     +0.0%     +0.0%    +86.1%    20%
tokens analysed: 1207 | helius credits today: 2985/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   95    25%     -7.3%   -13.1%   -99.7%
   -6%     20%   95    25%     -7.6%   -13.9%   -99.7%
   -6%     30%   95    22%     -8.6%   -14.4%   -99.7%
  -10%     12%   95    27%     -6.3%   -15.3%   -99.7%
  -10%     20%   95    28%     -6.9%   -16.8%   -99.7%
  -10%     30%   95    24%     -8.7%   -17.7%   -99.7%
  -15%     12%   95    29%     -7.0%   -18.5%   -99.7%
  -15%     20%   95    32%     -8.6%   -19.6%   -99.7%
  -15%     30%   95    26%    -12.0%   -21.5%   -99.8%
  -25%     12%   95    32%     -9.0%   -11.3%   -99.7%
  -25%     20%   95    35%    -12.6%   -28.3%   -99.8%
  -25%     30%   95    29%    -18.0%   -29.4%   -99.8%
  best so far: stop -10%, trail from +12% -> avg -6.3% per trade over n=95
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J             K             L
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-18 14:50   12-18 14:50   12-20 09:30   12-20 09:30   12-20 09:40   12-22 13:00   12-22 13:00
equity                       $385.70       $365.43       $500.00       $312.77       $407.39       $359.64       $485.67       $411.37       $376.41       $453.72       $441.54       $308.61
return                        -22.9%        -26.9%         +0.0%        -37.4%        -18.5%        -28.1%         -2.9%        -17.7%        -24.7%         -9.3%        -11.7%        -38.3%
closed trades                     68            47             0            60            14           124             5            39            42            26            21            52
win rate                         24%           23%             -           20%            0%           28%           20%           21%           29%           19%           24%           25%
avg net / trade                -7.0%        -13.0%             -        -15.3%        -28.9%        -10.1%        -28.9%         -9.7%        -13.0%         -6.1%        -12.0%        -17.8%
expectancy $/trade            $-1.68        $-2.86             -        $-3.12        $-6.62        $-1.13        $-2.87        $-2.22        $-2.94        $-1.51        $-2.87        $-3.65
max drawdown                  -33.0%        -33.7%          0.0%        -40.1%        -19.6%        -30.4%         -4.2%        -18.1%        -31.1%         -9.6%        -11.9%        -40.5%
open now                           1             0             0             0             0             1             0             1             4             3             1             2
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $385.70 (-22.9%) | cash $366.42 | open 1 | max drawdown -33.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 68 | win 16/68 (24%) | avg net -7.0% | realized $-114.30 | expectancy $-1.68/trade
exits: stop 50, trail 18
  (n=68 < 100: noise, not evidence)
open:
  FIDEL        cost $19.28  now $19.28 (+0.0%)  held 0.0h
last trades:
  PCT          $20.94 -> $18.26 (-12.8%)  stop  0.7h
  2027         $20.67 -> $25.34 (+22.6%)  trail  0.7h
  WAR          $20.97 -> $2.90 (-86.2%)  stop  0.2h
  ASC          $20.90 -> $18.59 (-11.0%)  stop  1.2h
  CI           $19.88 -> $16.71 (-15.9%)  stop  0.5h
  NIFE         $19.72 -> $16.83 (-14.7%)  stop  0.1h
  warcoin      $19.72 -> $17.14 (-13.1%)  stop  0.1h
  SI           $19.45 -> $16.14 (-17.0%)  stop  0.5h
signals skipped by the sizer/risk rules: already_traded_token 438, daily_loss_limit 173, cooldown_after_loss 13, max_open_positions 3

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $365.43 (-26.9%) | cash $365.43 | open 0 | max drawdown -33.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 47 | win 11/47 (23%) | avg net -13.0% | realized $-134.57 | expectancy $-2.86/trade
exits: stop 35, trail 12
  (n=47 < 100: noise, not evidence)
last trades:
  BUNKER       $18.54 -> $0.03 (-99.8%)  stop  0.2h
  Hedwig       $17.62 -> $15.49 (-12.1%)  stop  0.1h
  BONNIE       $17.69 -> $40.64 (+129.7%)  trail  0.7h
  MEOWZILLA    $17.51 -> $20.55 (+17.4%)  trail  1.8h
  NIFE         $18.81 -> $16.50 (-12.3%)  stop  0.2h
  warcoin      $18.70 -> $20.22 (+8.2%)  trail  0.8h
  SUCHIR       $18.77 -> $15.34 (-18.2%)  stop  0.2h
  FIDEL        $18.60 -> $12.00 (-35.5%)  stop  0.2h
signals skipped by the sizer/risk rules: setup_rejected:lp_not_locked 143, setup_rejected:few_buyers_now 105, daily_loss_limit 63, setup_rejected:dumping_now 56, setup_rejected:sellers_dominate_now 51, setup_rejected:top10_concentrated 36, setup_rejected:volume_dried_up 12, setup_rejected:b_fresh 10, setup_rejected:rc_danger:Symbol Mismatch 5, setup_rejected:b_bundled 4, cooldown_after_loss 4, setup_rejected:rc_danger:Creator history of rugged tokens 2, setup_rejected:unknown:lp_lock 1, setup_rejected:rc_danger:Top 10 holders high ownership 1, already_traded_token 1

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
equity $359.64 (-28.1%) | cash $350.95 | open 1 | max drawdown -30.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 124 | win 35/124 (28%) | avg net -10.1% | realized $-140.03 | expectancy $-1.13/trade
exits: stop 87, trail 36, time 1
open:
  WLCCC        cost $9.02  now $8.69 (-3.7%)  held 1.4h
last trades:
  ASC          $9.15 -> $9.73 (+6.3%)  trail  1.5h
  cubano       $9.17 -> $0.34 (-96.3%)  stop  0.2h
  NIFE         $8.95 -> $13.37 (+49.4%)  trail  0.8h
  warcoin      $9.15 -> $16.22 (+77.3%)  trail  0.7h
  CI           $9.24 -> $6.09 (-34.1%)  stop  0.7h
  SUCHIR       $9.15 -> $7.15 (-21.9%)  stop  0.3h
  WOJAK27      $9.16 -> $6.90 (-24.7%)  stop  1.7h
  SI           $9.06 -> $6.82 (-24.7%)  stop  1.3h
signals skipped by the sizer/risk rules: already_traded_token 1262, cooldown_after_loss 38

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
equity $411.37 (-17.7%) | cash $391.27 | open 1 | max drawdown -18.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 39 | win 8/39 (21%) | avg net -9.7% | realized $-86.70 | expectancy $-2.22/trade
exits: stop 22, time 12, tp 5
  (n=39 < 100: noise, not evidence)
open:
  PAID         cost $22.03  now $20.10 (-8.8%)  held 31.5h
last trades:
  Pilly        $23.38 -> $19.72 (-15.7%)  stop  10.8h
  FCR          $23.02 -> $0.00 (-100.0%)  stop  1.5h
  OpiumBird    $21.74 -> $17.33 (-20.3%)  stop  10.0h
  LOOKSMAX     $21.82 -> $17.64 (-19.1%)  stop  0.2h
  UGR          $23.59 -> $31.90 (+35.2%)  tp  19.0h
  MEOWZILLA    $21.58 -> $17.68 (-18.1%)  stop  2.7h
  2027         $21.37 -> $17.75 (-16.9%)  stop  0.2h
  DOF          $21.39 -> $8.61 (-59.8%)  stop  2.0h
signals skipped by the sizer/risk rules: already_traded_token 1962, max_open_positions 20

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $376.41 (-24.7%) | cash $302.61 | open 4 | max drawdown -31.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 42 | win 12/42 (29%) | avg net -13.0% | realized $-123.56 | expectancy $-2.94/trade
exits: stop 21, time 13, tp 8
  (n=42 < 100: noise, not evidence)
open:
  USOV         cost $17.94  now $22.22 (+23.9%)  held 19.2h
  LMAO!        cost $18.55  now $17.30 (-6.7%)  held 6.9h
  QI           cost $18.52  now $15.79 (-14.7%)  held 5.4h
  UGR          cost $18.82  now $18.49 (-1.8%)  held 0.7h
last trades:
  UGR          $19.73 -> $1.82 (-90.8%)  stop  14.2h
  FCR          $19.48 -> $13.84 (-29.0%)  stop  1.7h
  LOOKSMAX     $18.00 -> $13.82 (-23.2%)  stop  0.3h
  Punch        $17.79 -> $13.82 (-22.3%)  stop  1.3h
  MEOWZILLA    $17.58 -> $25.34 (+44.1%)  tp  1.8h
  DOF          $17.96 -> $28.13 (+56.6%)  tp  2.3h
  PAID         $18.07 -> $15.69 (-13.2%)  time  24.2h
  2027         $18.49 -> $26.18 (+41.6%)  tp  2.2h
signals skipped by the sizer/risk rules: already_traded_token 1332, max_open_positions 48

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-20 09:40 UTC
================================================================
equity $453.72 (-9.3%) | cash $391.74 | open 3 | max drawdown -9.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 26 | win 5/26 (19%) | avg net -6.1% | realized $-39.31 | expectancy $-1.51/trade
exits: stop 16, time 6, tp 4
  (n=26 < 100: noise, not evidence)
open:
  WOJAK        cost $23.20  now $21.50 (-7.3%)  held 10.4h
  2027         cost $22.97  now $19.79 (-13.8%)  held 2.5h
  Punch        cost $22.78  now $20.68 (-9.2%)  held 2.2h
last trades:
  MEOWCIA      $24.89 -> $19.30 (-22.4%)  stop  0.2h
  baton        $24.27 -> $23.31 (-4.0%)  time  36.0h
  Buttcoin     $24.25 -> $22.07 (-9.0%)  time  36.0h
  $1           $24.57 -> $19.40 (-21.0%)  stop  2.5h
  PRECIOUS     $24.17 -> $13.27 (-45.1%)  stop  0.2h
  Pilly        $24.31 -> $19.24 (-20.9%)  stop  10.0h
  OpiumBird    $23.51 -> $18.75 (-20.3%)  stop  10.0h
  MEOWZILLA    $23.27 -> $18.52 (-20.4%)  stop  6.7h
signals skipped by the sizer/risk rules: already_traded_token 1523, max_open_positions 9

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $441.54 (-11.7%) | cash $416.31 | open 1 | max drawdown -11.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 21 | win 5/21 (24%) | avg net -12.0% | realized $-60.29 | expectancy $-2.87/trade
exits: stop 14, time 4, trail 2, breakeven 1
  (n=21 < 100: noise, not evidence)
open:
  TROLL        cost $23.40  now $25.23 (+7.8%)  held 34.5h
last trades:
  PIE          $23.59 -> $18.52 (-21.5%)  stop  1.3h
  baton        $24.57 -> $19.65 (-20.0%)  stop  31.2h
  fone         $24.38 -> $22.70 (-6.9%)  time  36.2h
  $1           $23.22 -> $18.57 (-20.0%)  stop  7.3h
  OpiumBird    $23.06 -> $29.75 (+29.0%)  trail  18.4h
  Punch        $23.32 -> $18.29 (-21.6%)  stop  34.3h
  UGR          $23.32 -> $4.33 (-81.5%)  stop  14.8h
  MEOWZILLA    $22.36 -> $17.63 (-21.1%)  stop  2.7h
signals skipped by the sizer/risk rules: max_open_positions 5

================================================================
PAPER BOOK L: EU/US velocity breakout (08-22 UTC, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $308.61 (-38.3%) | cash $279.28 | open 2 | max drawdown -40.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 52 | win 13/52 (25%) | avg net -17.8% | realized $-189.68 | expectancy $-3.65/trade
exits: stop 37, trail 14, breakeven 1
  (n=52 < 100: noise, not evidence)
open:
  MEOWZILLA    cost $15.52  now $15.18 (-2.2%)  held 0.2h
  SI           cost $15.52  now $14.16 (-8.8%)  held 0.2h
last trades:
  CLAVICULAR   $17.29 -> $5.27 (-69.5%)  stop  0.7h
  BONNIE       $16.26 -> $12.55 (-22.8%)  stop  0.2h
  Max          $16.08 -> $12.96 (-19.4%)  stop  0.2h
  PCT          $15.92 -> $13.49 (-15.2%)  stop  0.3h
  WAR          $16.02 -> $17.00 (+6.1%)  trail  0.5h
  ASC          $15.92 -> $17.00 (+6.8%)  trail  1.5h
  cubano       $15.90 -> $0.63 (-96.0%)  stop  0.2h
  NIFE         $15.14 -> $22.70 (+49.9%)  trail  0.8h
signals skipped by the sizer/risk rules: already_traded_token 376

================================================================
HYPERLIQUID PERPS BOOK M: Hyperliquid Funding Carry (5L/5S dollar-neutral, 48h rebal)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-25 17:30 UTC
================================================================
equity $498.59 (-0.3%) | cash $492.14 | open 10 | funding $+16.36 | max drawdown -4.7%
ledger reconciles: YES
closed 7 | win 2/7 (29%) | avg net -2.16% | realized $-7.56
  (n=7 < 100: forward verification in progress)
open:
  LONG  INIT       $50.00  entry 0.24626 -> 0.21863 (+7.72, fnd +13.325)
  SHORT PUMP       $50.00  entry 0.003099 -> 0.003449 (-5.59, fnd +0.061)
  SHORT ZEC        $50.00  entry 798.06 -> 815.25 (-1.03, fnd +0.050)
  LONG  BIGTIME    $49.65  entry 0.004902 -> 0.004374 (-3.60, fnd +1.745)
  LONG  ONDO       $49.65  entry 0.15379 -> 0.14877 (-1.59, fnd +0.032)
  LONG  kPEPE      $49.65  entry 0.003806 -> 0.003737 (-0.83, fnd +0.066)
  LONG  ADA        $49.65  entry 0.12583 -> 0.12332 (-0.95, fnd +0.042)
  SHORT PONS       $49.65  entry 0.12409 -> 0.11701 (+2.85, fnd +0.021)
  SHORT CASHCAT    $49.65  entry 0.050594 -> 0.046172 (+4.36, fnd +0.024)
  SHORT USELESS    $49.65  entry 0.12332 -> 0.11071 (+5.11, fnd +0.032)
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
equity $535.75 (+7.2%) | cash $549.12 | open 4 | funding $-7.38 | max drawdown -5.2%
ledger reconciles: YES
closed 6 | win 6/6 (100%) | avg net +8.05% | realized $+49.37
  (n=6 < 100: forward verification in progress)
open:
  SHORT CHIP       $99.34  entry 0.021012 -> 0.020011 (+4.81, fnd +0.082)
  SHORT PUMP       $105.16  entry 0.00325 -> 0.003449 (-6.38, fnd +0.059)
  LONG  ZRO        $107.19  entry 0.57901 -> 0.53622 (-7.97, fnd -0.044)
  SHORT VVV        $106.73  entry 36.718 -> 38.043 (-3.84, fnd +0.014)
last trades:
  [S] MOVE       +4.20 (+4.2%)  tp
  [L] INIT       +14.37 (+14.1%)  tp
  [S] USELESS    +12.43 (+12.4%)  tp
  [S] XMR        +4.14 (+4.2%)  time
  [S] TAO        +0.49 (+0.5%)  time
  [L] INIT       +13.74 (+13.0%)  tp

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
