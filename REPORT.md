# TrenchLab report

Updated: 2026-12-05 15:51 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           1112
passed SCOUT         0
  killed by SCORE    0
  killed by AUDIT    0
FINAL PASS           0

top kill reasons at first sighting (a pool can have several):
  few_unique_buyers             1045
  too_young                      975
  liquidity_low                  948
  volume_below_liquidity         800
  sells_dominate                 374
  wash_churn                     302
  too_old                        126
  overheated                      91
  missing                         52

OUTCOMES (median price change from first sighting / first pass; 50 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
KILLED (tracked)            200    +0.0%    +0.3%      -        -       8%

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
none        9     -7.7%       -         -       0%
<15%        3    +28.3%       -         -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none        9     -7.7%       -         -       0%
<20%        3    +39.1%       -         -       0%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%       12    +18.1%       -         -       0%
tokens analysed: 12 | helius credits today: 654/25000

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
open now                           0             1             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: - | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $500.00 (+0.0%) | cash $475.00 | open 1 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
open:
  QBTC         cost $25.00  now $25.00 (+0.0%)  held 0.0h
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
