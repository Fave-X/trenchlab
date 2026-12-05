# TrenchLab report

Updated: 2026-12-05 22:51 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           3267
passed SCOUT         2
  killed by SCORE    0
  killed by AUDIT    1
FINAL PASS           1

top kill reasons at first sighting (a pool can have several):
  too_young                     3081
  few_unique_buyers             3080
  liquidity_low                 2939
  volume_below_liquidity        2291
  sells_dominate                 973
  wash_churn                     859
  overheated                     300
  too_old                        166
  missing                        121

OUTCOMES (median price change from first sighting / first pass; 175 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    1      -        -        -        -       0%
SCOUT PASS, killed later      1   +13.1%   +42.5%      -        -       0%
KILLED (tracked)            442    +0.2%    +0.1%    +0.0%      -      16%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      12    -99.5%       -      25%
wash_churn                      7    +76.9%       -       0%
too_old                         2     -7.0%       -       0%
liquidity_low                   2    +46.8%       -     100%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
70-79       1       -         -       0%
60-69       1       -         -       0%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none       32     +0.2%    -19.7%       -      16%
<15%       12    +34.5%    +97.0%       -       8%
bundled     n   +1h med   +4h med  +24h med   rug%
none       29    +10.7%     -7.4%       -      14%
<20%       15    +34.5%   +221.2%       -      13%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%       42    +23.4%     -0.6%       -      10%
20-40%      2    -99.6%    -99.5%       -     100%
tokens analysed: 43 | helius credits today: 2562/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C
started                  12-05 12:40   12-05 12:40   12-05 12:40
equity                       $500.00       $490.47       $500.00
return                         +0.0%         -1.9%         +0.0%
closed trades                      0             3             0
win rate                           -            0%             -
avg net / trade                    -        -12.8%             -
expectancy $/trade                 -        $-3.18             -
max drawdown                    0.0%         -2.3%          0.0%
open now                           1             0             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $500.00 (+0.0%) | cash $475.00 | open 1 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
open:
  MEMESTONK    cost $25.00  now $25.00 (+0.0%)  held 0.0h

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $490.47 (-1.9%) | cash $490.47 | open 0 | max drawdown -2.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 3 | win 0/3 (0%) | avg net -12.8% | realized $-9.53 | expectancy $-3.18/trade
exits: stop 3
  (n=3 < 100: noise, not evidence)
last trades:
  QBTC         $25.00 -> $21.57 (-13.7%)  stop  0.3h
  QAURA        $24.83 -> $22.17 (-10.7%)  stop  0.5h
  P=NIS        $24.70 -> $21.26 (-13.9%)  stop  0.7h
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
