# TrenchLab report

Updated: 2026-12-05 23:42 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           3542
passed SCOUT         2
  killed by SCORE    0
  killed by AUDIT    1
FINAL PASS           1

top kill reasons at first sighting (a pool can have several):
  few_unique_buyers             3342
  too_young                     3336
  liquidity_low                 3201
  volume_below_liquidity        2484
  sells_dominate                1063
  wash_churn                     929
  overheated                     322
  too_old                        182
  missing                        123

OUTCOMES (median price change from first sighting / first pass; 192 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    1   -11.1%      -        -        -       0%
SCOUT PASS, killed later      1   +13.1%   +42.5%      -        -       0%
KILLED (tracked)            484    +0.1%    +0.1%    +0.0%      -      17%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      13    -99.5%       -      23%
wash_churn                      9    +76.9%       -       0%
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
none       36     +5.4%    -13.8%       -      14%
<15%       18    +25.4%     +5.8%       -      11%
bundled     n   +1h med   +4h med  +24h med   rug%
none       37     +4.8%     -0.3%       -      11%
<20%       17    +37.8%    +75.3%       -      18%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%       51    +19.5%     -0.1%       -      10%
20-40%      3    -99.6%    -99.5%       -      67%
tokens analysed: 48 | helius credits today: 2867/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%    1     0%    -12.1%   -12.1%   -12.1%
   -6%     20%    1     0%    -12.1%   -12.1%   -12.1%
   -6%     30%    1     0%    -12.1%   -12.1%   -12.1%
  -10%     12%    1     0%    -14.6%   -14.6%   -14.6%
  -10%     20%    1     0%    -14.6%   -14.6%   -14.6%
  -10%     30%    1     0%    -14.6%   -14.6%   -14.6%
  -15%     12%    1     0%    -36.3%   -36.3%   -36.3%
  -15%     20%    1     0%    -36.3%   -36.3%   -36.3%
  -15%     30%    1     0%    -36.3%   -36.3%   -36.3%
  -25%     12%    1     0%    -36.3%   -36.3%   -36.3%
  -25%     20%    1     0%    -36.3%   -36.3%   -36.3%
  -25%     30%    1     0%    -36.3%   -36.3%   -36.3%
  best so far: stop -6%, trail from +12% -> avg -12.1% per trade over n=1
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C
started                  12-05 12:40   12-05 12:40   12-05 12:40
equity                       $497.29       $490.47       $500.00
return                         -0.5%         -1.9%         +0.0%
closed trades                      1             3             0
win rate                          0%            0%             -
avg net / trade               -10.8%        -12.8%             -
expectancy $/trade            $-2.71        $-3.18             -
max drawdown                   -0.5%         -2.3%          0.0%
open now                           0             0             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $497.29 (-0.5%) | cash $497.29 | open 0 | max drawdown -0.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 0/1 (0%) | avg net -10.8% | realized $-2.71 | expectancy $-2.71/trade
exits: stop 1
  (n=1 < 100: noise, not evidence)
last trades:
  MEMESTONK    $25.00 -> $22.29 (-10.8%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 1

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
signals skipped by the sizer/risk rules: setup_rejected:dumping_now 3, cooldown_after_loss 1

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
