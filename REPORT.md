# TrenchLab report

Updated: 2026-12-17 04:32 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           8681
passed SCOUT         18
  killed by SCORE    3
  killed by AUDIT    9
FINAL PASS           6

top kill reasons at first sighting (a pool can have several):
  too_young                     8393
  few_unique_buyers             8275
  liquidity_low                 7929
  volume_below_liquidity        6303
  sells_dominate                2640
  wash_churn                    2160
  overheated                     855
  missing                        379
  too_old                        217
  coresight_call                  19

OUTCOMES (median price change from first sighting / first pass; 517 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    6    -3.9%    +0.1%   -47.3%   -99.7%    50%
SCOUT PASS, killed later     12   +10.7%   +18.3%   -18.8%      -      33%
KILLED (tracked)            968    +0.3%    -0.8%    -7.3%    -0.1%    22%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
coresight_call                 19     -3.6%       -      11%
too_young                      18    -58.0%       -      11%
too_old                         5     +0.4%       -       0%
wash_churn                      3    -90.6%       -      33%
liquidity_low                   1    +49.7%       -       0%
sells_dominate                  1     +2.0%       -       0%
overheated                      1       -         -       0%
volume_below_liquidity          1       -         -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         7    -99.4%       -      43%
70-79       6     +6.4%    -99.8%    50%
60-69       2    -19.2%    -55.9%     0%
<60         3    -18.8%       -      33%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none       83     +0.1%     -3.9%    -21.7%    27%
<15%       33     +4.2%     -0.1%     -1.3%     6%
bundled     n   +1h med   +4h med  +24h med   rug%
none       85     +0.1%     -2.6%    -11.5%    26%
<20%       27    +20.7%     +0.3%       -       7%
20%+        4    +29.9%       -         -       0%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      116     +0.8%     -1.3%    -11.5%    21%
tokens analysed: 94 | helius credits today: 1226/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%    6    33%    +24.6%   -12.8%   -28.0%
   -6%     20%    6    33%    +24.6%   -12.8%   -28.0%
   -6%     30%    6    33%    +24.2%   -12.8%   -28.0%
  -10%     12%    6    33%    +25.8%    -9.1%   -28.0%
  -10%     20%    6    33%    +22.7%   -18.2%   -28.0%
  -10%     30%    6    33%    +22.3%   -18.2%   -28.0%
  -15%     12%    6    33%    +23.9%   -11.4%   -28.0%
  -15%     20%    6    33%    +20.8%   -20.8%   -28.0%
  -15%     30%    6    33%    +20.5%   -20.8%   -28.0%
  -25%     12%    6    33%     +9.8%   -15.2%   -99.3%
  -25%     20%    6    33%     -6.4%   -30.4%   -99.8%
  -25%     30%    6    33%     -6.8%   -30.4%   -99.8%
  best so far: stop -10%, trail from +12% -> avg +25.8% per trade over n=6
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10
equity                       $537.68       $495.42       $500.00       $476.52       $491.46
return                         +7.5%         -0.9%         +0.0%         -4.7%         -1.7%
closed trades                      6             6             0             9             2
win rate                         33%           50%             -           33%            0%
avg net / trade               +26.3%         -2.6%             -         -9.3%        -11.3%
expectancy $/trade            $+6.28        $-0.76             -        $-2.30        $-2.82
max drawdown                   -6.6%         -6.2%          0.0%         -8.0%         -3.0%
open now                           0             0             0             1             1
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $537.68 (+7.5%) | cash $537.68 | open 0 | max drawdown -6.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 6 | win 2/6 (33%) | avg net +26.3% | realized $+37.68 | expectancy $+6.28/trade
exits: stop 4, trail 2
  (n=6 < 100: noise, not evidence)
last trades:
  Anthropig    $25.00 -> $22.20 (-11.2%)  stop  0.3h
  DMR          $24.86 -> $27.60 (+11.0%)  trail  1.3h
  BitBalls     $24.86 -> $78.66 (+216.4%)  trail  1.2h
  Achi         $27.69 -> $24.36 (-12.0%)  stop  0.2h
  PUMPDOG      $27.52 -> $22.17 (-19.4%)  stop  0.2h
  BEANIE       $27.25 -> $19.87 (-27.1%)  stop  0.1h
signals skipped by the sizer/risk rules: already_traded_token 36

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $495.42 (-0.9%) | cash $495.42 | open 0 | max drawdown -6.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 6 | win 3/6 (50%) | avg net -2.6% | realized $-4.58 | expectancy $-0.76/trade
exits: trail 3, stop 3
  (n=6 < 100: noise, not evidence)
last trades:
  BitBalls     $25.00 -> $40.07 (+60.3%)  trail  2.2h
  DMR          $25.75 -> $32.01 (+24.3%)  trail  0.7h
  rock         $26.07 -> $5.74 (-78.0%)  stop  0.2h
  QUOTA        $25.05 -> $22.06 (-11.9%)  stop  0.3h
  BEANIE       $24.90 -> $25.48 (+2.3%)  trail  0.3h
  BROKBTC      $24.93 -> $21.77 (-12.7%)  stop  0.7h
signals skipped by the sizer/risk rules: setup_rejected:few_buyers_now 34, setup_rejected:b_fresh 10, setup_rejected:lp_not_locked 7, setup_rejected:volume_dried_up 6, setup_rejected:sellers_dominate_now 6, setup_rejected:dumping_now 3, cooldown_after_loss 1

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
equity $476.52 (-4.7%) | cash $455.35 | open 1 | max drawdown -8.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 9 | win 3/9 (33%) | avg net -9.3% | realized $-20.68 | expectancy $-2.30/trade
exits: stop 5, trail 4
  (n=9 < 100: noise, not evidence)
open:
  PQC          cost $23.97  now $21.17 (-11.7%)  held 0.2h
last trades:
  edgekit      $25.00 -> $25.32 (+1.3%)  trail  7.2h
  Calla        $25.60 -> $27.84 (+8.7%)  trail  1.0h
  Ganadi       $25.91 -> $21.99 (-15.1%)  stop  0.7h
  PUSHUP98     $25.29 -> $24.20 (-4.3%)  trail  0.3h
  nobody       $25.23 -> $20.58 (-18.4%)  stop  0.2h
  OpenNeon     $25.00 -> $17.04 (-31.8%)  stop  0.3h
  HandsOn      $24.60 -> $16.27 (-33.9%)  stop  0.1h
  REVV         $24.19 -> $19.76 (-18.3%)  stop  0.2h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 16

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $491.46 (-1.7%) | cash $469.63 | open 1 | max drawdown -3.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 2 | win 0/2 (0%) | avg net -11.3% | realized $-5.65 | expectancy $-2.82/trade
exits: trail 1, stop 1
  (n=2 < 100: noise, not evidence)
open:
  PQC          cost $24.72  now $21.83 (-11.7%)  held 0.2h
last trades:
  PUSHUP98     $25.00 -> $23.92 (-4.3%)  trail  0.3h
  REVV         $24.95 -> $20.38 (-18.3%)  stop  0.2h
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 22, cs_e:bundler_high 1

CORESIGHT ARCHIVE (770 calls archived, 769 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             770   769     1.48x    33%     7%
tier 1                   147   147     1.61x    40%    10%
tier 2                   424   423     1.45x    29%     6%
tier 3                   153   153     1.33x    33%     7%
tier 5                    46    46     1.73x    41%    11%
bundler 0%               153   153     1.59x    39%     9%
bundler >0-20%           155   154     1.47x    31%     4%
bundler >20%             462   462     1.43x    31%     7%
smart money 0            219   218     1.55x    36%    10%
smart money 1-4          247   247     1.41x    28%     5%
smart money 5+           304   304     1.51x    34%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
