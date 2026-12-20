# TrenchLab report

Updated: 2026-12-20 13:52 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           33977
passed SCOUT         68
  killed by SCORE    7
  killed by AUDIT    36
FINAL PASS           25

top kill reasons at first sighting (a pool can have several):
  too_young                    33342
  few_unique_buyers            32163
  liquidity_low                31536
  volume_below_liquidity       24820
  sells_dominate               10133
  wash_churn                    9533
  overheated                    3679
  missing                       1156
  too_old                        423
  coresight_call                  46

OUTCOMES (median price change from first sighting / first pass; 2103 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   25    -4.9%   -14.6%   -64.6%   -75.8%    56%
SCOUT PASS, killed later     43   +14.0%   +29.2%   -23.8%   -20.6%    58%
KILLED (tracked)           3821    +2.7%    -0.7%   -56.4%    +0.3%    24%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     115    -26.6%       -       9%
coresight_call                 45     -3.0%   +478.4%     7%
wash_churn                     14    -51.0%       -      14%
too_old                        11     -1.8%    +23.8%     0%
overheated                     10    -72.4%       -      20%
liquidity_low                   9    +13.4%    -69.7%     0%
volume_below_liquidity          7     +7.6%    -99.8%    57%
sells_dominate                  2    -48.6%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        31    -71.9%    -99.3%    61%
70-79      26    -84.2%    -75.9%    69%
60-69       7    +15.8%     -3.1%     0%
<60         4     -7.9%     +5.1%    50%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      326     +7.6%    -32.1%    -24.9%    33%
<15%      168    +23.0%     +1.3%     +3.4%    13%
15-30%      2    -11.4%    +29.9%   +216.8%     0%
30%+        7    +12.8%     +1.1%       -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      290     +3.5%     -9.7%    -12.6%    33%
<20%      188    +24.1%     -5.2%    -50.2%    18%
20%+       25    +21.0%    +16.3%       -       0%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      499    +12.7%     -8.4%    -19.0%    26%
20-40%      2   +257.5%   +257.5%       -       0%
40%+        2     +0.0%     +0.0%       -       0%
tokens analysed: 445 | helius credits today: 6084/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   25    20%    -12.2%   -14.8%   -99.2%
   -6%     20%   25    20%    -12.2%   -14.8%   -99.2%
   -6%     30%   25    16%    -13.6%   -17.7%   -99.2%
  -10%     12%   25    20%    -12.6%   -17.7%   -99.2%
  -10%     20%   25    20%    -13.8%   -20.0%   -99.2%
  -10%     30%   25    16%    -15.1%   -20.0%   -99.2%
  -15%     12%   25    20%    -13.9%   -20.5%   -99.2%
  -15%     20%   25    20%    -15.0%   -21.1%   -99.2%
  -15%     30%   25    16%    -17.6%   -22.3%   -99.2%
  -25%     12%   25    24%    -20.2%   -29.4%   -99.3%
  -25%     20%   25    24%    -25.2%   -30.3%   -99.8%
  -25%     30%   25    20%    -30.7%   -32.9%   -99.8%
  best so far: stop -6%, trail from +12% -> avg -12.2% per trade over n=25
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-18 14:50   12-18 14:50   12-20 09:30   12-20 09:30   12-20 09:40
equity                       $445.87       $442.00       $500.00       $401.79       $480.26       $454.45       $500.00       $501.84       $500.04       $498.82
return                        -10.8%        -11.6%         +0.0%        -19.6%         -3.9%         -9.1%         +0.0%         +0.4%         +0.0%         -0.2%
closed trades                     17            15             0            29             4            24             0             1             1             1
win rate                         12%           27%             -           21%            0%           25%             -            0%            0%            0%
avg net / trade               -12.4%        -16.1%             -        -14.7%        -20.0%        -15.0%             -        -15.0%        -23.1%        -26.8%
expectancy $/trade            $-3.18        $-3.87             -        $-3.36        $-4.94        $-1.90             -        $-3.76        $-5.75        $-6.70
max drawdown                  -22.5%        -16.6%          0.0%        -22.5%         -5.2%        -11.8%          0.0%         -0.9%         -1.1%         -1.2%
open now                           0             0             0             1             0             2             0             5             5             4
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $445.87 (-10.8%) | cash $445.87 | open 0 | max drawdown -22.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 17 | win 2/17 (12%) | avg net -12.4% | realized $-54.13 | expectancy $-3.18/trade
exits: stop 14, trail 3
  (n=17 < 100: noise, not evidence)
last trades:
  BAWK         $24.57 -> $20.52 (-16.5%)  stop  0.2h
  TRD          $24.37 -> $20.32 (-16.6%)  stop  0.2h
  tip          $24.17 -> $20.09 (-16.9%)  stop  1.2h
  RATTLE       $23.96 -> $20.30 (-15.3%)  stop  0.9h
  OSTR         $23.78 -> $19.50 (-18.0%)  stop  0.3h
  INSTAR       $23.78 -> $21.27 (-10.6%)  stop  0.8h
  Claudn't     $23.44 -> $23.12 (-1.4%)  trail  0.7h
  DOGEMAS      $23.42 -> $0.84 (-96.4%)  stop  0.5h
signals skipped by the sizer/risk rules: already_traded_token 68, daily_loss_limit 34, cooldown_after_loss 4, max_open_positions 2

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $442.00 (-11.6%) | cash $442.00 | open 0 | max drawdown -16.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 15 | win 4/15 (27%) | avg net -16.1% | realized $-58.00 | expectancy $-3.87/trade
exits: stop 11, trail 4
  (n=15 < 100: noise, not evidence)
last trades:
  Gem          $24.60 -> $11.36 (-53.8%)  stop  0.2h
  AgenX        $23.94 -> $10.83 (-54.8%)  stop  0.2h
  tip          $23.28 -> $20.14 (-13.5%)  stop  0.2h
  Santa        $23.13 -> $18.98 (-18.0%)  stop  0.3h
  CLAV         $22.92 -> $8.98 (-60.8%)  stop  0.2h
  SixM         $22.22 -> $19.45 (-12.5%)  stop  0.3h
  INUTILITY    $22.21 -> $24.91 (+12.2%)  trail  3.7h
  SANTABALLS   $22.08 -> $19.72 (-10.7%)  stop  1.0h
signals skipped by the sizer/risk rules: setup_rejected:few_buyers_now 34, daily_loss_limit 24, setup_rejected:lp_not_locked 14, setup_rejected:sellers_dominate_now 12, setup_rejected:dumping_now 10, setup_rejected:b_fresh 10, setup_rejected:top10_concentrated 9, setup_rejected:volume_dried_up 8, setup_rejected:unknown:lp_lock 1, cooldown_after_loss 1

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
equity $401.79 (-19.6%) | cash $382.46 | open 1 | max drawdown -22.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 29 | win 6/29 (21%) | avg net -14.7% | realized $-97.41 | expectancy $-3.36/trade
exits: stop 21, trail 8
  (n=29 < 100: noise, not evidence)
open:
  NIKUMARU     cost $20.13  now $19.33 (-4.0%)  held 11.0h
last trades:
  RATTLESNAKE  $21.00 -> $17.49 (-16.7%)  stop  0.2h
  Q48          $20.74 -> $12.37 (-40.4%)  stop  0.2h
  WTP          $20.82 -> $17.56 (-15.7%)  stop  5.2h
  coal         $20.24 -> $22.17 (+9.5%)  trail  1.0h
  CATEMAS      $20.33 -> $16.52 (-18.7%)  stop  0.3h
  PIKACHU      $20.36 -> $15.80 (-22.4%)  stop  0.5h
  RATTLE       $20.14 -> $29.82 (+48.1%)  trail  1.7h
  Pincer1      $20.40 -> $14.99 (-26.5%)  stop  0.1h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 42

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
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 60, cs_e:bundler_high 5, cs_e:unknown:lp_lock 1, cs_e:top10_high 1, cs_e:top10_concentrated 1

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $454.45 (-9.1%) | cash $431.61 | open 2 | max drawdown -11.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 24 | win 6/24 (25%) | avg net -15.0% | realized $-45.69 | expectancy $-1.90/trade
exits: stop 18, trail 6
  (n=24 < 100: noise, not evidence)
open:
  CA           cost $11.36  now $11.50 (+1.2%)  held 0.4h
  P27          cost $11.34  now $11.34 (+0.0%)  held 0.0h
last trades:
  DECLAUDE     $12.11 -> $9.46 (-21.8%)  stop  0.7h
  INSTAR       $12.06 -> $14.40 (+19.4%)  trail  1.3h
  BOOBILLIONS  $12.10 -> $8.70 (-28.1%)  stop  0.3h
  OSTR         $12.12 -> $9.38 (-22.6%)  stop  1.3h
  funny        $11.96 -> $7.74 (-35.3%)  stop  0.2h
  Claudn't     $11.96 -> $6.79 (-43.2%)  stop  0.2h
  SANTABALLS   $12.11 -> $9.03 (-25.4%)  stop  4.0h
  DOGEMAS      $11.64 -> $0.39 (-96.6%)  stop  0.5h
signals skipped by the sizer/risk rules: already_traded_token 136, cooldown_after_loss 5

================================================================
PAPER BOOK G: CoreSight Tier 1/5 clean (wide -25% stop, +50% trail)
  pricing: - | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
signals skipped by the sizer/risk rules: cs_g:tier_2_excluded 17, cs_g:liquidity_too_low 13, cs_g:tier_3_excluded 2

================================================================
PAPER BOOK H: Mature survivor rotation (age >= 24h, liq >= $100k, fixed TP +35%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $501.84 (+0.4%) | cash $371.86 | open 5 | max drawdown -0.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 0/1 (0%) | avg net -15.0% | realized $-3.76 | expectancy $-3.76/trade
exits: stop 1
  (n=1 < 100: noise, not evidence)
open:
  AgenC        cost $25.00  now $25.74 (+3.0%)  held 4.4h
  JOB          cost $24.83  now $28.29 (+13.9%)  held 3.7h
  TWO          cost $24.78  now $26.69 (+7.7%)  held 3.0h
  CLAUDIA      cost $24.84  now $24.38 (-1.8%)  held 2.9h
  STONK        cost $24.93  now $24.87 (-0.2%)  held 0.4h
last trades:
  LAMPORT      $25.00 -> $21.24 (-15.0%)  stop  1.5h
signals skipped by the sizer/risk rules: already_traded_token 52

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $500.04 (+0.0%) | cash $369.65 | open 5 | max drawdown -1.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 0/1 (0%) | avg net -23.1% | realized $-5.75 | expectancy $-5.75/trade
exits: stop 1
  (n=1 < 100: noise, not evidence)
open:
  AgenC        cost $25.00  now $25.74 (+3.0%)  held 4.4h
  USFF         cost $25.00  now $27.63 (+10.5%)  held 4.4h
  TWO          cost $24.88  now $26.80 (+7.7%)  held 3.0h
  GTFS         cost $24.88  now $25.37 (+2.0%)  held 3.0h
  CLAUDIA      cost $24.84  now $24.85 (+0.0%)  held 1.0h
last trades:
  LAMPORT      $24.96 -> $19.21 (-23.1%)  stop  2.8h
signals skipped by the sizer/risk rules: already_traded_token 52, max_open_positions 7

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-20 09:40 UTC
================================================================
equity $498.82 (-0.2%) | cash $393.63 | open 4 | max drawdown -1.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 0/1 (0%) | avg net -26.8% | realized $-6.70 | expectancy $-6.70/trade
exits: stop 1
  (n=1 < 100: noise, not evidence)
open:
  AgenC        cost $25.00  now $25.51 (+2.1%)  held 4.2h
  JOB          cost $25.00  now $28.55 (+14.2%)  held 4.2h
  TWO          cost $24.80  now $26.71 (+7.7%)  held 3.0h
  CLAUDIA      cost $24.87  now $24.41 (-1.8%)  held 2.9h
last trades:
  LAMPORT      $25.00 -> $18.30 (-26.8%)  stop  3.0h
signals skipped by the sizer/risk rules: already_traded_token 57, max_open_positions 1

CORESIGHT ARCHIVE (823 calls archived, 822 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             823   822     1.45x    32%     7%
tier 1                   167   167     1.50x    36%     8%
tier 2                   447   446     1.45x    29%     6%
tier 3                   159   159     1.34x    34%     9%
tier 5                    50    50     1.56x    38%    10%
bundler 0%               173   173     1.49x    35%     8%
bundler >0-20%           159   159     1.46x    31%     4%
bundler >20%             491   490     1.42x    31%     8%
smart money 0            251   251     1.50x    33%    10%
smart money 1-4          268   267     1.39x    27%     5%
smart money 5+           304   304     1.51x    34%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
