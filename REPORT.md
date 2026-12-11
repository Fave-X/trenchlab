# TrenchLab report

Updated: 2026-12-11 10:42 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           43052
passed SCOUT         95
  killed by SCORE    6
  killed by AUDIT    49
FINAL PASS           40

top kill reasons at first sighting (a pool can have several):
  too_young                    42199
  few_unique_buyers            40622
  liquidity_low                39996
  volume_below_liquidity       30170
  sells_dominate               12520
  wash_churn                   10343
  overheated                    4106
  missing                       1292
  too_old                        583
  copy_trade                      30

OUTCOMES (median price change from first sighting / first pass; 2437 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   40    -0.2%    -6.0%    -7.9%   -99.4%    57%
SCOUT PASS, killed later     55   +13.9%   +28.7%    +4.0%   -89.0%    31%
KILLED (tracked)           4761    +4.5%    -0.2%   -59.3%    +6.0%    27%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     180    -99.0%       -      21%
wash_churn                     49     +2.7%       -      20%
copy_trade                     30    -20.2%    -54.5%     0%
liquidity_low                  15    -52.6%       -      53%
too_old                        13     -2.1%     +4.8%    15%
volume_below_liquidity          7    +12.0%       -      86%
overheated                      7     +0.0%       -      14%
sells_dominate                  1    +37.6%       -     100%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        36    +44.6%    -81.6%    22%
70-79      41    -22.5%    -99.4%    51%
60-69      14    -26.4%    -99.6%    57%
<60         4    +12.0%    -89.0%    75%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      351    +15.6%     -1.9%    -68.5%    26%
<15%      297    +26.5%     +2.4%     +4.9%    18%
15-30%      3     -0.2%     -0.0%     +1.5%    33%
30%+       25     +0.2%     -0.4%       -      16%
bundled     n   +1h med   +4h med  +24h med   rug%
none      342     +3.1%     -0.5%    -23.2%    25%
<20%      308    +29.4%     +2.6%    -94.0%    19%
20%+       26    +21.7%    -98.8%       -      23%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      668    +21.8%     -0.3%    -33.2%    22%
20-40%      5    -99.6%    -99.6%       -      80%
40%+        3    +39.6%       -         -       0%
tokens analysed: 638 | helius credits today: 3648/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   40    22%     -7.5%   -12.0%   -66.8%
   -6%     20%   40    22%     -9.5%   -12.3%   -85.4%
   -6%     30%   40    22%     -9.4%   -12.3%   -85.4%
  -10%     12%   40    28%     -9.9%   -15.1%   -66.8%
  -10%     20%   40    30%    -12.1%   -15.8%   -85.4%
  -10%     30%   40    25%    -13.0%   -16.0%   -85.4%
  -15%     12%   40    42%     -2.2%    -8.0%   -66.8%
  -15%     20%   40    45%     -4.4%   -16.3%   -85.4%
  -15%     30%   40    40%     -5.7%   -19.8%   -85.4%
  -25%     12%   40    45%     +4.1%    -4.9%   -66.8%
  -25%     20%   40    48%     +1.6%    -7.9%   -85.4%
  -25%     30%   40    48%     +2.7%   -20.9%   -85.4%
  best so far: stop -25%, trail from +12% -> avg +4.1% per trade over n=40
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C
started                  12-05 12:40   12-05 12:40   12-05 12:40
equity                       $442.60       $450.22       $402.50
return                        -11.5%        -10.0%        -19.5%
closed trades                     33            29            33
win rate                         27%           24%           18%
avg net / trade                -7.1%         -7.1%        -12.9%
expectancy $/trade            $-1.74        $-1.72        $-2.95
max drawdown                  -18.9%        -11.1%        -19.5%
open now                           0             1             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $442.60 (-11.5%) | cash $442.60 | open 0 | max drawdown -18.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 33 | win 9/33 (27%) | avg net -7.1% | realized $-57.40 | expectancy $-1.74/trade
exits: stop 24, trail 9
  (n=33 < 100: noise, not evidence)
last trades:
  SHRINCS      $20.71 -> $18.10 (-12.6%)  stop  0.8h
  SC           $20.58 -> $17.49 (-15.0%)  stop  0.3h
  BITPE        $20.64 -> $29.13 (+41.2%)  trail  0.5h
  QLAUDIA      $20.43 -> $44.75 (+119.0%)  trail  1.0h
  bob          $22.36 -> $26.27 (+17.5%)  trail  0.4h
  MOONCAT      $22.26 -> $19.03 (-14.5%)  stop  0.2h
  Minechy      $22.76 -> $16.02 (-29.6%)  stop  0.2h
  QWOJAK       $22.26 -> $29.59 (+32.9%)  trail  3.0h
signals skipped by the sizer/risk rules: already_traded_token 236, daily_loss_limit 39, max_open_positions 6, cooldown_after_loss 5

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $450.22 (-10.0%) | cash $427.71 | open 1 | max drawdown -11.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 29 | win 7/29 (24%) | avg net -7.1% | realized $-49.78 | expectancy $-1.72/trade
exits: stop 22, trail 7
  (n=29 < 100: noise, not evidence)
open:
  パンチ          cost $22.51  now $22.51 (+0.0%)  held 0.0h
last trades:
  QEPE         $22.61 -> $18.45 (-18.4%)  stop  0.2h
  SHRINCS      $22.41 -> $33.85 (+51.0%)  trail  1.5h
  bob          $22.98 -> $25.83 (+12.4%)  trail  1.2h
  PQC          $23.12 -> $17.10 (-26.0%)  stop  0.2h
  BITPE        $22.82 -> $19.61 (-14.0%)  stop  0.8h
  PUMPCHAN     $22.66 -> $19.27 (-15.0%)  stop  1.0h
  MOONCAT      $22.49 -> $18.82 (-16.3%)  stop  0.2h
  Minechy      $22.31 -> $26.42 (+18.4%)  trail  1.3h
signals skipped by the sizer/risk rules: setup_rejected:few_buyers_now 70, setup_rejected:lp_not_locked 25, setup_rejected:dumping_now 20, setup_rejected:top10_concentrated 17, setup_rejected:volume_dried_up 16, setup_rejected:sellers_dominate_now 9, cooldown_after_loss 9, setup_rejected:rc_danger:Low Liquidity 3, setup_rejected:b_bundled 2, max_open_positions 2

================================================================
PAPER BOOK C: copy-trading watched wallets (30s delay, mirror exits)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $402.50 (-19.5%) | cash $402.50 | open 0 | max drawdown -19.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 33 | win 6/33 (18%) | avg net -12.9% | realized $-97.50 | expectancy $-2.95/trade
exits: mirror_sell 33
  (n=33 < 100: noise, not evidence)
last trades:
  FOG          $21.86 -> $15.74 (-28.0%)  mirror_sell  0.0h
  CIG          $21.55 -> $17.05 (-20.9%)  mirror_sell  0.0h
  BitKing      $21.33 -> $20.58 (-3.5%)  mirror_sell  1.2h
  PLUG         $21.29 -> $13.79 (-35.2%)  mirror_sell  0.0h
  Ola          $20.91 -> $18.62 (-11.0%)  mirror_sell  0.0h
  TAP          $20.80 -> $19.00 (-8.6%)  mirror_sell  0.0h
  BITTY        $20.80 -> $19.89 (-4.4%)  mirror_sell  1.8h
  SHRINCSnet   $20.69 -> $9.94 (-52.0%)  mirror_sell  0.0h
signals skipped by the sizer/risk rules: copy:no_price_at_delay 4, copy:no_pool 1, copy:liquidity_too_low 1

BOOK C per wallet  (watching 3 wallets, 123 wallet trades seen)
wallet        label          closed  open  win%  avg net    P&L $
CdF2qk…TyLu   v2-pass             3     0   33%    -7.7%    -6.15
HSq83t…YPbW   v2-near-hold4      30     0   17%   -13.4%   -91.36
Drop wallets with negative expectancy after ~20 copied trades each.

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
