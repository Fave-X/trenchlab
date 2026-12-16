# TrenchLab report

Updated: 2026-12-16 18:32 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           5549
passed SCOUT         12
  killed by SCORE    2
  killed by AUDIT    6
FINAL PASS           4

top kill reasons at first sighting (a pool can have several):
  too_young                     5341
  few_unique_buyers             5278
  liquidity_low                 5124
  volume_below_liquidity        4053
  sells_dominate                1672
  wash_churn                    1370
  overheated                     555
  missing                        172
  too_old                        157
  coresight_call                  11

OUTCOMES (median price change from first sighting / first pass; 351 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    4    +2.0%   +12.5%   -12.3%      -      50%
SCOUT PASS, killed later      8   +12.8%    +3.2%   -99.2%      -      50%
KILLED (tracked)            671    +0.3%    -0.4%    -4.1%      -      21%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      14    -26.6%       -       7%
coresight_call                 11     -2.4%       -       9%
too_old                         4     +1.3%       -       0%
liquidity_low                   1    +49.7%       -       0%
wash_churn                      1       -         -       0%
sells_dominate                  1     +2.0%       -       0%
overheated                      1       -         -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         5    -99.6%       -      40%
70-79       4    -69.9%       -      75%
60-69       1    +15.8%       -       0%
<60         2    -27.1%       -      50%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none       56     +0.2%     +0.3%       -      20%
<15%       21    +18.6%     -0.5%       -       5%
bundled     n   +1h med   +4h med  +24h med   rug%
none       54     +0.2%     +0.3%       -      19%
<20%       19    +21.4%    -89.5%       -      11%
20%+        4    +29.9%       -         -       0%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%       77     +1.1%     -0.1%       -      16%
tokens analysed: 63 | helius credits today: 4076/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%    4    50%    +48.9%    -1.5%   -13.3%
   -6%     20%    4    50%    +48.9%    -1.5%   -13.3%
   -6%     30%    4    50%    +48.4%    -2.6%   -13.3%
  -10%     12%    4    50%    +50.8%    +3.5%   -15.8%
  -10%     20%    4    50%    +46.1%    -3.2%   -21.1%
  -10%     30%    4    50%    +45.6%    -4.3%   -21.1%
  -15%     12%    4    50%    +48.0%    +3.5%   -27.0%
  -15%     20%    4    50%    +43.3%    -5.9%   -27.0%
  -15%     30%    4    50%    +42.8%    -6.9%   -27.0%
  -25%     12%    4    50%    +46.5%    +3.5%   -32.9%
  -25%     20%    4    50%    +22.2%   -11.8%   -99.8%
  -25%     30%    4    50%    +21.6%   -12.8%   -99.8%
  best so far: stop -10%, trail from +12% -> avg +50.8% per trade over n=4
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10
equity                       $550.41       $521.33       $500.00       $500.04       $498.92
return                        +10.1%         +4.3%         +0.0%         +0.0%         -0.2%
closed trades                      4             2             0             6             1
win rate                         50%          100%             -           50%            0%
avg net / trade               +51.0%        +42.3%             -         +0.1%         -4.3%
expectancy $/trade           $+12.60       $+10.66             -        $+0.01        $-1.08
max drawdown                   -4.4%         -1.3%          0.0%         -3.5%         -1.5%
open now                           0             1             0             0             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $550.41 (+10.1%) | cash $550.41 | open 0 | max drawdown -4.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 4 | win 2/4 (50%) | avg net +51.0% | realized $+50.41 | expectancy $+12.60/trade
exits: stop 2, trail 2
  (n=4 < 100: noise, not evidence)
last trades:
  Anthropig    $25.00 -> $22.20 (-11.2%)  stop  0.3h
  DMR          $24.86 -> $27.60 (+11.0%)  trail  1.3h
  BitBalls     $24.86 -> $78.66 (+216.4%)  trail  1.2h
  Achi         $27.69 -> $24.36 (-12.0%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 33

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $521.33 (+4.3%) | cash $495.26 | open 1 | max drawdown -1.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 2 | win 2/2 (100%) | avg net +42.3% | realized $+21.33 | expectancy $+10.66/trade
exits: trail 2
  (n=2 < 100: noise, not evidence)
open:
  rock         cost $26.07  now $26.07 (+0.0%)  held 0.0h
last trades:
  BitBalls     $25.00 -> $40.07 (+60.3%)  trail  2.2h
  DMR          $25.75 -> $32.01 (+24.3%)  trail  0.7h
signals skipped by the sizer/risk rules: setup_rejected:lp_not_locked 6, setup_rejected:few_buyers_now 6, setup_rejected:sellers_dominate_now 2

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
equity $500.04 (+0.0%) | cash $500.04 | open 0 | max drawdown -3.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 6 | win 3/6 (50%) | avg net +0.1% | realized $+0.04 | expectancy $+0.01/trade
exits: trail 4, stop 2
  (n=6 < 100: noise, not evidence)
last trades:
  Up           $25.00 -> $32.13 (+28.5%)  trail  0.8h
  edgekit      $25.00 -> $25.32 (+1.3%)  trail  7.2h
  Calla        $25.60 -> $27.84 (+8.7%)  trail  1.0h
  Ganadi       $25.91 -> $21.99 (-15.1%)  stop  0.7h
  PUSHUP98     $25.29 -> $24.20 (-4.3%)  trail  0.3h
  nobody       $25.23 -> $20.58 (-18.4%)  stop  0.2h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 9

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
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 14

CORESIGHT ARCHIVE (757 calls archived, 757 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             757   757     1.48x    32%     7%
tier 1                   142   142     1.65x    40%    10%
tier 2                   418   418     1.45x    29%     6%
tier 3                   151   151     1.33x    33%     7%
tier 5                    46    46     1.73x    41%    11%
bundler 0%               148   148     1.60x    39%     9%
bundler >0-20%           153   153     1.46x    31%     4%
bundler >20%             456   456     1.42x    31%     7%
smart money 0            210   210     1.58x    36%    10%
smart money 1-4          243   243     1.40x    27%     5%
smart money 5+           304   304     1.51x    34%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
