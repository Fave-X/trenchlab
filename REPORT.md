# TrenchLab report

Updated: 2026-12-16 10:32 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           3208
passed SCOUT         12
  killed by SCORE    2
  killed by AUDIT    6
FINAL PASS           4

top kill reasons at first sighting (a pool can have several):
  too_young                     3052
  few_unique_buyers             3041
  liquidity_low                 2975
  volume_below_liquidity        2368
  sells_dominate                 941
  wash_churn                     860
  overheated                     343
  too_old                        122
  missing                         58
  coresight_call                   6

OUTCOMES (median price change from first sighting / first pass; 204 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    4    +2.9%   +18.9%   +15.8%      -      50%
SCOUT PASS, killed later      8   +12.8%    -0.6%   -99.2%      -      50%
KILLED (tracked)            429    +0.3%    +0.0%    -1.7%      -      18%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      10     +6.6%       -       0%
coresight_call                  6     -0.1%       -       0%
too_old                         3     +2.2%       -       0%
liquidity_low                   1    +49.7%       -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         5    -99.6%       -      40%
70-79       3    -99.5%       -     100%
60-69       2    +15.8%       -       0%
<60         2    -27.1%       -      50%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none       35     +0.5%     +2.0%       -      29%
<15%        8    +24.5%       -         -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none       31     +0.2%     +2.0%       -      32%
<20%        8    +24.5%       -         -       0%
20%+        4    +29.9%       -         -       0%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%       43     +1.2%     +2.0%       -      23%
tokens analysed: 39 | helius credits today: 2256/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%    4    50%    +48.9%    -1.5%   -13.3%
   -6%     20%    4    50%    +48.9%    -1.5%   -13.3%
   -6%     30%    4    50%    +48.4%    -2.6%   -13.3%
  -10%     12%    4    50%    +51.4%    +3.5%   -13.3%
  -10%     20%    4    50%    +46.8%    -1.9%   -21.1%
  -10%     30%    4    50%    +46.2%    -3.0%   -21.1%
  -15%     12%    4    50%    +51.4%    +3.5%   -13.3%
  -15%     20%    4    50%    +46.8%    -1.9%   -21.1%
  -15%     30%    4    50%    +46.2%    -3.0%   -21.1%
  -25%     12%    4    50%    +51.4%    +3.5%   -13.3%
  -25%     20%    4    50%    +27.1%    -1.9%   -99.8%
  -25%     30%    4    50%    +26.5%    -3.0%   -99.8%
  best so far: stop -10%, trail from +12% -> avg +51.4% per trade over n=4
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10
equity                       $550.41       $515.07       $500.00       $504.26       $500.00
return                        +10.1%         +3.0%         +0.0%         +0.9%         +0.0%
closed trades                      4             1             0             0             0
win rate                         50%          100%             -             -             -
avg net / trade               +51.0%        +60.3%             -             -             -
expectancy $/trade           $+12.60       $+15.07             -             -             -
max drawdown                   -4.4%         -0.9%          0.0%         -1.0%          0.0%
open now                           0             0             0             2             0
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
signals skipped by the sizer/risk rules: already_traded_token 8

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
equity $504.26 (+0.9%) | cash $450.00 | open 2 | max drawdown -1.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
open:
  edgekit      cost $25.00  now $23.77 (-4.9%)  held 4.5h
  Up           cost $25.00  now $30.50 (+22.0%)  held 0.5h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 5

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: - | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 7

CORESIGHT ARCHIVE (748 calls archived, 748 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             748   748     1.47x    32%     7%
tier 1                   139   139     1.69x    40%    10%
tier 2                   413   413     1.44x    29%     6%
tier 3                   150   150     1.33x    33%     7%
tier 5                    46    46     1.73x    41%    11%
bundler 0%               145   145     1.61x    39%    10%
bundler >0-20%           149   149     1.43x    30%     4%
bundler >20%             454   454     1.42x    31%     7%
smart money 0            206   206     1.55x    36%    11%
smart money 1-4          239   239     1.40x    27%     5%
smart money 5+           303   303     1.50x    34%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
