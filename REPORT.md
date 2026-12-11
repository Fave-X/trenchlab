# TrenchLab report

Updated: 2026-12-11 03:12 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           40781
passed SCOUT         93
  killed by SCORE    6
  killed by AUDIT    48
FINAL PASS           39

top kill reasons at first sighting (a pool can have several):
  too_young                    39955
  few_unique_buyers            38472
  liquidity_low                37848
  volume_below_liquidity       28565
  sells_dominate               11912
  wash_churn                    9713
  overheated                    3889
  missing                       1237
  too_old                        567
  copy_trade                      30

OUTCOMES (median price change from first sighting / first pass; 2335 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   39    -0.5%    -7.5%   -12.7%   -99.4%    59%
SCOUT PASS, killed later     54   +13.9%   +28.7%    +5.7%   -94.4%    31%
KILLED (tracked)           4543    +4.2%    -0.3%   -57.6%    +6.0%    27%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     168    -99.0%       -      21%
wash_churn                     47    -80.3%       -      21%
copy_trade                     30    -20.2%    -54.5%     0%
too_old                        13     -2.1%     +4.8%    15%
liquidity_low                  13    -52.6%       -      62%
volume_below_liquidity          7    +12.2%       -      86%
overheated                      6     +0.0%       -      17%
sells_dominate                  1    +37.6%       -     100%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        34    +44.6%    -90.1%    24%
70-79      41    -22.5%    -99.4%    51%
60-69      14    -26.4%    -99.6%    57%
<60         4    +12.0%    -94.4%    75%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      337    +14.4%     -1.0%    -70.0%    25%
<15%      275    +26.5%     +2.0%     +7.2%    19%
15-30%      3     -0.2%     -0.0%     +1.5%    33%
30%+       25     +0.2%     -0.4%       -      16%
bundled     n   +1h med   +4h med  +24h med   rug%
none      324     +1.5%     -0.3%    -29.8%    25%
<20%      292    +29.4%     +2.6%    -97.0%    19%
20%+       24    +22.8%    -99.0%       -      25%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      632    +21.5%     -0.1%    -33.2%    22%
20-40%      5    -99.6%    -99.6%       -      80%
40%+        3    +39.6%       -         -       0%
tokens analysed: 607 | helius credits today: 1498/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   37    22%     -7.7%   -12.0%   -66.8%
   -6%     20%   37    22%     -9.9%   -12.1%   -85.4%
   -6%     30%   37    22%     -9.8%   -12.1%   -85.4%
  -10%     12%   37    27%    -10.3%   -14.6%   -66.8%
  -10%     20%   37    30%    -12.7%   -15.9%   -85.4%
  -10%     30%   37    24%    -13.7%   -16.0%   -85.4%
  -15%     12%   37    41%     -4.0%    -9.7%   -66.8%
  -15%     20%   37    43%     -6.4%   -18.8%   -85.4%
  -15%     30%   37    38%     -7.8%   -20.0%   -85.4%
  -25%     12%   37    43%     +2.8%    -6.4%   -66.8%
  -25%     20%   37    46%     +0.1%    -9.3%   -85.4%
  -25%     30%   37    46%     +1.3%   -28.0%   -85.4%
  best so far: stop -25%, trail from +12% -> avg +2.8% per trade over n=37
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C
started                  12-05 12:40   12-05 12:40   12-05 12:40
equity                       $445.23       $449.78       $402.50
return                        -11.0%        -10.0%        -19.5%
closed trades                     30            27            33
win rate                         27%           22%           18%
avg net / trade                -7.4%         -7.7%        -12.9%
expectancy $/trade            $-1.83        $-1.86        $-2.95
max drawdown                  -18.9%        -11.0%        -19.5%
open now                           2             1             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $445.23 (-11.0%) | cash $400.71 | open 2 | max drawdown -18.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 30 | win 8/30 (27%) | avg net -7.4% | realized $-54.77 | expectancy $-1.83/trade
exits: stop 22, trail 8
  (n=30 < 100: noise, not evidence)
open:
  MOONCAT      cost $22.26  now $22.26 (+0.0%)  held 0.0h
  QWOJAK       cost $22.26  now $22.26 (+0.0%)  held 0.0h
last trades:
  REVBTC       $21.20 -> $23.73 (+11.9%)  trail  0.8h
  CLAWDE       $21.00 -> $18.70 (-11.0%)  stop  0.2h
  QEPE         $20.89 -> $17.31 (-17.2%)  stop  0.2h
  SHRINCS      $20.71 -> $18.10 (-12.6%)  stop  0.8h
  SC           $20.58 -> $17.49 (-15.0%)  stop  0.3h
  BITPE        $20.64 -> $29.13 (+41.2%)  trail  0.5h
  QLAUDIA      $20.43 -> $44.75 (+119.0%)  trail  1.0h
  bob          $22.36 -> $26.27 (+17.5%)  trail  0.4h
signals skipped by the sizer/risk rules: already_traded_token 206, daily_loss_limit 39, max_open_positions 6, cooldown_after_loss 5

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $449.78 (-10.0%) | cash $427.29 | open 1 | max drawdown -11.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 27 | win 6/27 (22%) | avg net -7.7% | realized $-50.22 | expectancy $-1.86/trade
exits: stop 21, trail 6
  (n=27 < 100: noise, not evidence)
open:
  MOONCAT      cost $22.49  now $22.49 (+0.0%)  held 0.0h
last trades:
  BITCAT       $23.00 -> $17.62 (-23.4%)  stop  0.7h
  UEI          $22.73 -> $20.30 (-10.7%)  stop  0.3h
  QEPE         $22.61 -> $18.45 (-18.4%)  stop  0.2h
  SHRINCS      $22.41 -> $33.85 (+51.0%)  trail  1.5h
  bob          $22.98 -> $25.83 (+12.4%)  trail  1.2h
  PQC          $23.12 -> $17.10 (-26.0%)  stop  0.2h
  BITPE        $22.82 -> $19.61 (-14.0%)  stop  0.8h
  PUMPCHAN     $22.66 -> $19.27 (-15.0%)  stop  1.0h
signals skipped by the sizer/risk rules: setup_rejected:few_buyers_now 70, setup_rejected:dumping_now 18, setup_rejected:top10_concentrated 17, setup_rejected:volume_dried_up 16, setup_rejected:lp_not_locked 12, setup_rejected:sellers_dominate_now 9, cooldown_after_loss 9, setup_rejected:rc_danger:Low Liquidity 3, setup_rejected:b_bundled 2, max_open_positions 2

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
