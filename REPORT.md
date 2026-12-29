# TrenchLab report

Updated: 2026-12-29 12:12 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           100045
passed SCOUT         232
  killed by SCORE    29
  killed by AUDIT    105
FINAL PASS           98

top kill reasons at first sighting (a pool can have several):
  too_young                    98505
  few_unique_buyers            95223
  liquidity_low                92927
  volume_below_liquidity       74851
  sells_dominate               29157
  wash_churn                   28798
  overheated                   10650
  missing                       3402
  too_old                        921
  coresight_call                  84

OUTCOMES (median price change from first sighting / first pass; 6383 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   98    -2.2%    -9.4%   -40.6%   -81.5%    57%
SCOUT PASS, killed later    134   +12.0%   +24.5%    -0.3%   -20.6%    56%
KILLED (tracked)          11253    +1.7%    -0.4%   -63.0%    -1.2%    27%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     327     +0.0%    +14.9%    15%
coresight_call                 83    -16.5%   +478.4%     5%
wash_churn                     77     +0.0%       -      18%
overheated                     28    -33.7%       -      32%
liquidity_low                  23     +0.0%    -48.1%    30%
too_old                        22     -1.5%     +2.8%     5%
volume_below_liquidity          8    +11.0%    -17.1%    62%
sells_dominate                  2    -48.6%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+       117    -52.1%    -99.5%    63%
70-79      85    -20.5%    -77.2%    54%
60-69      20     -4.8%    -55.8%    35%
<60        10    -12.0%    -53.6%    40%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none     1014     +1.3%     -7.9%    -73.9%    33%
<15%      540     +5.3%     +0.8%     -1.3%    15%
15-30%      9     -0.5%     -0.5%    +11.5%    33%
30%+       19     +7.5%     -0.4%     -0.2%     5%
bundled     n   +1h med   +4h med  +24h med   rug%
none      859     +1.0%     -4.3%    -46.6%    35%
<20%      639     +2.7%     -0.1%    -85.8%    18%
20%+       84    +34.6%     +6.2%       -       8%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%     1573     +2.2%     -1.7%    -53.4%    27%
20-40%      4    +42.3%   +146.3%       -      50%
40%+        5     +0.0%     +0.0%    +86.1%    20%
tokens analysed: 1220 | helius credits today: 4015/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   98    27%     -6.9%   -13.1%   -99.7%
   -6%     20%   98    27%     -7.2%   -13.7%   -99.7%
   -6%     30%   98    23%     -8.1%   -14.3%   -99.7%
  -10%     12%   98    29%     -5.9%   -15.0%   -99.7%
  -10%     20%   98    30%     -6.5%   -16.6%   -99.7%
  -10%     30%   98    26%     -8.2%   -17.6%   -99.7%
  -15%     12%   98    31%     -6.7%   -17.7%   -99.7%
  -15%     20%   98    33%     -8.2%   -19.6%   -99.7%
  -15%     30%   98    28%    -11.6%   -21.4%   -99.8%
  -25%     12%   98    33%     -8.7%   -10.9%   -99.7%
  -25%     20%   98    36%    -12.2%   -28.2%   -99.8%
  -25%     30%   98    31%    -17.3%   -29.3%   -99.8%
  best so far: stop -10%, trail from +12% -> avg -5.9% per trade over n=98
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J             K             L
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-18 14:50   12-18 14:50   12-20 09:30   12-20 09:30   12-20 09:40   12-22 13:00   12-22 13:00
equity                       $382.50       $364.37       $500.00       $312.77       $407.39       $340.16       $485.67       $410.90       $359.26       $450.31       $442.13       $258.67
return                        -23.5%        -27.1%         +0.0%        -37.4%        -18.5%        -32.0%         -2.9%        -17.8%        -28.1%         -9.9%        -11.6%        -48.3%
closed trades                     69            48             0            60            14           126             5            39            43            28            22            58
win rate                         23%           23%             -           20%            0%           28%           20%           21%           28%           18%           27%           26%
avg net / trade                -7.1%        -12.8%             -        -15.3%        -28.9%        -11.5%        -28.9%         -9.7%        -15.1%         -7.1%        -11.0%        -21.8%
expectancy $/trade            $-1.70        $-2.80             -        $-3.12        $-6.62        $-1.25        $-2.87        $-2.22        $-3.31        $-1.74        $-2.63        $-4.16
max drawdown                  -33.5%        -33.7%          0.0%        -40.1%        -19.6%        -33.9%         -4.2%        -18.1%        -31.1%        -10.3%        -11.9%        -49.2%
open now                           0             2             0             0             0             2             0             1             4             1             0             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $382.50 (-23.5%) | cash $382.50 | open 0 | max drawdown -33.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 69 | win 16/69 (23%) | avg net -7.1% | realized $-117.50 | expectancy $-1.70/trade
exits: stop 51, trail 18
  (n=69 < 100: noise, not evidence)
last trades:
  2027         $20.67 -> $25.34 (+22.6%)  trail  0.7h
  WAR          $20.97 -> $2.90 (-86.2%)  stop  0.2h
  ASC          $20.90 -> $18.59 (-11.0%)  stop  1.2h
  CI           $19.88 -> $16.71 (-15.9%)  stop  0.5h
  NIFE         $19.72 -> $16.83 (-14.7%)  stop  0.1h
  warcoin      $19.72 -> $17.14 (-13.1%)  stop  0.1h
  SI           $19.45 -> $16.14 (-17.0%)  stop  0.5h
  FIDEL        $19.28 -> $16.08 (-16.6%)  stop  0.3h
signals skipped by the sizer/risk rules: already_traded_token 449, daily_loss_limit 190, cooldown_after_loss 13, max_open_positions 3

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $364.37 (-27.1%) | cash $328.85 | open 2 | max drawdown -33.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 48 | win 11/48 (23%) | avg net -12.8% | realized $-134.61 | expectancy $-2.80/trade
exits: stop 35, trail 13
  (n=48 < 100: noise, not evidence)
open:
  QUANT        cost $18.27  now $17.25 (-5.6%)  held 0.2h
  Anthropig    cost $18.27  now $18.27 (+0.0%)  held 0.0h
last trades:
  Hedwig       $17.62 -> $15.49 (-12.1%)  stop  0.1h
  BONNIE       $17.69 -> $40.64 (+129.7%)  trail  0.7h
  MEOWZILLA    $17.51 -> $20.55 (+17.4%)  trail  1.8h
  NIFE         $18.81 -> $16.50 (-12.3%)  stop  0.2h
  warcoin      $18.70 -> $20.22 (+8.2%)  trail  0.8h
  SUCHIR       $18.77 -> $15.34 (-18.2%)  stop  0.2h
  FIDEL        $18.60 -> $12.00 (-35.5%)  stop  0.2h
  SI           $18.27 -> $18.23 (-0.2%)  trail  1.0h
signals skipped by the sizer/risk rules: setup_rejected:lp_not_locked 143, setup_rejected:few_buyers_now 105, daily_loss_limit 63, setup_rejected:dumping_now 57, setup_rejected:sellers_dominate_now 51, setup_rejected:top10_concentrated 36, setup_rejected:volume_dried_up 12, setup_rejected:b_fresh 10, setup_rejected:rc_danger:Symbol Mismatch 5, setup_rejected:b_bundled 4, cooldown_after_loss 4, setup_rejected:rc_danger:Creator history of rugged tokens 2, setup_rejected:unknown:lp_lock 1, setup_rejected:rc_danger:Top 10 holders high ownership 1, already_traded_token 1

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
equity $340.16 (-32.0%) | cash $323.93 | open 2 | max drawdown -33.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 126 | win 35/126 (28%) | avg net -11.5% | realized $-158.05 | expectancy $-1.25/trade
exits: stop 89, trail 36, time 1
open:
  WLCCC        cost $9.02  now $8.41 (-6.8%)  held 5.4h
  FIDEL        cost $9.00  now $7.82 (-13.1%)  held 3.2h
last trades:
  NIFE         $8.95 -> $13.37 (+49.4%)  trail  0.8h
  warcoin      $9.15 -> $16.22 (+77.3%)  trail  0.7h
  CI           $9.24 -> $6.09 (-34.1%)  stop  0.7h
  SUCHIR       $9.15 -> $7.15 (-21.9%)  stop  0.3h
  WOJAK27      $9.16 -> $6.90 (-24.7%)  stop  1.7h
  SI           $9.06 -> $6.82 (-24.7%)  stop  1.3h
  USFF         $9.01 -> $0.00 (-100.0%)  stop  0.3h
  UGR          $9.01 -> $0.00 (-100.0%)  stop  0.3h
signals skipped by the sizer/risk rules: already_traded_token 1273, cooldown_after_loss 39, max_open_positions 1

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
equity $410.90 (-17.8%) | cash $391.27 | open 1 | max drawdown -18.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 39 | win 8/39 (21%) | avg net -9.7% | realized $-86.70 | expectancy $-2.22/trade
exits: stop 22, time 12, tp 5
  (n=39 < 100: noise, not evidence)
open:
  PAID         cost $22.03  now $19.63 (-10.9%)  held 35.5h
last trades:
  Pilly        $23.38 -> $19.72 (-15.7%)  stop  10.8h
  FCR          $23.02 -> $0.00 (-100.0%)  stop  1.5h
  OpiumBird    $21.74 -> $17.33 (-20.3%)  stop  10.0h
  LOOKSMAX     $21.82 -> $17.64 (-19.1%)  stop  0.2h
  UGR          $23.59 -> $31.90 (+35.2%)  tp  19.0h
  MEOWZILLA    $21.58 -> $17.68 (-18.1%)  stop  2.7h
  2027         $21.37 -> $17.75 (-16.9%)  stop  0.2h
  DOF          $21.39 -> $8.61 (-59.8%)  stop  2.0h
signals skipped by the sizer/risk rules: already_traded_token 1975, max_open_positions 20

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $359.26 (-28.1%) | cash $283.77 | open 4 | max drawdown -31.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 43 | win 12/43 (28%) | avg net -15.1% | realized $-142.40 | expectancy $-3.31/trade
exits: stop 22, time 13, tp 8
  (n=43 < 100: noise, not evidence)
open:
  USOV         cost $17.94  now $22.75 (+26.8%)  held 23.2h
  LMAO!        cost $18.55  now $17.32 (-6.6%)  held 10.9h
  QI           cost $18.52  now $15.99 (-13.6%)  held 9.4h
  UGR          cost $18.82  now $19.42 (+3.2%)  held 4.7h
last trades:
  FCR          $19.48 -> $13.84 (-29.0%)  stop  1.7h
  LOOKSMAX     $18.00 -> $13.82 (-23.2%)  stop  0.3h
  Punch        $17.79 -> $13.82 (-22.3%)  stop  1.3h
  MEOWZILLA    $17.58 -> $25.34 (+44.1%)  tp  1.8h
  DOF          $17.96 -> $28.13 (+56.6%)  tp  2.3h
  PAID         $18.07 -> $15.69 (-13.2%)  time  24.2h
  2027         $18.49 -> $26.18 (+41.6%)  tp  2.2h
  USFF         $18.84 -> $0.00 (-100.0%)  stop  1.7h
signals skipped by the sizer/risk rules: already_traded_token 1359, max_open_positions 48

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-20 09:40 UTC
================================================================
equity $450.31 (-9.9%) | cash $428.01 | open 1 | max drawdown -10.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 28 | win 5/28 (18%) | avg net -7.1% | realized $-48.79 | expectancy $-1.74/trade
exits: stop 18, time 6, tp 4
  (n=28 < 100: noise, not evidence)
open:
  WOJAK        cost $23.20  now $22.30 (-3.9%)  held 14.4h
last trades:
  Buttcoin     $24.25 -> $22.07 (-9.0%)  time  36.0h
  $1           $24.57 -> $19.40 (-21.0%)  stop  2.5h
  PRECIOUS     $24.17 -> $13.27 (-45.1%)  stop  0.2h
  Pilly        $24.31 -> $19.24 (-20.9%)  stop  10.0h
  OpiumBird    $23.51 -> $18.75 (-20.3%)  stop  10.0h
  MEOWZILLA    $23.27 -> $18.52 (-20.4%)  stop  6.7h
  2027         $22.97 -> $18.06 (-21.4%)  stop  3.0h
  Punch        $22.78 -> $18.21 (-20.1%)  stop  4.8h
signals skipped by the sizer/risk rules: already_traded_token 1532, max_open_positions 9

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $442.13 (-11.6%) | cash $442.13 | open 0 | max drawdown -11.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 22 | win 6/22 (27%) | avg net -11.0% | realized $-57.87 | expectancy $-2.63/trade
exits: stop 14, time 5, trail 2, breakeven 1
  (n=22 < 100: noise, not evidence)
last trades:
  baton        $24.57 -> $19.65 (-20.0%)  stop  31.2h
  fone         $24.38 -> $22.70 (-6.9%)  time  36.2h
  $1           $23.22 -> $18.57 (-20.0%)  stop  7.3h
  OpiumBird    $23.06 -> $29.75 (+29.0%)  trail  18.4h
  Punch        $23.32 -> $18.29 (-21.6%)  stop  34.3h
  UGR          $23.32 -> $4.33 (-81.5%)  stop  14.8h
  MEOWZILLA    $22.36 -> $17.63 (-21.1%)  stop  2.7h
  TROLL        $23.40 -> $25.82 (+10.3%)  time  36.2h
signals skipped by the sizer/risk rules: max_open_positions 5

================================================================
PAPER BOOK L: EU/US velocity breakout (08-22 UTC, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $258.67 (-48.3%) | cash $258.67 | open 0 | max drawdown -49.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 58 | win 15/58 (26%) | avg net -21.8% | realized $-241.33 | expectancy $-4.16/trade
exits: stop 41, trail 15, breakeven 2
  (n=58 < 100: noise, not evidence)
last trades:
  cubano       $15.90 -> $0.63 (-96.0%)  stop  0.2h
  NIFE         $15.14 -> $22.70 (+49.9%)  trail  0.8h
  MEOWZILLA    $15.52 -> $8.62 (-44.4%)  stop  0.3h
  SI           $15.52 -> $16.20 (+4.4%)  trail  1.5h
  USFF         $15.24 -> $0.00 (-100.0%)  stop  0.3h
  UGR          $15.24 -> $0.00 (-100.0%)  stop  0.3h
  FCR          $15.24 -> $0.00 (-100.0%)  stop  0.3h
  FIDEL        $15.35 -> $15.64 (+1.9%)  breakeven  2.2h
signals skipped by the sizer/risk rules: already_traded_token 387, daily_loss_limit 1

================================================================
HYPERLIQUID PERPS BOOK M: Hyperliquid Funding Carry (5L/5S dollar-neutral, 48h rebal)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-25 17:30 UTC
================================================================
equity $496.15 (-0.8%) | cash $492.14 | open 10 | funding $+16.72 | max drawdown -4.7%
ledger reconciles: YES
closed 7 | win 2/7 (29%) | avg net -2.16% | realized $-7.56
  (n=7 < 100: forward verification in progress)
open:
  LONG  INIT       $50.00  entry 0.24626 -> 0.21221 (+6.71, fnd +13.626)
  SHORT PUMP       $50.00  entry 0.003099 -> 0.003481 (-6.10, fnd +0.063)
  SHORT ZEC        $50.00  entry 798.06 -> 816.23 (-1.09, fnd +0.052)
  LONG  BIGTIME    $49.65  entry 0.004902 -> 0.004318 (-4.13, fnd +1.786)
  LONG  ONDO       $49.65  entry 0.15379 -> 0.14771 (-1.93, fnd +0.030)
  LONG  kPEPE      $49.65  entry 0.003806 -> 0.003759 (-0.54, fnd +0.070)
  LONG  ADA        $49.65  entry 0.12583 -> 0.12306 (-1.05, fnd +0.046)
  SHORT PONS       $49.65  entry 0.12409 -> 0.11709 (+2.82, fnd +0.023)
  SHORT CASHCAT    $49.65  entry 0.050594 -> 0.046584 (+3.96, fnd +0.026)
  SHORT USELESS    $49.65  entry 0.12332 -> 0.11013 (+5.34, fnd +0.034)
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
equity $530.23 (+6.0%) | cash $537.59 | open 4 | funding $-7.36 | max drawdown -5.2%
ledger reconciles: YES
closed 7 | win 6/7 (86%) | avg net +5.36% | realized $+37.84
  (n=7 < 100: forward verification in progress)
open:
  SHORT CHIP       $99.34  entry 0.021012 -> 0.019895 (+5.37, fnd +0.087)
  SHORT PUMP       $105.16  entry 0.00325 -> 0.003481 (-7.41, fnd +0.064)
  SHORT VVV        $106.73  entry 36.718 -> 38.114 (-4.04, fnd +0.019)
  SHORT CC         $106.80  entry 0.095098 -> 0.096236 (-1.28, fnd +0.003)
last trades:
  [S] MOVE       +4.20 (+4.2%)  tp
  [L] INIT       +14.37 (+14.1%)  tp
  [S] USELESS    +12.43 (+12.4%)  tp
  [S] XMR        +4.14 (+4.2%)  time
  [S] TAO        +0.49 (+0.5%)  time
  [L] INIT       +13.74 (+13.0%)  tp
  [L] ZRO        -11.53 (-10.8%)  stop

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
