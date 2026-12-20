# TrenchLab report

Updated: 2026-12-20 00:12 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           29634
passed SCOUT         59
  killed by SCORE    7
  killed by AUDIT    30
FINAL PASS           22

top kill reasons at first sighting (a pool can have several):
  too_young                    29046
  few_unique_buyers            28116
  liquidity_low                27436
  volume_below_liquidity       21679
  sells_dominate                8888
  wash_churn                    8085
  overheated                    3157
  missing                       1103
  too_old                        396
  coresight_call                  41

OUTCOMES (median price change from first sighting / first pass; 1822 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   22    -4.9%    -9.9%   -64.6%   -75.7%    45%
SCOUT PASS, killed later     37   +11.7%   +29.2%   -18.8%   -20.6%    59%
KILLED (tracked)           3255    +1.4%    -0.8%   -53.8%    +1.1%    24%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      86    -89.5%       -       9%
coresight_call                 40    -11.6%   +478.4%     8%
wash_churn                     13    -51.0%       -      15%
too_old                        10     -0.9%    +23.8%     0%
overheated                      8    -67.5%       -      12%
volume_below_liquidity          7     +7.6%    -99.8%    57%
liquidity_low                   6    +15.4%    -69.7%     0%
sells_dominate                  2    -48.6%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        25    -54.2%    -98.9%    60%
70-79      24    -85.4%    -75.7%    62%
60-69       6    +15.8%    -55.9%     0%
<60         4     -7.9%     +5.1%    50%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      264     +6.9%    -30.5%    -23.0%    34%
<15%      140    +22.4%     +0.7%     +1.7%    15%
15-30%      1    -31.3%    +76.0%    -44.7%     0%
30%+        5    +12.8%     +1.1%       -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      239     +1.2%     -8.6%     -2.1%    34%
<20%      151    +23.6%    -18.6%    -61.9%    20%
20%+       20    +21.0%    +16.3%       -       0%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      406    +11.5%     -9.0%    -17.7%    27%
20-40%      2   +257.5%   +257.5%       -       0%
40%+        2     +0.0%     +0.0%       -       0%
tokens analysed: 361 | helius credits today: 75/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   22    23%     -8.0%   -12.8%   -99.2%
   -6%     20%   22    23%     -8.0%   -12.8%   -99.2%
   -6%     30%   22    18%     -9.5%   -14.6%   -99.2%
  -10%     12%   22    23%     -8.4%   -16.1%   -99.2%
  -10%     20%   22    23%     -9.7%   -18.8%   -99.2%
  -10%     30%   22    18%    -11.2%   -19.0%   -99.2%
  -15%     12%   22    23%     -9.8%   -21.2%   -99.2%
  -15%     20%   22    23%    -11.1%   -21.5%   -99.2%
  -15%     30%   22    18%    -14.1%   -22.5%   -99.2%
  -25%     12%   22    27%    -15.5%   -23.2%   -99.3%
  -25%     20%   22    27%    -21.2%   -29.8%   -99.8%
  -25%     30%   22    23%    -27.5%   -34.8%   -99.8%
  best so far: stop -6%, trail from +12% -> avg -8.0% per trade over n=22
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-18 14:50   12-18 14:50
equity                       $472.41       $444.91       $500.00       $402.59       $480.26       $484.73       $500.00
return                         -5.5%        -11.0%         +0.0%        -19.5%         -3.9%         -3.1%         +0.0%
closed trades                     13            12             0            29             4            17             0
win rate                         15%           25%             -           21%            0%           29%             -
avg net / trade                -6.5%        -19.2%             -        -14.7%        -20.0%         -7.6%             -
expectancy $/trade            $-1.88        $-4.63             -        $-3.36        $-4.94        $-1.07             -
max drawdown                  -17.9%        -15.8%          0.0%        -22.3%         -5.2%        -11.5%          0.0%
open now                           2             1             0             0             0             1             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $472.41 (-5.5%) | cash $427.99 | open 2 | max drawdown -17.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 13 | win 2/13 (15%) | avg net -6.5% | realized $-24.45 | expectancy $-1.88/trade
exits: stop 11, trail 2
  (n=13 < 100: noise, not evidence)
open:
  OSTR         cost $23.78  now $22.30 (-6.2%)  held 0.2h
  INSTAR       cost $23.78  now $22.11 (-7.0%)  held 0.2h
last trades:
  BEANIE       $27.25 -> $19.87 (-27.1%)  stop  0.1h
  SI           $26.88 -> $21.03 (-21.8%)  stop  0.2h
  Gem          $26.59 -> $11.84 (-55.5%)  stop  0.2h
  DOOMSDAY     $25.85 -> $0.16 (-99.4%)  stop  0.3h
  BAWK         $24.57 -> $20.52 (-16.5%)  stop  0.2h
  TRD          $24.37 -> $20.32 (-16.6%)  stop  0.2h
  tip          $24.17 -> $20.09 (-16.9%)  stop  1.2h
  RATTLE       $23.96 -> $20.30 (-15.3%)  stop  0.9h
signals skipped by the sizer/risk rules: already_traded_token 45, daily_loss_limit 34

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $444.91 (-11.0%) | cash $422.21 | open 1 | max drawdown -15.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 12 | win 3/12 (25%) | avg net -19.2% | realized $-55.57 | expectancy $-4.63/trade
exits: stop 9, trail 3
  (n=12 < 100: noise, not evidence)
open:
  SixM         cost $22.22  now $22.70 (+2.2%)  held 0.2h
last trades:
  BEANIE       $24.90 -> $25.48 (+2.3%)  trail  0.3h
  BROKBTC      $24.93 -> $21.77 (-12.7%)  stop  0.7h
  PNUT         $24.77 -> $21.36 (-13.8%)  stop  0.5h
  Gem          $24.60 -> $11.36 (-53.8%)  stop  0.2h
  AgenX        $23.94 -> $10.83 (-54.8%)  stop  0.2h
  tip          $23.28 -> $20.14 (-13.5%)  stop  0.2h
  Santa        $23.13 -> $18.98 (-18.0%)  stop  0.3h
  CLAV         $22.92 -> $8.98 (-60.8%)  stop  0.2h
signals skipped by the sizer/risk rules: setup_rejected:few_buyers_now 34, daily_loss_limit 24, setup_rejected:sellers_dominate_now 12, setup_rejected:b_fresh 10, setup_rejected:top10_concentrated 9, setup_rejected:lp_not_locked 8, setup_rejected:dumping_now 8, setup_rejected:volume_dried_up 6, setup_rejected:unknown:lp_lock 1, cooldown_after_loss 1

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
equity $402.59 (-19.5%) | cash $402.59 | open 0 | max drawdown -22.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 29 | win 6/29 (21%) | avg net -14.7% | realized $-97.41 | expectancy $-3.36/trade
exits: stop 21, trail 8
  (n=29 < 100: noise, not evidence)
last trades:
  RATTLESNAKE  $21.00 -> $17.49 (-16.7%)  stop  0.2h
  Q48          $20.74 -> $12.37 (-40.4%)  stop  0.2h
  WTP          $20.82 -> $17.56 (-15.7%)  stop  5.2h
  coal         $20.24 -> $22.17 (+9.5%)  trail  1.0h
  CATEMAS      $20.33 -> $16.52 (-18.7%)  stop  0.3h
  PIKACHU      $20.36 -> $15.80 (-22.4%)  stop  0.5h
  RATTLE       $20.14 -> $29.82 (+48.1%)  trail  1.7h
  Pincer1      $20.40 -> $14.99 (-26.5%)  stop  0.1h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 37

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $480.26 (-3.9%) | cash $480.26 | open 0 | max drawdown -5.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 4 | win 0/4 (0%) | avg net -20.0% | realized $-19.74 | expectancy $-4.94/trade
exits: stop 3, trail 1
  (n=4 < 100: noise, not evidence)
last trades:
  PUSHUP98     $25.00 -> $23.92 (-4.3%)  trail  0.3h
  REVV         $24.95 -> $20.38 (-18.3%)  stop  0.2h
  PQC          $24.72 -> $20.91 (-15.4%)  stop  0.3h
  KING         $24.53 -> $14.25 (-41.9%)  stop  0.8h
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 54, cs_e:bundler_high 5, cs_e:unknown:lp_lock 1, cs_e:top10_high 1, cs_e:top10_concentrated 1

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $484.73 (-3.1%) | cash $469.76 | open 1 | max drawdown -11.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 17 | win 5/17 (29%) | avg net -7.6% | realized $-18.18 | expectancy $-1.07/trade
exits: stop 12, trail 5
  (n=17 < 100: noise, not evidence)
open:
  INSTAR       cost $12.06  now $14.97 (+24.1%)  held 0.7h
last trades:
  SCLAUDE      $11.80 -> $0.03 (-99.7%)  stop  0.2h
  CLAV         $11.58 -> $8.24 (-28.9%)  stop  0.2h
  RATTLE       $11.86 -> $8.28 (-30.2%)  stop  4.5h
  SANTAMUS     $11.50 -> $9.19 (-20.1%)  stop  2.0h
  MISANTHROPIC $12.20 -> $0.00 (-100.0%)  stop  0.3h
  PUMPTRACK    $11.33 -> $45.45 (+301.2%)  trail  1.2h
  LAMPORT      $11.55 -> $20.82 (+80.3%)  trail  1.5h
  DECLAUDE     $12.11 -> $9.46 (-21.8%)  stop  0.7h
signals skipped by the sizer/risk rules: already_traded_token 98, cooldown_after_loss 4

================================================================
PAPER BOOK G: CoreSight Tier 1/5 clean (wide -25% stop, +50% trail)
  pricing: - | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
signals skipped by the sizer/risk rules: cs_g:tier_2_excluded 13, cs_g:liquidity_too_low 11, cs_g:tier_3_excluded 2

CORESIGHT ARCHIVE (815 calls archived, 815 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             815   815     1.45x    32%     7%
tier 1                   164   164     1.50x    37%     9%
tier 2                   442   442     1.45x    29%     6%
tier 3                   159   159     1.34x    34%     9%
tier 5                    50    50     1.56x    38%    10%
bundler 0%               170   170     1.50x    36%     8%
bundler >0-20%           159   159     1.46x    31%     4%
bundler >20%             486   486     1.42x    31%     8%
smart money 0            248   248     1.50x    34%    10%
smart money 1-4          263   263     1.40x    28%     5%
smart money 5+           304   304     1.51x    34%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
