# TrenchLab report

Updated: 2026-12-05 20:32 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           2568
passed SCOUT         1
  killed by SCORE    0
  killed by AUDIT    1
FINAL PASS           0

top kill reasons at first sighting (a pool can have several):
  few_unique_buyers             2424
  too_young                     2398
  liquidity_low                 2275
  volume_below_liquidity        1782
  sells_dominate                 782
  wash_churn                     686
  overheated                     233
  too_old                        155
  missing                        115

OUTCOMES (median price change from first sighting / first pass; 130 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
SCOUT PASS, killed later      1   +13.1%   +42.5%      -        -       0%
KILLED (tracked)            357    +0.1%    +0.2%    +0.3%      -      13%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                       9   +221.2%       -      22%
wash_churn                      5    +76.9%       -       0%
too_old                         2     -7.0%       -       0%
liquidity_low                   2    +46.8%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
70-79       1       -         -       0%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none       23     +0.2%    -13.8%       -      13%
<15%        8    +42.5%   +139.3%       -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none       21     +5.4%     -7.4%       -      14%
<20%       10    +44.8%   +221.2%       -       0%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%       29    +23.4%     -1.0%       -       3%
20-40%      2    -99.6%       -         -     100%
tokens analysed: 30 | helius credits today: 1827/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  no passes with price data yet - let it collect for a few days

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C
started                  12-05 12:40   12-05 12:40   12-05 12:40
equity                       $500.00       $493.68       $500.00
return                         +0.0%         -1.3%         +0.0%
closed trades                      0             2             0
win rate                           -            0%             -
avg net / trade                    -        -12.2%             -
expectancy $/trade                 -        $-3.04             -
max drawdown                    0.0%         -1.7%          0.0%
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
equity $493.68 (-1.3%) | cash $469.21 | open 1 | max drawdown -1.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 2 | win 0/2 (0%) | avg net -12.2% | realized $-6.09 | expectancy $-3.04/trade
exits: stop 2
  (n=2 < 100: noise, not evidence)
open:
  P=NIS        cost $24.70  now $24.47 (-0.9%)  held 0.5h
last trades:
  QBTC         $25.00 -> $21.57 (-13.7%)  stop  0.3h
  QAURA        $24.83 -> $22.17 (-10.7%)  stop  0.5h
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
