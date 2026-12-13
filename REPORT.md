# TrenchLab report

Updated: 2026-12-13 22:21 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           215
passed SCOUT         1
  killed by SCORE    0
  killed by AUDIT    0
FINAL PASS           1

top kill reasons at first sighting (a pool can have several):
  few_unique_buyers              178
  volume_below_liquidity         165
  too_young                      165
  liquidity_low                  163
  sells_dominate                  85
  too_old                         38
  wash_churn                      34
  overheated                      16
  missing                          9
  coresight_call                   2

OUTCOMES (median price change from first sighting / first pass; 3 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    1   +12.2%      -        -        -       0%
KILLED (tracked)             53    -0.4%      -        -        -       0%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_old                         2       -         -       0%
wash_churn                      2       -         -       0%
coresight_call                  2       -         -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
60-69       1       -         -       0%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none        7       -         -         -       0%
<15%        2       -         -         -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none        9       -         -         -       0%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%        9       -         -         -       0%
tokens analysed: 7 | helius credits today: 389/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%    1   100%     +7.8%    +7.8%    +7.8%
   -6%     20%    1   100%     +7.8%    +7.8%    +7.8%
   -6%     30%    1   100%     +7.8%    +7.8%    +7.8%
  -10%     12%    1   100%     +7.8%    +7.8%    +7.8%
  -10%     20%    1   100%     +7.8%    +7.8%    +7.8%
  -10%     30%    1   100%     +7.8%    +7.8%    +7.8%
  -15%     12%    1   100%     +7.8%    +7.8%    +7.8%
  -15%     20%    1   100%     +7.8%    +7.8%    +7.8%
  -15%     30%    1   100%     +7.8%    +7.8%    +7.8%
  -25%     12%    1   100%     +7.8%    +7.8%    +7.8%
  -25%     20%    1   100%     +7.8%    +7.8%    +7.8%
  -25%     30%    1   100%     +7.8%    +7.8%    +7.8%
  best so far: stop -6%, trail from +12% -> avg +7.8% per trade over n=1
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E
started                  12-13 22:00   12-13 22:00   12-13 22:00   12-13 22:00   12-13 22:00
equity                       $502.32       $500.00       $500.00       $500.00       $500.00
return                         +0.5%         +0.0%         +0.0%         +0.0%         +0.0%
closed trades                      0             0             0             0             0
win rate                           -             -             -             -             -
avg net / trade                    -             -             -             -             -
expectancy $/trade                 -             -             -             -             -
max drawdown                    0.0%          0.0%          0.0%          0.0%          0.0%
open now                           1             0             0             0             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-13 22:00 UTC
================================================================
equity $502.32 (+0.5%) | cash $475.00 | open 1 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
open:
  ORDILINK     cost $25.00  now $27.32 (+9.3%)  held 0.3h

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: - | start $500.00 on 2026-12-13 22:00 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)

================================================================
PAPER BOOK C: copy-trading watched wallets (30s delay, mirror exits)
  pricing: - | start $500.00 on 2026-12-13 22:00 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)

BOOK C per wallet  (watching 3 wallets, 0 wallet trades seen)
  no copied trades yet

================================================================
PAPER BOOK D: CoreSight alerts (raw, 15m Starter delay)
  pricing: - | start $500.00 on 2026-12-13 22:00 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
signals skipped by the sizer/risk rules: cs:liquidity_too_low 2

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: - | start $500.00 on 2026-12-13 22:00 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 2

CORESIGHT ARCHIVE (751 calls archived, 751 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             751   751     1.48x    33%     7%
tier 1                   132   132     1.67x    40%     8%
tier 2                   410   410     1.44x    30%     5%
tier 3                   163   163     1.36x    34%     9%
tier 5                    46    46     1.87x    43%    11%
bundler 0%               141   141     1.58x    38%     8%
bundler >0-20%           146   146     1.42x    32%     4%
bundler >20%             464   464     1.45x    32%     7%
smart money 0            185   185     1.51x    37%     9%
smart money 1-4          233   233     1.41x    28%     4%
smart money 5+           333   333     1.56x    35%     8%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
