# TrenchLab report

Updated: 2026-12-06 01:52 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           4267
passed SCOUT         3
  killed by SCORE    0
  killed by AUDIT    1
FINAL PASS           2

top kill reasons at first sighting (a pool can have several):
  too_young                     4046
  few_unique_buyers             4036
  liquidity_low                 3868
  volume_below_liquidity        3001
  sells_dominate                1248
  wash_churn                    1123
  overheated                     402
  too_old                        196
  missing                        157
  copy_trade                       1

OUTCOMES (median price change from first sighting / first pass; 222 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    2   -11.1%   +34.7%      -        -       0%
SCOUT PASS, killed later      1   +13.1%   +42.5%      -        -       0%
KILLED (tracked)            552    +0.2%    +0.0%    +0.0%      -      19%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      14    -99.5%       -      29%
wash_churn                      9    +76.9%       -      11%
too_old                         2     -7.0%       -       0%
liquidity_low                   2    -25.0%       -     100%
copy_trade                      1       -         -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
70-79       2       -         -       0%
60-69       1       -         -       0%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none       39     +3.5%    -13.8%       -      18%
<15%       20    +25.4%     +5.8%       -      10%
bundled     n   +1h med   +4h med  +24h med   rug%
none       40     +2.4%     -1.0%       -      12%
<20%       19    +33.4%    -70.7%       -      21%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%       56    +19.5%     -0.6%       -      11%
20-40%      3    -99.6%    -99.5%       -     100%
tokens analysed: 51 | helius credits today: 303/25000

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
equity                       $497.29       $490.47       $491.13
return                         -0.5%         -1.9%         -1.8%
closed trades                      1             3             1
win rate                          0%            0%            0%
avg net / trade               -10.8%        -12.8%        -35.5%
expectancy $/trade            $-2.71        $-3.18        $-8.87
max drawdown                   -0.5%         -2.3%         -1.8%
open now                           1             0             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $497.29 (-0.5%) | cash $472.43 | open 1 | max drawdown -0.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 0/1 (0%) | avg net -10.8% | realized $-2.71 | expectancy $-2.71/trade
exits: stop 1
  (n=1 < 100: noise, not evidence)
open:
  Blep         cost $24.86  now $24.86 (+0.0%)  held 0.0h
last trades:
  MEMESTONK    $25.00 -> $22.29 (-10.8%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 2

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
