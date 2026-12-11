# TrenchLab report

Updated: 2026-12-11 21:51 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           1421
passed SCOUT         3
  killed by SCORE    0
  killed by AUDIT    2
FINAL PASS           1

top kill reasons at first sighting (a pool can have several):
  too_young                     1336
  few_unique_buyers             1317
  liquidity_low                 1276
  volume_below_liquidity        1072
  sells_dominate                 474
  wash_churn                     329
  overheated                     131
  too_old                         59
  missing                         47
  coresight_call                   9

OUTCOMES (median price change from first sighting / first pass; 50 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    1   -36.4%   -52.8%   -62.3%      -       0%
SCOUT PASS, killed later      2    -1.9%   -32.7%    -7.6%      -      50%
KILLED (tracked)            190    -0.0%    -0.6%    -0.1%      -      18%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
coresight_call                  9    -80.8%       -      11%
wash_churn                      5       -         -       0%
too_young                       5       -         -      20%
too_old                         3    -29.9%       -       0%
liquidity_low                   2       -         -       0%
volume_below_liquidity          1     +6.8%       -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         1    +84.7%       -       0%
70-79       1    -99.8%       -     100%
60-69       1    -62.3%       -       0%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none       18     +0.6%    -30.0%       -      17%
<15%       12     +0.7%    -27.7%       -       8%
15-30%      1     +0.4%     +1.9%       -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none       19     +0.3%    -30.0%       -      16%
<20%       12    +19.7%     +6.8%       -       8%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%       31     +0.6%    -29.9%       -      13%
tokens analysed: 27 | helius credits today: 1492/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%    1     0%    -38.9%   -38.9%   -38.9%
   -6%     20%    1     0%    -38.9%   -38.9%   -38.9%
   -6%     30%    1     0%    -38.9%   -38.9%   -38.9%
  -10%     12%    1     0%    -38.9%   -38.9%   -38.9%
  -10%     20%    1     0%    -38.9%   -38.9%   -38.9%
  -10%     30%    1     0%    -38.9%   -38.9%   -38.9%
  -15%     12%    1     0%    -38.9%   -38.9%   -38.9%
  -15%     20%    1     0%    -38.9%   -38.9%   -38.9%
  -15%     30%    1     0%    -38.9%   -38.9%   -38.9%
  -25%     12%    1     0%    -38.9%   -38.9%   -38.9%
  -25%     20%    1     0%    -38.9%   -38.9%   -38.9%
  -25%     30%    1     0%    -38.9%   -38.9%   -38.9%
  best so far: stop -6%, trail from +12% -> avg -38.9% per trade over n=1
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E
started                  12-11 17:30   12-11 17:30   12-11 17:30   12-11 17:30   12-11 17:30
equity                       $490.46       $500.00       $500.00       $482.59       $500.00
return                         -1.9%         +0.0%         +0.0%         -3.5%         +0.0%
closed trades                      1             0             0             3             0
win rate                          0%             -             -            0%             -
avg net / trade               -38.2%             -             -        -65.4%             -
expectancy $/trade            $-9.54             -             -       $-15.86             -
max drawdown                   -2.2%          0.0%          0.0%        -11.7%          0.0%
open now                           0             0             0             1             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-11 17:30 UTC
================================================================
equity $490.46 (-1.9%) | cash $490.46 | open 0 | max drawdown -2.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 0/1 (0%) | avg net -38.2% | realized $-9.54 | expectancy $-9.54/trade
exits: stop 1
  (n=1 < 100: noise, not evidence)
last trades:
  PUNCH        $25.00 -> $15.46 (-38.2%)  stop  0.3h

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: - | start $500.00 on 2026-12-11 17:30 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)

================================================================
PAPER BOOK C: copy-trading watched wallets (30s delay, mirror exits)
  pricing: - | start $500.00 on 2026-12-11 17:30 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)

BOOK C per wallet  (watching 3 wallets, 0 wallet trades seen)
  no copied trades yet

================================================================
PAPER BOOK D: CoreSight alerts (raw, 15m Starter delay)
  pricing: model | start $500.00 on 2026-12-11 17:30 UTC
================================================================
equity $482.59 (-3.5%) | cash $429.19 | open 1 | max drawdown -11.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 3 | win 0/3 (0%) | avg net -65.4% | realized $-47.58 | expectancy $-15.86/trade
exits: stop 3
  (n=3 < 100: noise, not evidence)
open:
  FIPUNCH      cost $23.23  now $53.39 (+129.9%)  held 1.2h
last trades:
  XBOBOYCOTT   $25.00 -> $0.19 (-99.2%)  stop  0.3h
  BROS         $23.76 -> $13.23 (-44.3%)  stop  0.2h
  KEYSTONE     $23.23 -> $10.99 (-52.7%)  stop  0.2h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 5

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: - | start $500.00 on 2026-12-11 17:30 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 7, cs_e:top10_high 1, cs_e:bundler_high 1

CORESIGHT ARCHIVE (767 calls archived, 766 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             767   766     1.50x    34%     7%
tier 1                   118   118     1.75x    42%     8%
tier 2                   418   417     1.48x    32%     6%
tier 3                   186   186     1.41x    33%     9%
tier 5                    45    45     1.79x    40%    11%
bundler 0%               128   128     1.66x    41%     8%
bundler >0-20%           157   157     1.43x    31%     5%
bundler >20%             482   481     1.51x    34%     8%
smart money 0            151   151     1.58x    38%     8%
smart money 1-4          243   243     1.44x    30%     6%
smart money 5+           373   372     1.57x    35%     8%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
