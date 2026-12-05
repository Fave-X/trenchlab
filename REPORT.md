# TrenchLab report

Updated: 2026-12-05 15:41 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           1066
passed SCOUT         0
  killed by SCORE    0
  killed by AUDIT    0
FINAL PASS           0

top kill reasons at first sighting (a pool can have several):
  few_unique_buyers             1003
  too_young                      931
  liquidity_low                  906
  volume_below_liquidity         773
  sells_dominate                 361
  wash_churn                     285
  too_old                        124
  overheated                      87
  missing                         52

OUTCOMES (median price change from first sighting / first pass; 49 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
KILLED (tracked)            192    +0.0%    +0.4%      -        -       7%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
wash_churn                      4       -         -       0%
too_young                       2       -         -       0%
too_old                         1       -         -       0%
liquidity_low                   1       -         -       0%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none        7    +10.7%       -         -       0%
<15%        3    +25.4%       -         -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none        7    +10.7%       -         -       0%
<20%        3    +47.0%       -         -       0%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%       10    +18.1%       -         -       0%
tokens analysed: 10 | helius credits today: 564/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  no passes with price data yet - let it collect for a few days

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C
started                  12-05 12:40   12-05 12:40   12-05 12:40
equity                       $500.00       $500.00       $500.00
return                         +0.0%         +0.0%         +0.0%
closed trades                      0             0             0
win rate                           -             -             -
avg net / trade                    -             -             -
expectancy $/trade                 -             -             -
max drawdown                    0.0%          0.0%          0.0%
open now                           0             0             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: - | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: - | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
signals skipped by the sizer/risk rules: setup_rejected:dumping_now 2

================================================================
PAPER BOOK C: copy-trading watched wallets (30s delay, mirror exits)
  pricing: - | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)

BOOK C per wallet  (watching 3 wallets, 0 wallet trades seen)
  no copied trades yet

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
