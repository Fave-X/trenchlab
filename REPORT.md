# TrenchLab report

Updated: 2026-12-22 03:52 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           45524
passed SCOUT         91
  killed by SCORE    9
  killed by AUDIT    43
FINAL PASS           39

top kill reasons at first sighting (a pool can have several):
  too_young                    44742
  few_unique_buyers            43155
  liquidity_low                42296
  volume_below_liquidity       33570
  sells_dominate               13531
  wash_churn                   12540
  overheated                    4915
  missing                       1522
  too_old                        497
  coresight_call                  56

OUTCOMES (median price change from first sighting / first pass; 2974 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   39    +1.5%    -8.6%   -47.1%   -79.0%    51%
SCOUT PASS, killed later     52   +12.2%   +27.5%   -21.6%   -53.6%    60%
KILLED (tracked)           5101    +2.9%    -0.8%   -62.1%    -0.0%    25%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     164    -12.6%       -      11%
coresight_call                 55     -7.6%   +478.4%     7%
wash_churn                     22    -51.0%       -      18%
overheated                     16    -72.4%       -      25%
too_old                        11     -1.8%    +44.8%     0%
liquidity_low                  10     +0.0%    -69.7%     0%
volume_below_liquidity          7     +7.6%    -99.8%    57%
sells_dominate                  2    -48.6%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        41    -54.2%    -99.5%    68%
70-79      34    -64.6%    -75.9%    59%
60-69      11     -3.9%    -55.6%     9%
<60         5    -18.8%    -53.6%    40%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      432     +7.6%    -40.4%    -55.9%    34%
<15%      241    +15.5%     +0.7%     +4.7%    15%
15-30%      2    -15.9%    +37.7%    -44.7%     0%
30%+        8     +1.1%     -3.7%       -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      392     +1.2%     -9.7%    -21.7%    34%
<20%      257    +22.6%     -1.2%     -0.1%    20%
20%+       34    +19.4%     -3.7%       -       3%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      679     +8.6%     -7.8%    -21.7%    27%
20-40%      2   +257.5%   +257.5%       -       0%
40%+        2     +0.0%     +0.0%       -       0%
tokens analysed: 599 | helius credits today: 1185/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   39    26%     -5.7%   -12.4%   -99.2%
   -6%     20%   39    26%     -5.7%   -12.4%   -99.2%
   -6%     30%   39    21%     -7.0%   -14.3%   -99.2%
  -10%     12%   39    28%     -5.9%   -14.8%   -99.2%
  -10%     20%   39    28%     -6.6%   -16.4%   -99.2%
  -10%     30%   39    21%     -8.6%   -18.0%   -99.2%
  -15%     12%   39    31%     -5.9%   -19.0%   -99.2%
  -15%     20%   39    31%     -7.0%   -20.3%   -99.2%
  -15%     30%   39    23%     -9.9%   -20.5%   -99.2%
  -25%     12%   39    33%    -10.0%   -10.5%   -99.3%
  -25%     20%   39    33%    -13.9%   -28.3%   -99.8%
  -25%     30%   39    26%    -19.8%   -30.0%   -99.8%
  best so far: stop -6%, trail from +12% -> avg -5.7% per trade over n=39
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-18 14:50   12-18 14:50   12-20 09:30   12-20 09:30   12-20 09:40
equity                       $469.47       $421.58       $500.00       $370.69       $446.18       $464.45       $494.22       $482.73       $479.95       $475.96
return                         -6.1%        -15.7%         +0.0%        -25.9%        -10.8%         -7.1%         -1.2%         -3.5%         -4.0%         -4.8%
closed trades                     27            22             0            40             7            41             1            10             8             7
win rate                         22%           23%             -           18%            0%           29%            0%           20%           38%           14%
avg net / trade                -3.4%        -15.2%             -        -14.6%        -32.1%         -6.2%        -57.8%         -4.6%         -9.6%        -16.6%
expectancy $/trade            $-1.06        $-3.56             -        $-3.23        $-7.69        $-0.88        $-5.78        $-1.15        $-2.47        $-4.10
max drawdown                  -24.1%        -20.2%          0.0%        -28.5%        -12.0%        -19.1%         -1.9%         -3.8%         -8.7%         -5.5%
open now                           1             0             0             0             0             1             0             4             5             3
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $469.47 (-6.1%) | cash $447.63 | open 1 | max drawdown -24.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 27 | win 6/27 (22%) | avg net -3.4% | realized $-28.58 | expectancy $-1.06/trade
exits: stop 19, trail 8
  (n=27 < 100: noise, not evidence)
open:
  Pilly        cost $23.79  now $21.85 (-8.2%)  held 0.2h
last trades:
  Cheese       $21.84 -> $36.57 (+67.5%)  trail  0.7h
  SOLC         $22.58 -> $39.12 (+73.2%)  trail  0.7h
  SPEPE        $23.41 -> $47.96 (+104.9%)  trail  1.0h
  BANTHROPIC   $24.64 -> $21.44 (-13.0%)  stop  1.0h
  MYSANTA      $24.47 -> $28.80 (+17.7%)  trail  0.8h
  CC           $24.69 -> $17.93 (-27.4%)  stop  0.2h
  Cheesemas    $24.35 -> $9.48 (-61.1%)  stop  0.2h
  CLANKER      $23.61 -> $22.83 (-3.3%)  trail  3.0h
signals skipped by the sizer/risk rules: already_traded_token 118, daily_loss_limit 50, cooldown_after_loss 6, max_open_positions 2

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $421.58 (-15.7%) | cash $421.58 | open 0 | max drawdown -20.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 22 | win 5/22 (23%) | avg net -15.2% | realized $-78.42 | expectancy $-3.56/trade
exits: stop 17, trail 5
  (n=22 < 100: noise, not evidence)
last trades:
  SANTABALLS   $22.08 -> $19.72 (-10.7%)  stop  1.0h
  SCLAUDE      $22.10 -> $23.61 (+6.9%)  trail  1.2h
  DAUGHTER     $22.18 -> $19.46 (-12.3%)  stop  0.3h
  SPEPE        $22.04 -> $19.72 (-10.5%)  stop  0.7h
  BANTHROPIC   $21.92 -> $17.80 (-18.8%)  stop  0.7h
  Cheesemas    $21.72 -> $17.06 (-21.4%)  stop  0.2h
  CC           $21.48 -> $18.36 (-14.5%)  stop  0.2h
  SOLC         $21.33 -> $16.34 (-23.4%)  stop  0.5h
signals skipped by the sizer/risk rules: setup_rejected:lp_not_locked 50, setup_rejected:few_buyers_now 36, setup_rejected:sellers_dominate_now 24, daily_loss_limit 24, setup_rejected:dumping_now 19, setup_rejected:b_fresh 10, setup_rejected:top10_concentrated 9, setup_rejected:volume_dried_up 8, setup_rejected:b_bundled 4, cooldown_after_loss 3, setup_rejected:unknown:lp_lock 1, already_traded_token 1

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
equity $370.69 (-25.9%) | cash $370.69 | open 0 | max drawdown -28.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 40 | win 7/40 (18%) | avg net -14.6% | realized $-129.31 | expectancy $-3.23/trade
exits: stop 30, trail 9, time 1
  (n=40 < 100: noise, not evidence)
last trades:
  Hoppy        $18.97 -> $45.19 (+138.2%)  trail  1.2h
  SLOP         $20.14 -> $14.79 (-26.5%)  stop  0.2h
  Pablito      $20.28 -> $14.06 (-30.7%)  stop  0.8h
  MIRIN        $19.70 -> $16.23 (-17.6%)  stop  0.3h
  Pickles      $19.53 -> $15.09 (-22.8%)  stop  1.2h
  DEDZO        $19.30 -> $14.99 (-22.3%)  stop  0.3h
  Xeet         $19.09 -> $14.68 (-23.1%)  stop  0.3h
  CEPE         $18.87 -> $12.20 (-35.3%)  stop  0.3h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 51

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $446.18 (-10.8%) | cash $446.18 | open 0 | max drawdown -12.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 7 | win 0/7 (0%) | avg net -32.1% | realized $-53.82 | expectancy $-7.69/trade
exits: stop 6, trail 1
  (n=7 < 100: noise, not evidence)
last trades:
  PUSHUP98     $25.00 -> $23.92 (-4.3%)  trail  0.3h
  REVV         $24.95 -> $20.38 (-18.3%)  stop  0.2h
  PQC          $24.72 -> $20.91 (-15.4%)  stop  0.3h
  KING         $24.53 -> $14.25 (-41.9%)  stop  0.8h
  REINAI       $24.01 -> $0.90 (-96.3%)  stop  0.2h
  Pablito      $22.86 -> $15.85 (-30.7%)  stop  0.8h
  MIRIN        $22.51 -> $18.55 (-17.6%)  stop  0.3h
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 73, cs_e:bundler_high 7, cs_e:unknown:lp_lock 1, cs_e:top10_high 1, cs_e:top10_concentrated 1, cs_e:lp_not_locked 1

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $464.45 (-7.1%) | cash $452.32 | open 1 | max drawdown -19.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 41 | win 12/41 (29%) | avg net -6.2% | realized $-36.08 | expectancy $-0.88/trade
exits: stop 28, trail 12, time 1
  (n=41 < 100: noise, not evidence)
open:
  Pilly        cost $11.60  now $12.13 (+4.6%)  held 0.7h
last trades:
  SPEPE        $10.42 -> $21.30 (+104.4%)  trail  1.0h
  BANTHROPIC   $10.66 -> $41.00 (+284.6%)  trail  2.5h
  MYSANTA      $11.42 -> $13.41 (+17.4%)  trail  0.8h
  CTOLY        $11.47 -> $5.82 (-49.2%)  stop  0.2h
  CC           $11.33 -> $12.34 (+8.9%)  trail  1.0h
  Cheesemas    $11.33 -> $19.46 (+71.7%)  trail  1.3h
  BTCC         $11.56 -> $8.75 (-24.3%)  stop  0.5h
  CLANKER      $11.49 -> $15.88 (+38.2%)  trail  0.5h
signals skipped by the sizer/risk rules: already_traded_token 444, cooldown_after_loss 13

================================================================
PAPER BOOK G: CoreSight Tier 1/5 clean (wide -25% stop, +50% trail)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $494.22 (-1.2%) | cash $494.22 | open 0 | max drawdown -1.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 0/1 (0%) | avg net -57.8% | realized $-5.78 | expectancy $-5.78/trade
exits: stop 1
  (n=1 < 100: noise, not evidence)
last trades:
  MIRIN        $10.00 -> $4.22 (-57.8%)  stop  2.3h
signals skipped by the sizer/risk rules: cs_g:tier_2_excluded 26, cs_g:liquidity_too_low 20, cs_g:tier_3_excluded 4

================================================================
PAPER BOOK H: Mature survivor rotation (age >= 24h, liq >= $100k, fixed TP +35%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $482.73 (-3.5%) | cash $390.65 | open 4 | max drawdown -3.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 10 | win 2/10 (20%) | avg net -4.6% | realized $-11.46 | expectancy $-1.15/trade
exits: stop 6, tp 2, time 2
  (n=10 < 100: noise, not evidence)
open:
  mihao        cost $24.50  now $23.79 (-2.9%)  held 15.5h
  testicle     cost $24.63  now $21.26 (-13.7%)  held 6.0h
  WhiteWhale   cost $24.57  now $22.84 (-7.0%)  held 5.5h
  BANTHROPIC   cost $24.19  now $24.19 (+0.0%)  held 0.0h
last trades:
  LAURA        $24.75 -> $20.93 (-15.4%)  stop  3.3h
  TWO          $24.78 -> $34.08 (+37.5%)  tp  12.3h
  AgenC        $25.00 -> $21.13 (-15.5%)  stop  24.3h
  Rings        $24.54 -> $33.37 (+36.0%)  tp  11.3h
  neet         $24.74 -> $20.97 (-15.2%)  stop  17.2h
  CLAUDIA      $24.84 -> $22.19 (-10.7%)  time  36.0h
  SOLC         $24.47 -> $19.39 (-20.8%)  stop  0.2h
  STONK        $24.93 -> $22.03 (-11.6%)  time  36.0h
signals skipped by the sizer/risk rules: already_traded_token 414, max_open_positions 9

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $479.95 (-4.0%) | cash $361.44 | open 5 | max drawdown -8.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 8 | win 3/8 (38%) | avg net -9.6% | realized $-19.79 | expectancy $-2.47/trade
exits: time 4, stop 3, tp 1
  (n=8 < 100: noise, not evidence)
open:
  Rings        cost $23.26  now $28.64 (+23.1%)  held 13.2h
  STONK        cost $23.36  now $22.64 (-3.1%)  held 12.9h
  WhiteWhale   cost $24.07  now $19.27 (-19.9%)  held 6.0h
  baton        cost $24.08  now $23.71 (-1.5%)  held 3.0h
  SOLC         cost $24.00  now $24.26 (+1.1%)  held 2.2h
last trades:
  LAMPORT      $24.96 -> $19.21 (-23.1%)  stop  2.8h
  USFF         $25.00 -> $1.96 (-92.1%)  stop  19.3h
  AgenC        $25.00 -> $21.35 (-14.6%)  time  24.2h
  TWO          $24.88 -> $29.00 (+16.6%)  time  24.0h
  GTFS         $24.88 -> $28.24 (+13.5%)  time  24.0h
  CLAUDIA      $24.84 -> $22.58 (-9.1%)  time  24.2h
  BANTHROPIC   $23.66 -> $16.48 (-30.4%)  stop  2.2h
  testicle     $23.42 -> $38.03 (+62.4%)  tp  6.8h
signals skipped by the sizer/risk rules: already_traded_token 301, max_open_positions 38

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-20 09:40 UTC
================================================================
equity $475.96 (-4.8%) | cash $399.23 | open 3 | max drawdown -5.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 7 | win 1/7 (14%) | avg net -16.6% | realized $-28.72 | expectancy $-4.10/trade
exits: stop 5, time 2
  (n=7 < 100: noise, not evidence)
open:
  CATE         cost $24.27  now $21.99 (-9.4%)  held 30.9h
  Rings        cost $23.98  now $30.94 (+29.0%)  held 13.5h
  BANTHROPIC   cost $23.80  now $23.80 (+0.0%)  held 0.0h
last trades:
  LAMPORT      $25.00 -> $18.30 (-26.8%)  stop  3.0h
  JOB          $25.00 -> $19.96 (-20.2%)  stop  11.2h
  LAURA        $24.68 -> $19.20 (-22.2%)  stop  17.0h
  AgenC        $25.00 -> $19.65 (-21.4%)  stop  30.3h
  TWO          $24.80 -> $26.31 (+6.1%)  time  36.0h
  CLAUDIA      $24.87 -> $22.21 (-10.7%)  time  36.0h
  SOLC         $24.10 -> $19.09 (-20.8%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 420, max_open_positions 9

CORESIGHT ARCHIVE (847 calls archived, 847 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             847   847     1.46x    32%     7%
tier 1                   173   173     1.49x    35%     8%
tier 2                   458   458     1.46x    29%     5%
tier 3                   161   161     1.34x    34%     9%
tier 5                    55    55     1.67x    40%     9%
bundler 0%               179   179     1.49x    35%     8%
bundler >0-20%           163   163     1.46x    31%     4%
bundler >20%             505   505     1.44x    31%     7%
smart money 0            267   267     1.49x    33%     9%
smart money 1-4          274   274     1.41x    29%     5%
smart money 5+           306   306     1.51x    34%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
