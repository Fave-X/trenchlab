# TrenchLab report

Updated: 2026-12-16 00:21 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           124
passed SCOUT         2
  killed by SCORE    1
  killed by AUDIT    0
FINAL PASS           1

top kill reasons at first sighting (a pool can have several):
  few_unique_buyers              100
  too_young                       83
  liquidity_low                   80
  volume_below_liquidity          79
  sells_dominate                  48
  too_old                         31
  wash_churn                      29
  missing                         11
  overheated                      10
  coresight_call                   2

OUTCOMES (median price change from first sighting / first pass; 1 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    1      -        -        -        -       0%
SCOUT PASS, killed later      1      -        -        -        -       0%
KILLED (tracked)             44      -        -        -        -       0%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
coresight_call                  2       -         -       0%
too_old                         1       -         -       0%
wash_churn                      1       -         -       0%
volume_below_liquidity          1       -         -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
70-79       1       -         -       0%
<60         1       -         -       0%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none        6       -         -         -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none        6       -         -         -       0%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%        6       -         -         -       0%
tokens analysed: 6 | helius credits today: 422/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%    1   100%     +2.0%    +2.0%    +2.0%
   -6%     20%    1   100%     +2.0%    +2.0%    +2.0%
   -6%     30%    1   100%     +2.0%    +2.0%    +2.0%
  -10%     12%    1   100%     +2.0%    +2.0%    +2.0%
  -10%     20%    1   100%     +2.0%    +2.0%    +2.0%
  -10%     30%    1   100%     +2.0%    +2.0%    +2.0%
  -15%     12%    1   100%     +2.0%    +2.0%    +2.0%
  -15%     20%    1   100%     +2.0%    +2.0%    +2.0%
  -15%     30%    1   100%     +2.0%    +2.0%    +2.0%
  -25%     12%    1   100%     +2.0%    +2.0%    +2.0%
  -25%     20%    1   100%     +2.0%    +2.0%    +2.0%
  -25%     30%    1   100%     +2.0%    +2.0%    +2.0%
  best so far: stop -6%, trail from +12% -> avg +2.0% per trade over n=1
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10
equity                       $500.86       $500.00       $500.00       $500.00       $500.00
return                         +0.2%         +0.0%         +0.0%         +0.0%         +0.0%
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
equity $500.86 (+0.2%) | cash $475.00 | open 1 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
open:
  Anthropig    cost $25.00  now $25.86 (+3.4%)  held 0.2h
signals skipped by the sizer/risk rules: already_traded_token 1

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
