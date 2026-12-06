# TrenchLab report

Updated: 2026-12-06 09:42 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           6634
passed SCOUT         6
  killed by SCORE    0
  killed by AUDIT    2
FINAL PASS           4

top kill reasons at first sighting (a pool can have several):
  too_young                     6365
  few_unique_buyers             6285
  liquidity_low                 6087
  volume_below_liquidity        4673
  sells_dominate                1952
  wash_churn                    1815
  overheated                     622
  too_old                        230
  missing                        205
  copy_trade                       3

OUTCOMES (median price change from first sighting / first pass; 346 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    4    -6.1%   +12.7%    -5.2%      -       0%
SCOUT PASS, killed later      2   +10.9%   +33.3%  -100.0%      -      50%
KILLED (tracked)            803    +0.4%    +0.0%    -0.7%      -      21%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      19    -99.6%       -      26%
wash_churn                     12    -11.5%       -       8%
too_old                         4     -0.6%       -       0%
copy_trade                      3    -63.1%       -       0%
liquidity_low                   2    -25.0%       -     100%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         1     +2.4%       -       0%
70-79       2    +34.9%       -       0%
60-69       3    -37.2%       -      33%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none       60    +12.2%    -13.8%       -      18%
<15%       33    +24.2%     +3.0%       -       6%
30%+        1    +23.8%       -         -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none       62     +3.3%     -1.0%       -      15%
<20%       30    +32.1%    -69.1%       -      13%
20%+        2    +28.6%       -         -       0%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%       90    +23.3%     -0.3%       -      10%
20-40%      4    -99.6%    -99.6%       -     100%
tokens analysed: 84 | helius credits today: 2071/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%    4    25%     -7.2%    -9.7%   -12.1%
   -6%     20%    4    25%     -7.2%    -9.7%   -12.1%
   -6%     30%    4    25%     -6.3%    -9.7%   -12.1%
  -10%     12%    4    50%     -4.8%    -3.7%   -14.6%
  -10%     20%    4    50%     -8.0%    -6.1%   -22.5%
  -10%     30%    4    25%    -11.3%   -14.5%   -22.5%
  -15%     12%    4    50%    -10.2%    -3.7%   -36.3%
  -15%     20%    4    50%    -13.4%   -10.1%   -36.3%
  -15%     30%    4    25%    -17.9%   -20.8%   -36.3%
  -25%     12%    4    50%    -10.2%    -3.7%   -36.3%
  -25%     20%    4    50%    -16.4%   -16.0%   -36.3%
  -25%     30%    4    25%    -17.5%   -20.0%   -36.3%
  best so far: stop -10%, trail from +12% -> avg -4.8% per trade over n=4
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C
started                  12-05 12:40   12-05 12:40   12-05 12:40
equity                       $490.40       $488.95       $484.96
return                         -1.9%         -2.2%         -3.0%
closed trades                      4             3             3
win rate                         25%            0%           33%
avg net / trade                -9.6%        -12.8%        -19.6%
expectancy $/trade            $-2.40        $-3.18        $-5.01
max drawdown                   -2.7%         -2.6%         -5.3%
open now                           0             2             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $490.40 (-1.9%) | cash $490.40 | open 0 | max drawdown -2.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 4 | win 1/4 (25%) | avg net -9.6% | realized $-9.60 | expectancy $-2.40/trade
exits: stop 3, trail 1
  (n=4 < 100: noise, not evidence)
last trades:
  MEMESTONK    $25.00 -> $22.29 (-10.8%)  stop  0.2h
  Blep         $24.86 -> $25.90 (+4.2%)  trail  0.5h
  PMC          $24.92 -> $19.57 (-21.5%)  stop  0.5h
  qrBTC        $24.92 -> $22.33 (-10.4%)  stop  2.7h
signals skipped by the sizer/risk rules: already_traded_token 14

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $488.95 (-2.2%) | cash $441.34 | open 2 | max drawdown -2.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 3 | win 0/3 (0%) | avg net -12.8% | realized $-9.53 | expectancy $-3.18/trade
exits: stop 3
  (n=3 < 100: noise, not evidence)
open:
  PMC          cost $24.52  now $23.00 (-6.2%)  held 1.0h
  qrBTC        cost $24.61  now $24.61 (+0.0%)  held 0.0h
last trades:
  QBTC         $25.00 -> $21.57 (-13.7%)  stop  0.3h
  QAURA        $24.83 -> $22.17 (-10.7%)  stop  0.5h
  P=NIS        $24.70 -> $21.26 (-13.9%)  stop  0.7h
signals skipped by the sizer/risk rules: setup_rejected:dumping_now 5, setup_rejected:b_bundled 2, cooldown_after_loss 1

================================================================
PAPER BOOK C: copy-trading watched wallets (30s delay, mirror exits)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $484.96 (-3.0%) | cash $484.96 | open 0 | max drawdown -5.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 3 | win 1/3 (33%) | avg net -19.6% | realized $-15.04 | expectancy $-5.01/trade
exits: mirror_sell 3
  (n=3 < 100: noise, not evidence)
last trades:
  Trev         $25.00 -> $16.13 (-35.5%)  mirror_sell  0.0h
  DICKBUTT     $24.56 -> $7.06 (-71.3%)  mirror_sell  0.2h
  CURV         $23.68 -> $35.01 (+47.9%)  mirror_sell  0.2h

BOOK C per wallet  (watching 3 wallets, 9 wallet trades seen)
wallet        label          closed  open  win%  avg net    P&L $
HSq83t…YPbW   v2-near-hold4       2     0   50%   -11.7%    -6.17
CdF2qk…TyLu   v2-pass             1     0    0%   -35.5%    -8.87
Drop wallets with negative expectancy after ~20 copied trades each.

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
