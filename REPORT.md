# TrenchLab report

Updated: 2026-12-05 17:01 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           1486
passed SCOUT         0
  killed by SCORE    0
  killed by AUDIT    0
FINAL PASS           0

top kill reasons at first sighting (a pool can have several):
  few_unique_buyers             1403
  too_young                     1337
  liquidity_low                 1293
  volume_below_liquidity        1053
  sells_dominate                 484
  wash_churn                     389
  too_old                        137
  overheated                     118
  missing                         64

OUTCOMES (median price change from first sighting / first pass; 54 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
KILLED (tracked)            243    +0.1%    +0.5%    -0.6%      -       7%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
wash_churn                      4       -         -       0%
too_old                         2    -13.8%       -       0%
too_young                       2       -         -       0%
liquidity_low                   1    +46.8%       -       0%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none       12    +17.0%    -35.5%       -       0%
<15%        3    +28.3%       -         -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none       12    +17.0%    -35.5%       -       0%
<20%        3    +39.1%       -         -       0%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%       15    +24.1%    -35.5%       -       0%
tokens analysed: 14 | helius credits today: 792/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  no passes with price data yet - let it collect for a few days

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C
started                  12-05 12:40   12-05 12:40   12-05 12:40
equity                       $500.00       $495.07       $500.00
return                         +0.0%         -1.0%         +0.0%
closed trades                      0             1             0
win rate                           -            0%             -
avg net / trade                    -        -13.7%             -
expectancy $/trade                 -        $-3.43             -
max drawdown                    0.0%         -1.4%          0.0%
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
equity $495.07 (-1.0%) | cash $471.74 | open 1 | max drawdown -1.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 0/1 (0%) | avg net -13.7% | realized $-3.43 | expectancy $-3.43/trade
exits: stop 1
  (n=1 < 100: noise, not evidence)
open:
  QAURA        cost $24.83  now $23.33 (-6.1%)  held 0.4h
last trades:
  QBTC         $25.00 -> $21.57 (-13.7%)  stop  0.3h
signals skipped by the sizer/risk rules: setup_rejected:dumping_now 2, cooldown_after_loss 1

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
