# TrenchLab report

Updated: 2026-12-16 04:51 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           1519
passed SCOUT         10
  killed by SCORE    2
  killed by AUDIT    5
FINAL PASS           3

top kill reasons at first sighting (a pool can have several):
  few_unique_buyers             1431
  too_young                     1412
  liquidity_low                 1366
  volume_below_liquidity        1142
  sells_dominate                 463
  wash_churn                     416
  overheated                     159
  too_old                         82
  missing                         45
  coresight_call                   4

OUTCOMES (median price change from first sighting / first pass; 77 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    3    +2.9%   +18.9%   -99.8%      -      33%
SCOUT PASS, killed later      7   +14.2%    -1.3%   -18.8%      -      14%
KILLED (tracked)            217    +0.2%    +0.0%    +2.0%      -       9%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
coresight_call                  4     -0.1%       -       0%
too_old                         3     +5.2%       -       0%
too_young                       3     +6.6%       -       0%
liquidity_low                   1    +49.7%       -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         4       -         -      25%
70-79       3    -99.8%       -      33%
60-69       1       -         -       0%
<60         2    -18.8%       -       0%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none       25     +0.3%     +2.2%       -      16%
<15%        2    +24.2%       -         -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none       21     +0.2%     +2.2%       -      19%
<20%        3    +24.2%       -         -       0%
20%+        3    +29.9%       -         -       0%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%       27     +0.7%     +2.2%       -      15%
tokens analysed: 23 | helius credits today: 1401/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%    3    67%    +69.7%    +9.4%   -12.4%
   -6%     20%    3    67%    +69.7%    +9.4%   -12.4%
   -6%     30%    3    67%    +69.0%    +7.2%   -12.4%
  -10%     12%    3    67%    +73.0%    +9.4%    -2.4%
  -10%     20%    3    67%    +66.8%    +9.4%   -21.1%
  -10%     30%    3    67%    +66.1%    +7.2%   -21.1%
  -15%     12%    3    67%    +73.0%    +9.4%    -2.4%
  -15%     20%    3    67%    +66.8%    +9.4%   -21.1%
  -15%     30%    3    67%    +66.1%    +7.2%   -21.1%
  -25%     12%    3    67%    +73.0%    +9.4%    -2.4%
  -25%     20%    3    67%    +40.5%    +9.4%   -99.8%
  -25%     30%    3    67%    +39.8%    +7.2%   -99.8%
  best so far: stop -10%, trail from +12% -> avg +73.0% per trade over n=3
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10
equity                       $553.74       $517.26       $500.00       $500.00       $500.00
return                        +10.7%         +3.5%         +0.0%         +0.0%         +0.0%
closed trades                      3             0             0             0             0
win rate                         67%             -             -             -             -
avg net / trade               +72.1%             -             -             -             -
expectancy $/trade           $+17.91             -             -             -             -
max drawdown                   -3.8%         -0.9%          0.0%          0.0%          0.0%
open now                           0             1             0             0             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $553.74 (+10.7%) | cash $553.74 | open 0 | max drawdown -3.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 3 | win 2/3 (67%) | avg net +72.1% | realized $+53.74 | expectancy $+17.91/trade
exits: trail 2, stop 1
  (n=3 < 100: noise, not evidence)
last trades:
  Anthropig    $25.00 -> $22.20 (-11.2%)  stop  0.3h
  DMR          $24.86 -> $27.60 (+11.0%)  trail  1.3h
  BitBalls     $24.86 -> $78.66 (+216.4%)  trail  1.2h
signals skipped by the sizer/risk rules: already_traded_token 7

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $517.26 (+3.5%) | cash $475.00 | open 1 | max drawdown -0.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
open:
  BitBalls     cost $25.00  now $42.26 (+69.0%)  held 1.7h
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
  pricing: - | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
signals skipped by the sizer/risk rules: cs:liquidity_too_low 4

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: - | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 4

CORESIGHT ARCHIVE (745 calls archived, 745 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             745   745     1.48x    33%     7%
tier 1                   138   138     1.69x    41%    10%
tier 2                   411   411     1.44x    29%     6%
tier 3                   150   150     1.33x    33%     7%
tier 5                    46    46     1.73x    41%    11%
bundler 0%               144   144     1.65x    40%    10%
bundler >0-20%           147   147     1.46x    31%     4%
bundler >20%             454   454     1.42x    31%     7%
smart money 0            205   205     1.58x    37%    11%
smart money 1-4          239   239     1.40x    27%     5%
smart money 5+           301   301     1.51x    34%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
