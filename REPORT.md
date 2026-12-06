# TrenchLab report

Updated: 2026-12-06 02:42 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           4528
passed SCOUT         3
  killed by SCORE    0
  killed by AUDIT    1
FINAL PASS           2

top kill reasons at first sighting (a pool can have several):
  too_young                     4297
  few_unique_buyers             4288
  liquidity_low                 4099
  volume_below_liquidity        3172
  sells_dominate                1331
  wash_churn                    1204
  overheated                     422
  too_old                        205
  missing                        174
  copy_trade                       1

OUTCOMES (median price change from first sighting / first pass; 236 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    2    +7.3%   +34.7%      -        -       0%
SCOUT PASS, killed later      1   +13.1%   +42.5%      -        -       0%
KILLED (tracked)            579    +0.2%    +0.0%    -0.0%      -      20%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      15    -99.5%       -      27%
wash_churn                     10    +76.9%       -      10%
too_old                         3     -7.0%       -       0%
liquidity_low                   2    -25.0%       -     100%
copy_trade                      1       -         -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         1       -         -       0%
70-79       2       -         -       0%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none       44     +3.5%    -13.8%       -      16%
<15%       22    +24.3%     +5.8%       -       9%
bundled     n   +1h med   +4h med  +24h med   rug%
none       46     +1.6%     -0.6%       -      11%
<20%       20    +33.4%    -69.1%       -      20%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%       62    +16.6%     -0.6%       -      10%
20-40%      4    -99.6%    -99.5%       -      75%
tokens analysed: 57 | helius credits today: 634/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%    2    50%     -4.6%    -4.6%   -12.1%
   -6%     20%    2    50%     -4.6%    -4.6%   -12.1%
   -6%     30%    2     0%     -8.2%    -8.2%   -12.1%
  -10%     12%    2    50%     -5.9%    -5.9%   -14.6%
  -10%     20%    2    50%     -5.9%    -5.9%   -14.6%
  -10%     30%    2     0%     -9.4%    -9.4%   -14.6%
  -15%     12%    2    50%    -16.7%   -16.7%   -36.3%
  -15%     20%    2    50%    -16.7%   -16.7%   -36.3%
  -15%     30%    2     0%    -20.3%   -20.3%   -36.3%
  -25%     12%    2    50%    -16.7%   -16.7%   -36.3%
  -25%     20%    2    50%    -16.7%   -16.7%   -36.3%
  -25%     30%    2     0%    -20.3%   -20.3%   -36.3%
  best so far: stop -6%, trail from +12% -> avg -4.6% per trade over n=2
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C
started                  12-05 12:40   12-05 12:40   12-05 12:40
equity                       $498.33       $490.47       $491.13
return                         -0.3%         -1.9%         -1.8%
closed trades                      2             3             1
win rate                         50%            0%            0%
avg net / trade                -3.3%        -12.8%        -35.5%
expectancy $/trade            $-0.83        $-3.18        $-8.87
max drawdown                   -0.9%         -2.3%         -1.8%
open now                           0             0             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $498.33 (-0.3%) | cash $498.33 | open 0 | max drawdown -0.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 2 | win 1/2 (50%) | avg net -3.3% | realized $-1.67 | expectancy $-0.83/trade
exits: stop 1, trail 1
  (n=2 < 100: noise, not evidence)
last trades:
  MEMESTONK    $25.00 -> $22.29 (-10.8%)  stop  0.2h
  Blep         $24.86 -> $25.90 (+4.2%)  trail  0.5h
signals skipped by the sizer/risk rules: already_traded_token 7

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
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $491.13 (-1.8%) | cash $491.13 | open 0 | max drawdown -1.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 0/1 (0%) | avg net -35.5% | realized $-8.87 | expectancy $-8.87/trade
exits: mirror_sell 1
  (n=1 < 100: noise, not evidence)
last trades:
  Trev         $25.00 -> $16.13 (-35.5%)  mirror_sell  0.0h

BOOK C per wallet  (watching 3 wallets, 2 wallet trades seen)
wallet        label          closed  open  win%  avg net    P&L $
CdF2qk…TyLu   v2-pass             1     0    0%   -35.5%    -8.87
Drop wallets with negative expectancy after ~20 copied trades each.

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
