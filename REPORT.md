# TrenchLab report

Updated: 2026-12-21 04:42 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           38474
passed SCOUT         78
  killed by SCORE    8
  killed by AUDIT    38
FINAL PASS           32

top kill reasons at first sighting (a pool can have several):
  too_young                    37769
  few_unique_buyers            36447
  liquidity_low                35717
  volume_below_liquidity       28255
  sells_dominate               11508
  wash_churn                   10714
  overheated                    4147
  missing                       1319
  too_old                        464
  coresight_call                  50

OUTCOMES (median price change from first sighting / first pass; 2461 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   32    -1.0%   -12.0%   -50.7%   -75.8%    44%
SCOUT PASS, killed later     46   +12.4%   +28.8%   -20.2%   -20.6%    61%
KILLED (tracked)           4268    +3.1%    -0.7%   -56.6%    -0.0%    25%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     138     -2.7%       -       9%
coresight_call                 49     -3.0%   +478.4%     6%
wash_churn                     17    -90.6%       -      24%
overheated                     12    -72.4%       -      17%
too_old                        11     -1.8%    +44.8%     0%
liquidity_low                   9     +0.0%    -69.7%     0%
volume_below_liquidity          7     +7.6%    -99.8%    57%
sells_dominate                  2    -48.6%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        37    -54.2%    -99.6%    57%
70-79      29    -71.8%    -75.9%    62%
60-69       8     +5.9%    -29.4%    12%
<60         4     -7.9%     +5.1%    50%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      367     +9.9%    -40.6%    -54.7%    34%
<15%      209    +18.7%     +0.9%     +4.7%    12%
15-30%      2    -15.9%    +37.7%    -44.7%     0%
30%+        7    +12.8%     +1.1%       -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      331     +4.2%     -9.7%    -17.7%    34%
<20%      225    +23.0%     -1.2%    -24.4%    17%
20%+       29    +20.2%     +1.1%       -       3%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      581    +12.2%     -7.6%    -19.0%    26%
20-40%      2   +257.5%   +257.5%       -       0%
40%+        2     +0.0%     +0.0%       -       0%
tokens analysed: 516 | helius credits today: 2126/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   32    25%     -7.0%   -12.8%   -99.2%
   -6%     20%   32    25%     -7.0%   -12.8%   -99.2%
   -6%     30%   32    19%     -8.4%   -14.4%   -99.2%
  -10%     12%   32    28%     -7.2%   -16.1%   -99.2%
  -10%     20%   32    28%     -8.1%   -18.3%   -99.2%
  -10%     30%   32    19%    -10.5%   -19.5%   -99.2%
  -15%     12%   32    31%     -7.5%   -20.3%   -99.2%
  -15%     20%   32    31%     -8.3%   -20.4%   -99.2%
  -15%     30%   32    22%    -11.8%   -21.5%   -99.2%
  -25%     12%   32    34%    -12.5%   -28.1%   -99.3%
  -25%     20%   32    34%    -16.4%   -29.0%   -99.8%
  -25%     30%   32    25%    -23.5%   -31.4%   -99.8%
  best so far: stop -6%, trail from +12% -> avg -7.0% per trade over n=32
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-18 14:50   12-18 14:50   12-20 09:30   12-20 09:30   12-20 09:40
equity                       $468.15       $443.51       $500.00       $393.99       $450.14       $419.14       $500.00       $492.39       $507.08       $484.32
return                         -6.4%        -11.3%         +0.0%        -21.2%        -10.0%        -16.2%         +0.0%         -1.5%         +1.4%         -3.1%
closed trades                     21            16             0            35             6            30             0             4             1             2
win rate                         19%           31%             -           20%            0%           20%             -           25%            0%            0%
avg net / trade                -5.3%        -14.7%             -        -13.2%        -34.5%        -21.8%             -         -2.0%        -23.1%        -23.5%
expectancy $/trade            $-1.52        $-3.53             -        $-3.03        $-8.31        $-2.63             -        $-0.50        $-5.75        $-5.87
max drawdown                  -24.1%        -16.6%          0.0%        -27.0%        -11.2%        -18.5%          0.0%         -2.7%         -1.5%         -3.3%
open now                           0             1             0             0             0             3             0             4             5             5
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $468.15 (-6.4%) | cash $468.15 | open 0 | max drawdown -24.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 21 | win 4/21 (19%) | avg net -5.3% | realized $-31.85 | expectancy $-1.52/trade
exits: stop 16, trail 5
  (n=21 < 100: noise, not evidence)
last trades:
  OSTR         $23.78 -> $19.50 (-18.0%)  stop  0.3h
  INSTAR       $23.78 -> $21.27 (-10.6%)  stop  0.8h
  Claudn't     $23.44 -> $23.12 (-1.4%)  trail  0.7h
  DOGEMAS      $23.42 -> $0.84 (-96.4%)  stop  0.5h
  Dariowa      $22.29 -> $19.32 (-13.3%)  stop  0.2h
  SCLAUDE      $22.14 -> $16.11 (-27.2%)  stop  0.3h
  Cheese       $21.84 -> $36.57 (+67.5%)  trail  0.7h
  SOLC         $22.58 -> $39.12 (+73.2%)  trail  0.7h
signals skipped by the sizer/risk rules: already_traded_token 87, daily_loss_limit 50, cooldown_after_loss 6, max_open_positions 2

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $443.51 (-11.3%) | cash $421.33 | open 1 | max drawdown -16.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 16 | win 5/16 (31%) | avg net -14.7% | realized $-56.49 | expectancy $-3.53/trade
exits: stop 11, trail 5
  (n=16 < 100: noise, not evidence)
open:
  DAUGHTER     cost $22.18  now $22.18 (+0.0%)  held 0.0h
last trades:
  AgenX        $23.94 -> $10.83 (-54.8%)  stop  0.2h
  tip          $23.28 -> $20.14 (-13.5%)  stop  0.2h
  Santa        $23.13 -> $18.98 (-18.0%)  stop  0.3h
  CLAV         $22.92 -> $8.98 (-60.8%)  stop  0.2h
  SixM         $22.22 -> $19.45 (-12.5%)  stop  0.3h
  INUTILITY    $22.21 -> $24.91 (+12.2%)  trail  3.7h
  SANTABALLS   $22.08 -> $19.72 (-10.7%)  stop  1.0h
  SCLAUDE      $22.10 -> $23.61 (+6.9%)  trail  1.2h
signals skipped by the sizer/risk rules: setup_rejected:few_buyers_now 34, daily_loss_limit 24, setup_rejected:lp_not_locked 19, setup_rejected:sellers_dominate_now 12, setup_rejected:dumping_now 11, setup_rejected:b_fresh 10, setup_rejected:top10_concentrated 9, setup_rejected:volume_dried_up 8, setup_rejected:unknown:lp_lock 1, cooldown_after_loss 1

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
equity $393.99 (-21.2%) | cash $393.99 | open 0 | max drawdown -27.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 35 | win 7/35 (20%) | avg net -13.2% | realized $-106.01 | expectancy $-3.03/trade
exits: stop 25, trail 9, time 1
  (n=35 < 100: noise, not evidence)
last trades:
  RATTLE       $20.14 -> $29.82 (+48.1%)  trail  1.7h
  Pincer1      $20.40 -> $14.99 (-26.5%)  stop  0.1h
  NIKUMARU     $20.13 -> $19.33 (-4.0%)  time  12.0h
  ROOTBIT      $20.09 -> $16.83 (-16.2%)  stop  0.2h
  REINAI       $19.93 -> $0.74 (-96.3%)  stop  0.2h
  Hoppy        $18.97 -> $45.19 (+138.2%)  trail  1.2h
  SLOP         $20.14 -> $14.79 (-26.5%)  stop  0.2h
  Pablito      $20.28 -> $14.06 (-30.7%)  stop  0.8h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 48

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $450.14 (-10.0%) | cash $450.14 | open 0 | max drawdown -11.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 6 | win 0/6 (0%) | avg net -34.5% | realized $-49.86 | expectancy $-8.31/trade
exits: stop 5, trail 1
  (n=6 < 100: noise, not evidence)
last trades:
  PUSHUP98     $25.00 -> $23.92 (-4.3%)  trail  0.3h
  REVV         $24.95 -> $20.38 (-18.3%)  stop  0.2h
  PQC          $24.72 -> $20.91 (-15.4%)  stop  0.3h
  KING         $24.53 -> $14.25 (-41.9%)  stop  0.8h
  REINAI       $24.01 -> $0.90 (-96.3%)  stop  0.2h
  Pablito      $22.86 -> $15.85 (-30.7%)  stop  0.8h
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 67, cs_e:bundler_high 7, cs_e:unknown:lp_lock 1, cs_e:top10_high 1, cs_e:top10_concentrated 1

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $419.14 (-16.2%) | cash $388.86 | open 3 | max drawdown -18.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 30 | win 6/30 (20%) | avg net -21.8% | realized $-78.79 | expectancy $-2.63/trade
exits: stop 24, trail 6
  (n=30 < 100: noise, not evidence)
open:
  SAKURA       cost $11.28  now $10.95 (-3.0%)  held 11.4h
  SOLC         cost $10.54  now $8.80 (-16.5%)  held 0.4h
  PEARL        cost $10.53  now $10.53 (+0.0%)  held 0.0h
last trades:
  SANTABALLS   $12.11 -> $9.03 (-25.4%)  stop  4.0h
  DOGEMAS      $11.64 -> $0.39 (-96.6%)  stop  0.5h
  CA           $11.36 -> $7.92 (-30.3%)  stop  0.8h
  GOOSE        $11.29 -> $5.45 (-51.7%)  stop  0.2h
  SixM         $11.28 -> $8.69 (-23.0%)  stop  0.3h
  P27          $11.34 -> $0.00 (-100.0%)  stop  11.3h
  SCLAUDE      $11.08 -> $8.37 (-24.5%)  stop  0.6h
  Dariowa      $11.08 -> $3.90 (-64.8%)  stop  3.1h
signals skipped by the sizer/risk rules: already_traded_token 245, cooldown_after_loss 13

================================================================
PAPER BOOK G: CoreSight Tier 1/5 clean (wide -25% stop, +50% trail)
  pricing: - | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
signals skipped by the sizer/risk rules: cs_g:tier_2_excluded 24, cs_g:liquidity_too_low 17, cs_g:tier_3_excluded 2

================================================================
PAPER BOOK H: Mature survivor rotation (age >= 24h, liq >= $100k, fixed TP +35%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $492.39 (-1.5%) | cash $398.47 | open 4 | max drawdown -2.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 4 | win 1/4 (25%) | avg net -2.0% | realized $-2.02 | expectancy $-0.50/trade
exits: stop 3, tp 1
  (n=4 < 100: noise, not evidence)
open:
  AgenC        cost $25.00  now $22.93 (-8.3%)  held 19.2h
  CLAUDIA      cost $24.84  now $23.74 (-4.4%)  held 17.7h
  STONK        cost $24.93  now $23.46 (-5.9%)  held 15.2h
  neet         cost $24.74  now $23.78 (-3.9%)  held 1.2h
last trades:
  LAMPORT      $25.00 -> $21.24 (-15.0%)  stop  1.5h
  JOB          $24.83 -> $21.10 (-15.0%)  stop  9.2h
  LAURA        $24.75 -> $20.93 (-15.4%)  stop  3.3h
  TWO          $24.78 -> $34.08 (+37.5%)  tp  12.3h
signals skipped by the sizer/risk rules: already_traded_token 189, max_open_positions 6

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $507.08 (+1.4%) | cash $369.65 | open 5 | max drawdown -1.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 0/1 (0%) | avg net -23.1% | realized $-5.75 | expectancy $-5.75/trade
exits: stop 1
  (n=1 < 100: noise, not evidence)
open:
  AgenC        cost $25.00  now $22.93 (-8.3%)  held 19.2h
  USFF         cost $25.00  now $32.87 (+31.5%)  held 19.2h
  TWO          cost $24.88  now $30.13 (+21.1%)  held 17.9h
  GTFS         cost $24.88  now $27.31 (+9.8%)  held 17.9h
  CLAUDIA      cost $24.84  now $24.20 (-2.6%)  held 15.9h
last trades:
  LAMPORT      $24.96 -> $19.21 (-23.1%)  stop  2.8h
signals skipped by the sizer/risk rules: already_traded_token 141, max_open_positions 38

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-20 09:40 UTC
================================================================
equity $484.32 (-3.1%) | cash $364.64 | open 5 | max drawdown -3.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 2 | win 0/2 (0%) | avg net -23.5% | realized $-11.74 | expectancy $-5.87/trade
exits: stop 2
  (n=2 < 100: noise, not evidence)
open:
  AgenC        cost $25.00  now $22.73 (-9.1%)  held 19.0h
  TWO          cost $24.80  now $30.03 (+21.1%)  held 17.9h
  CLAUDIA      cost $24.87  now $23.77 (-4.4%)  held 17.7h
  LAURA        cost $24.68  now $20.21 (-18.1%)  held 9.1h
  CATE         cost $24.27  now $22.94 (-5.5%)  held 7.7h
last trades:
  LAMPORT      $25.00 -> $18.30 (-26.8%)  stop  3.0h
  JOB          $25.00 -> $19.96 (-20.2%)  stop  11.2h
signals skipped by the sizer/risk rules: already_traded_token 219, max_open_positions 3

CORESIGHT ARCHIVE (839 calls archived, 839 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             839   839     1.46x    32%     7%
tier 1                   172   172     1.49x    35%     8%
tier 2                   456   456     1.46x    29%     5%
tier 3                   159   159     1.34x    34%     9%
tier 5                    52    52     1.71x    40%    10%
bundler 0%               178   178     1.48x    34%     8%
bundler >0-20%           162   162     1.47x    31%     4%
bundler >20%             499   499     1.44x    31%     7%
smart money 0            263   263     1.49x    33%     9%
smart money 1-4          271   271     1.40x    28%     5%
smart money 5+           305   305     1.52x    34%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
