# TrenchLab report

Updated: 2026-12-11 17:33 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           91
passed SCOUT         2
  killed by SCORE    0
  killed by AUDIT    1
FINAL PASS           1

top kill reasons at first sighting (a pool can have several):
  few_unique_buyers               65
  volume_below_liquidity          63
  liquidity_low                   55
  too_young                       54
  sells_dominate                  28
  too_old                         28
  wash_churn                      26
  overheated                       6
  missing                          4
  lp_not_locked                    1

OUTCOMES (median price change from first sighting / first pass; 0 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    1      -        -        -        -       0%
SCOUT PASS, killed later      1      -        -        -        -       0%
KILLED (tracked)             41      -        -        -        -       0%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_old                         2       -         -       0%
liquidity_low                   1       -         -       0%
volume_below_liquidity          1       -         -       0%
coresight_call                  1       -         -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         1       -         -       0%
60-69       1       -         -       0%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none        4       -         -         -       0%
<15%        2       -         -         -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none        5       -         -         -       0%
<20%        1       -         -         -       0%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%        6       -         -         -       0%
tokens analysed: 4 | helius credits today: 287/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E
started                  12-11 17:30   12-11 17:30   12-11 17:30   12-11 17:30   12-11 17:30
equity                       $500.00       $500.00       $500.00       $500.00       $500.00
return                         +0.0%         +0.0%         +0.0%         +0.0%         +0.0%
closed trades                      0             0             0             0             0
win rate                           -             -             -             -             -
avg net / trade                    -             -             -             -             -
expectancy $/trade                 -             -             -             -             -
max drawdown                    0.0%          0.0%          0.0%          0.0%          0.0%
open now                           1             0             0             0             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-11 17:30 UTC
================================================================
equity $500.00 (+0.0%) | cash $475.00 | open 1 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
open:
  PUNCH        cost $25.00  now $25.00 (+0.0%)  held 0.0h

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
  pricing: - | start $500.00 on 2026-12-11 17:30 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
signals skipped by the sizer/risk rules: cs:liquidity_too_low 1

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: - | start $500.00 on 2026-12-11 17:30 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 1

CORESIGHT ARCHIVE (759 calls archived, 757 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             759   757     1.50x    34%     7%
tier 1                   118   118     1.72x    42%     7%
tier 2                   411   410     1.48x    32%     6%
tier 3                   185   184     1.43x    34%     9%
tier 5                    45    45     1.67x    38%    11%
bundler 0%               128   128     1.62x    40%     6%
bundler >0-20%           156   156     1.42x    31%     5%
bundler >20%             475   473     1.51x    34%     8%
smart money 0            146   144     1.57x    39%     7%
smart money 1-4          241   241     1.44x    30%     6%
smart money 5+           372   372     1.57x    35%     8%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
