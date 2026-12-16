# TrenchLab report

Updated: 2026-12-16 22:32 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           6758
passed SCOUT         16
  killed by SCORE    3
  killed by AUDIT    7
FINAL PASS           6

top kill reasons at first sighting (a pool can have several):
  too_young                     6519
  few_unique_buyers             6440
  liquidity_low                 6194
  volume_below_liquidity        4917
  sells_dominate                2037
  wash_churn                    1644
  overheated                     661
  missing                        272
  too_old                        182
  coresight_call                  14

OUTCOMES (median price change from first sighting / first pass; 399 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    6    +1.1%    +6.1%   -12.3%      -      50%
SCOUT PASS, killed later     10   +12.8%    +3.2%   -99.2%      -      40%
KILLED (tracked)            767    +0.3%    -0.8%    -4.7%      -      21%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
coresight_call                 14     -1.4%       -       7%
too_young                      14    -26.6%       -       7%
too_old                         5     +1.3%       -       0%
liquidity_low                   1    +49.7%       -       0%
wash_churn                      1       -         -       0%
sells_dominate                  1     +2.0%       -       0%
overheated                      1       -         -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         6    -99.6%       -      50%
70-79       5    -69.9%       -      60%
60-69       2    +15.8%       -       0%
<60         3    -27.1%       -      33%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none       68     +0.1%     -0.5%       -      22%
<15%       26    +16.0%     -0.5%       -       4%
bundled     n   +1h med   +4h med  +24h med   rug%
none       67     +0.1%     -0.1%       -      21%
<20%       23    +21.8%    -89.5%       -       9%
20%+        4    +29.9%       -         -       0%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%       93     +0.6%     -0.5%       -      17%
20-40%      1    -61.2%       -         -       0%
tokens analysed: 74 | helius credits today: 5232/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%    5    40%    +35.1%   -12.4%   -20.5%
   -6%     20%    5    40%    +35.1%   -12.4%   -20.5%
   -6%     30%    5    40%    +34.6%   -12.4%   -20.5%
  -10%     12%    5    40%    +36.5%    -2.4%   -20.5%
  -10%     20%    5    40%    +32.8%   -15.8%   -21.1%
  -10%     30%    5    40%    +32.4%   -15.8%   -21.1%
  -15%     12%    5    40%    +34.3%    -2.4%   -27.0%
  -15%     20%    5    40%    +30.6%   -20.5%   -27.0%
  -15%     30%    5    40%    +30.1%   -20.5%   -27.0%
  -25%     12%    5    40%    +17.4%    -2.4%   -99.3%
  -25%     20%    5    40%     -2.1%   -32.9%   -99.8%
  -25%     30%    5    40%     -2.6%   -32.9%   -99.8%
  best so far: stop -10%, trail from +12% -> avg +36.5% per trade over n=5
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10
equity                       $545.05       $498.58       $500.00       $492.08       $498.92
return                         +9.0%         -0.3%         +0.0%         -1.6%         -0.2%
closed trades                      5             5             0             7             1
win rate                         40%           60%             -           43%            0%
avg net / trade               +36.9%         -0.6%             -         -4.4%         -4.3%
expectancy $/trade            $+9.01        $-0.28             -        $-1.13        $-1.08
max drawdown                   -5.3%         -5.7%          0.0%         -5.0%         -1.5%
open now                           1             0             0             0             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $545.05 (+9.0%) | cash $517.80 | open 1 | max drawdown -5.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 5 | win 2/5 (40%) | avg net +36.9% | realized $+45.05 | expectancy $+9.01/trade
exits: stop 3, trail 2
  (n=5 < 100: noise, not evidence)
open:
  BEANIE       cost $27.25  now $27.25 (+0.0%)  held 0.0h
last trades:
  Anthropig    $25.00 -> $22.20 (-11.2%)  stop  0.3h
  DMR          $24.86 -> $27.60 (+11.0%)  trail  1.3h
  BitBalls     $24.86 -> $78.66 (+216.4%)  trail  1.2h
  Achi         $27.69 -> $24.36 (-12.0%)  stop  0.2h
  PUMPDOG      $27.52 -> $22.17 (-19.4%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 34

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $498.58 (-0.3%) | cash $498.58 | open 0 | max drawdown -5.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 5 | win 3/5 (60%) | avg net -0.6% | realized $-1.42 | expectancy $-0.28/trade
exits: trail 3, stop 2
  (n=5 < 100: noise, not evidence)
last trades:
  BitBalls     $25.00 -> $40.07 (+60.3%)  trail  2.2h
  DMR          $25.75 -> $32.01 (+24.3%)  trail  0.7h
  rock         $26.07 -> $5.74 (-78.0%)  stop  0.2h
  QUOTA        $25.05 -> $22.06 (-11.9%)  stop  0.3h
  BEANIE       $24.90 -> $25.48 (+2.3%)  trail  0.3h
signals skipped by the sizer/risk rules: setup_rejected:few_buyers_now 19, setup_rejected:lp_not_locked 6, setup_rejected:sellers_dominate_now 5, setup_rejected:b_fresh 3, setup_rejected:dumping_now 1, cooldown_after_loss 1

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
equity $492.08 (-1.6%) | cash $492.08 | open 0 | max drawdown -5.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 7 | win 3/7 (43%) | avg net -4.4% | realized $-7.92 | expectancy $-1.13/trade
exits: trail 4, stop 3
  (n=7 < 100: noise, not evidence)
last trades:
  Up           $25.00 -> $32.13 (+28.5%)  trail  0.8h
  edgekit      $25.00 -> $25.32 (+1.3%)  trail  7.2h
  Calla        $25.60 -> $27.84 (+8.7%)  trail  1.0h
  Ganadi       $25.91 -> $21.99 (-15.1%)  stop  0.7h
  PUSHUP98     $25.29 -> $24.20 (-4.3%)  trail  0.3h
  nobody       $25.23 -> $20.58 (-18.4%)  stop  0.2h
  OpenNeon     $25.00 -> $17.04 (-31.8%)  stop  0.3h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 12

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $498.92 (-0.2%) | cash $498.92 | open 0 | max drawdown -1.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 0/1 (0%) | avg net -4.3% | realized $-1.08 | expectancy $-1.08/trade
exits: trail 1
  (n=1 < 100: noise, not evidence)
last trades:
  PUSHUP98     $25.00 -> $23.92 (-4.3%)  trail  0.3h
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 18

CORESIGHT ARCHIVE (763 calls archived, 763 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             763   763     1.48x    33%     7%
tier 1                   144   144     1.60x    40%    10%
tier 2                   420   420     1.45x    29%     5%
tier 3                   153   153     1.33x    33%     7%
tier 5                    46    46     1.73x    41%    11%
bundler 0%               150   150     1.59x    39%     9%
bundler >0-20%           153   153     1.46x    31%     4%
bundler >20%             460   460     1.43x    31%     7%
smart money 0            214   214     1.55x    36%    10%
smart money 1-4          245   245     1.40x    28%     4%
smart money 5+           304   304     1.51x    34%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
