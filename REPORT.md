# TrenchLab report

Updated: 2026-12-16 14:12 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           4275
passed SCOUT         12
  killed by SCORE    2
  killed by AUDIT    6
FINAL PASS           4

top kill reasons at first sighting (a pool can have several):
  too_young                     4085
  few_unique_buyers             4052
  liquidity_low                 3977
  volume_below_liquidity        3152
  sells_dominate                1275
  wash_churn                    1132
  overheated                     450
  too_old                        144
  missing                         79
  coresight_call                   8

OUTCOMES (median price change from first sighting / first pass; 285 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    4    +2.0%   +12.5%   +15.8%      -      50%
SCOUT PASS, killed later      8   +12.8%    +3.2%   -99.2%      -      50%
KILLED (tracked)            565    +0.3%    -0.2%    -1.9%      -      21%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      13     +6.6%       -       8%
coresight_call                  8     -0.2%       -       0%
too_old                         3     +2.2%       -       0%
liquidity_low                   1    +49.7%       -       0%
wash_churn                      1       -         -       0%
sells_dominate                  1       -         -       0%
overheated                      1       -         -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         5    -99.6%       -      40%
70-79       4    -99.5%       -      75%
60-69       1    +15.8%       -       0%
<60         2    -27.1%       -      50%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none       50     +0.3%     +2.0%       -      20%
<15%       13    +24.5%       -         -       8%
bundled     n   +1h med   +4h med  +24h med   rug%
none       45     +0.2%     +2.0%       -      22%
<20%       14    +26.5%       -         -       7%
20%+        4    +29.9%       -         -       0%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%       63     +2.7%     +2.0%       -      17%
tokens analysed: 53 | helius credits today: 3318/25000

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
equity                       $550.41       $515.07       $500.00       $512.63       $506.77
return                        +10.1%         +3.0%         +0.0%         +2.5%         +1.4%
closed trades                      4             1             0             4             0
win rate                         50%          100%             -           75%             -
avg net / trade               +51.0%        +60.3%             -         +5.9%             -
expectancy $/trade           $+12.60       $+15.07             -        $+1.44             -
max drawdown                   -4.4%         -0.9%          0.0%         -2.4%          0.0%
open now                           0             0             0             1             1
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
signals skipped by the sizer/risk rules: already_traded_token 25

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $515.07 (+3.0%) | cash $515.07 | open 0 | max drawdown -0.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 1/1 (100%) | avg net +60.3% | realized $+15.07 | expectancy $+15.07/trade
exits: trail 1
  (n=1 < 100: noise, not evidence)
last trades:
  BitBalls     $25.00 -> $40.07 (+60.3%)  trail  2.2h
signals skipped by the sizer/risk rules: setup_rejected:lp_not_locked 6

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
equity $512.63 (+2.5%) | cash $480.49 | open 1 | max drawdown -2.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 4 | win 3/4 (75%) | avg net +5.9% | realized $+5.78 | expectancy $+1.44/trade
exits: trail 3, stop 1
  (n=4 < 100: noise, not evidence)
open:
  PUSHUP98     cost $25.29  now $32.14 (+27.1%)  held 0.2h
last trades:
  Up           $25.00 -> $32.13 (+28.5%)  trail  0.8h
  edgekit      $25.00 -> $25.32 (+1.3%)  trail  7.2h
  Calla        $25.60 -> $27.84 (+8.7%)  trail  1.0h
  Ganadi       $25.91 -> $21.99 (-15.1%)  stop  0.7h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 5

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $506.77 (+1.4%) | cash $475.00 | open 1 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
open:
  PUSHUP98     cost $25.00  now $31.77 (+27.1%)  held 0.2h
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 9

CORESIGHT ARCHIVE (751 calls archived, 751 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             751   751     1.48x    33%     7%
tier 1                   140   140     1.65x    40%    10%
tier 2                   414   414     1.44x    29%     6%
tier 3                   151   151     1.34x    34%     8%
tier 5                    46    46     1.73x    41%    11%
bundler 0%               146   146     1.60x    39%    10%
bundler >0-20%           150   150     1.47x    31%     5%
bundler >20%             455   455     1.42x    31%     7%
smart money 0            207   207     1.52x    36%    11%
smart money 1-4          240   240     1.40x    27%     5%
smart money 5+           304   304     1.52x    35%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
