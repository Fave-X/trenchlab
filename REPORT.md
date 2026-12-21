# TrenchLab report

Updated: 2026-12-21 08:02 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           39465
passed SCOUT         80
  killed by SCORE    9
  killed by AUDIT    38
FINAL PASS           33

top kill reasons at first sighting (a pool can have several):
  too_young                    38750
  few_unique_buyers            37371
  liquidity_low                36646
  volume_below_liquidity       29014
  sells_dominate               11816
  wash_churn                   11012
  overheated                    4253
  missing                       1330
  too_old                        467
  coresight_call                  50

OUTCOMES (median price change from first sighting / first pass; 2536 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   33    +1.1%   -10.7%   -54.2%   -75.8%    42%
SCOUT PASS, killed later     47   +12.3%   +28.2%   -20.2%   -20.6%    60%
KILLED (tracked)           4410    +3.5%    -0.7%   -56.7%    -0.0%    25%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     146     +1.1%       -       9%
coresight_call                 49     -3.0%   +478.4%     6%
wash_churn                     17    -90.6%       -      24%
overheated                     14    -72.4%       -      14%
too_old                        11     -1.8%    +44.8%     0%
liquidity_low                   9     +0.0%    -69.7%     0%
volume_below_liquidity          7     +7.6%    -99.8%    57%
sells_dominate                  2    -48.6%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        38    -61.2%    -99.6%    55%
70-79      29    -68.2%    -75.9%    62%
60-69       8     +5.9%    -29.4%    12%
<60         5    -18.8%     +5.1%    40%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      381    +11.0%    -40.6%    -53.6%    33%
<15%      218    +17.3%     +1.5%     +4.7%    15%
15-30%      2    -15.9%    +37.7%    -44.7%     0%
30%+        7    +12.8%     +1.1%       -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      341     +4.2%    -11.8%    -19.0%    33%
<20%      238    +23.0%     -0.1%    -24.4%    18%
20%+       29    +20.2%     +1.1%       -       3%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      604    +12.2%     -7.4%    -20.3%    26%
20-40%      2   +257.5%   +257.5%       -       0%
40%+        2     +0.0%     +0.0%       -       0%
tokens analysed: 537 | helius credits today: 3680/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   33    27%     -3.1%   -12.4%   -99.2%
   -6%     20%   33    27%     -3.1%   -12.4%   -99.2%
   -6%     30%   33    21%     -4.5%   -14.4%   -99.2%
  -10%     12%   33    30%     -3.2%   -15.8%   -99.2%
  -10%     20%   33    30%     -4.1%   -17.7%   -99.2%
  -10%     30%   33    21%     -6.4%   -19.0%   -99.2%
  -15%     12%   33    33%     -3.5%   -20.3%   -99.2%
  -15%     20%   33    33%     -4.4%   -20.4%   -99.2%
  -15%     30%   33    24%     -7.7%   -21.1%   -99.2%
  -25%     12%   33    36%     -8.4%   -28.0%   -99.3%
  -25%     20%   33    36%    -12.2%   -28.7%   -99.8%
  -25%     30%   33    27%    -19.1%   -30.3%   -99.8%
  best so far: stop -6%, trail from +12% -> avg -3.1% per trade over n=33
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-18 14:50   12-18 14:50   12-20 09:30   12-20 09:30   12-20 09:40
equity                       $497.75       $440.79       $500.00       $393.99       $450.14       $429.49       $500.00       $490.71       $476.47       $484.33
return                         -0.5%        -11.8%         +0.0%        -21.2%        -10.0%        -14.1%         +0.0%         -1.9%         -4.7%         -3.1%
closed trades                     21            17             0            35             6            32             0             4             2             2
win rate                         19%           29%             -           20%            0%           19%             -           25%            0%            0%
avg net / trade                -5.3%        -14.5%             -        -13.2%        -34.5%        -21.5%             -         -2.0%        -57.6%        -23.5%
expectancy $/trade            $-1.52        $-3.48             -        $-3.03        $-8.31        $-2.57             -        $-0.50       $-14.40        $-5.87
max drawdown                  -24.1%        -16.6%          0.0%        -27.0%        -11.2%        -19.1%          0.0%         -2.7%         -6.7%         -3.3%
open now                           1             0             0             0             0             2             0             5             4             5
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $497.75 (-0.5%) | cash $444.74 | open 1 | max drawdown -24.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 21 | win 4/21 (19%) | avg net -5.3% | realized $-31.85 | expectancy $-1.52/trade
exits: stop 16, trail 5
  (n=21 < 100: noise, not evidence)
open:
  SPEPE        cost $23.41  now $53.01 (+126.4%)  held 0.7h
last trades:
  OSTR         $23.78 -> $19.50 (-18.0%)  stop  0.3h
  INSTAR       $23.78 -> $21.27 (-10.6%)  stop  0.8h
  Claudn't     $23.44 -> $23.12 (-1.4%)  trail  0.7h
  DOGEMAS      $23.42 -> $0.84 (-96.4%)  stop  0.5h
  Dariowa      $22.29 -> $19.32 (-13.3%)  stop  0.2h
  SCLAUDE      $22.14 -> $16.11 (-27.2%)  stop  0.3h
  Cheese       $21.84 -> $36.57 (+67.5%)  trail  0.7h
  SOLC         $22.58 -> $39.12 (+73.2%)  trail  0.7h
signals skipped by the sizer/risk rules: already_traded_token 95, daily_loss_limit 50, cooldown_after_loss 6, max_open_positions 2

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $440.79 (-11.8%) | cash $440.79 | open 0 | max drawdown -16.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 17 | win 5/17 (29%) | avg net -14.5% | realized $-59.21 | expectancy $-3.48/trade
exits: stop 12, trail 5
  (n=17 < 100: noise, not evidence)
last trades:
  tip          $23.28 -> $20.14 (-13.5%)  stop  0.2h
  Santa        $23.13 -> $18.98 (-18.0%)  stop  0.3h
  CLAV         $22.92 -> $8.98 (-60.8%)  stop  0.2h
  SixM         $22.22 -> $19.45 (-12.5%)  stop  0.3h
  INUTILITY    $22.21 -> $24.91 (+12.2%)  trail  3.7h
  SANTABALLS   $22.08 -> $19.72 (-10.7%)  stop  1.0h
  SCLAUDE      $22.10 -> $23.61 (+6.9%)  trail  1.2h
  DAUGHTER     $22.18 -> $19.46 (-12.3%)  stop  0.3h
signals skipped by the sizer/risk rules: setup_rejected:few_buyers_now 34, daily_loss_limit 24, setup_rejected:lp_not_locked 21, setup_rejected:sellers_dominate_now 12, setup_rejected:dumping_now 11, setup_rejected:b_fresh 10, setup_rejected:top10_concentrated 9, setup_rejected:volume_dried_up 8, setup_rejected:unknown:lp_lock 1, cooldown_after_loss 1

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
equity $429.49 (-14.1%) | cash $396.84 | open 2 | max drawdown -19.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 32 | win 6/32 (19%) | avg net -21.5% | realized $-82.21 | expectancy $-2.57/trade
exits: stop 25, trail 6, time 1
  (n=32 < 100: noise, not evidence)
open:
  PEARL        cost $10.53  now $9.11 (-13.5%)  held 3.4h
  SPEPE        cost $10.42  now $23.54 (+126.0%)  held 0.7h
last trades:
  CA           $11.36 -> $7.92 (-30.3%)  stop  0.8h
  GOOSE        $11.29 -> $5.45 (-51.7%)  stop  0.2h
  SixM         $11.28 -> $8.69 (-23.0%)  stop  0.3h
  P27          $11.34 -> $0.00 (-100.0%)  stop  11.3h
  SCLAUDE      $11.08 -> $8.37 (-24.5%)  stop  0.6h
  Dariowa      $11.08 -> $3.90 (-64.8%)  stop  3.1h
  SOLC         $10.54 -> $7.95 (-24.6%)  stop  0.5h
  SAKURA       $11.28 -> $10.46 (-7.3%)  time  12.2h
signals skipped by the sizer/risk rules: already_traded_token 266, cooldown_after_loss 13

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
equity $490.71 (-1.9%) | cash $373.93 | open 5 | max drawdown -2.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 4 | win 1/4 (25%) | avg net -2.0% | realized $-2.02 | expectancy $-0.50/trade
exits: stop 3, tp 1
  (n=4 < 100: noise, not evidence)
open:
  AgenC        cost $25.00  now $21.92 (-12.3%)  held 22.5h
  CLAUDIA      cost $24.84  now $22.71 (-8.6%)  held 21.0h
  STONK        cost $24.93  now $23.48 (-5.8%)  held 18.5h
  neet         cost $24.74  now $23.24 (-6.0%)  held 4.5h
  Rings        cost $24.54  now $25.42 (+3.6%)  held 0.4h
last trades:
  LAMPORT      $25.00 -> $21.24 (-15.0%)  stop  1.5h
  JOB          $24.83 -> $21.10 (-15.0%)  stop  9.2h
  LAURA        $24.75 -> $20.93 (-15.4%)  stop  3.3h
  TWO          $24.78 -> $34.08 (+37.5%)  tp  12.3h
signals skipped by the sizer/risk rules: already_traded_token 218, max_open_positions 6

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $476.47 (-4.7%) | cash $371.61 | open 4 | max drawdown -6.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 2 | win 0/2 (0%) | avg net -57.6% | realized $-28.79 | expectancy $-14.40/trade
exits: stop 2
  (n=2 < 100: noise, not evidence)
open:
  AgenC        cost $25.00  now $21.92 (-12.3%)  held 22.5h
  TWO          cost $24.88  now $31.69 (+27.4%)  held 21.2h
  GTFS         cost $24.88  now $28.10 (+13.0%)  held 21.2h
  CLAUDIA      cost $24.84  now $23.15 (-6.8%)  held 19.2h
last trades:
  LAMPORT      $24.96 -> $19.21 (-23.1%)  stop  2.8h
  USFF         $25.00 -> $1.96 (-92.1%)  stop  19.3h
signals skipped by the sizer/risk rules: already_traded_token 162, max_open_positions 38

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-20 09:40 UTC
================================================================
equity $484.33 (-3.1%) | cash $364.64 | open 5 | max drawdown -3.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 2 | win 0/2 (0%) | avg net -23.5% | realized $-11.74 | expectancy $-5.87/trade
exits: stop 2
  (n=2 < 100: noise, not evidence)
open:
  AgenC        cost $25.00  now $21.73 (-13.1%)  held 22.4h
  TWO          cost $24.80  now $31.59 (+27.4%)  held 21.2h
  CLAUDIA      cost $24.87  now $22.74 (-8.6%)  held 21.0h
  LAURA        cost $24.68  now $20.70 (-16.1%)  held 12.4h
  CATE         cost $24.27  now $22.94 (-5.5%)  held 11.0h
last trades:
  LAMPORT      $25.00 -> $18.30 (-26.8%)  stop  3.0h
  JOB          $25.00 -> $19.96 (-20.2%)  stop  11.2h
signals skipped by the sizer/risk rules: already_traded_token 256, max_open_positions 6

CORESIGHT ARCHIVE (839 calls archived, 839 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             839   839     1.46x    32%     7%
tier 1                   172   172     1.49x    35%     8%
tier 2                   456   456     1.46x    29%     5%
tier 3                   159   159     1.34x    34%     9%
tier 5                    52    52     1.71x    40%    10%
bundler 0%               178   178     1.49x    34%     8%
bundler >0-20%           162   162     1.47x    31%     4%
bundler >20%             499   499     1.45x    31%     7%
smart money 0            263   263     1.49x    33%     9%
smart money 1-4          271   271     1.41x    29%     5%
smart money 5+           305   305     1.52x    34%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
