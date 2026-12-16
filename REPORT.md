# TrenchLab report

Updated: 2026-12-16 00:12 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           75
passed SCOUT         1
  killed by SCORE    0
  killed by AUDIT    0
FINAL PASS           1

top kill reasons at first sighting (a pool can have several):
  few_unique_buyers               57
  volume_below_liquidity          49
  too_young                       36
  liquidity_low                   33
  too_old                         29
  sells_dominate                  28
  wash_churn                      20
  missing                         11
  overheated                       4
  coresight_call                   2

OUTCOMES (median price change from first sighting / first pass; 0 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    1      -        -        -        -       0%
KILLED (tracked)             37      -        -        -        -       0%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
wash_churn                      2       -         -       0%
coresight_call                  2       -         -       0%
too_old                         1       -         -       0%
volume_below_liquidity          1       -         -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
70-79       1       -         -       0%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none        4       -         -         -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none        4       -         -         -       0%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%        4       -         -         -       0%
tokens analysed: 4 | helius credits today: 320/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10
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
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $500.00 (+0.0%) | cash $475.00 | open 1 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
open:
  Anthropig    cost $25.00  now $25.00 (+0.0%)  held 0.0h

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: - | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)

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
signals skipped by the sizer/risk rules: cs:liquidity_too_low 2

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: - | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 2

CORESIGHT ARCHIVE (743 calls archived, 743 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             743   743     1.48x    33%     7%
tier 1                   138   138     1.69x    41%    10%
tier 2                   409   409     1.44x    29%     5%
tier 3                   150   150     1.33x    33%     7%
tier 5                    46    46     1.73x    41%    11%
bundler 0%               144   144     1.65x    40%    10%
bundler >0-20%           146   146     1.46x    31%     4%
bundler >20%             453   453     1.42x    31%     7%
smart money 0            203   203     1.58x    37%    11%
smart money 1-4          239   239     1.40x    27%     4%
smart money 5+           301   301     1.51x    34%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
