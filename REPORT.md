# TrenchLab report

Updated: 2026-12-10 19:22 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           38313
passed SCOUT         89
  killed by SCORE    6
  killed by AUDIT    46
FINAL PASS           37

top kill reasons at first sighting (a pool can have several):
  too_young                    37519
  few_unique_buyers            36116
  liquidity_low                35490
  volume_below_liquidity       26811
  sells_dominate               11181
  wash_churn                    9173
  overheated                    3637
  missing                       1200
  too_old                        542
  copy_trade                      30

OUTCOMES (median price change from first sighting / first pass; 2241 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   37    +0.1%    -7.9%   -12.7%   -99.3%    57%
SCOUT PASS, killed later     52   +13.0%   +29.3%    +4.0%   -94.4%    29%
KILLED (tracked)           4323    +4.4%    -0.2%   -55.4%    +7.1%    26%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     160    -99.0%       -      21%
wash_churn                     44    -39.6%       -      20%
copy_trade                     30    -20.2%    -57.6%     0%
too_old                        13     -2.1%     +4.8%    15%
liquidity_low                  13    -52.6%       -      62%
volume_below_liquidity          6    +12.2%       -      83%
overheated                      6     +0.0%       -      17%
sells_dominate                  1    +37.6%       -     100%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        33    +28.8%    -92.0%    24%
70-79      38     -3.1%    -99.3%    47%
60-69      14    -23.1%    -99.6%    50%
<60         4    +12.0%    -94.4%    75%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      315    +15.1%     -1.0%    -66.2%    24%
<15%      262    +27.6%     +1.1%     +7.2%    18%
15-30%      3     -0.2%     -0.0%     +1.5%    33%
30%+       25     +0.2%     -0.2%       -      16%
bundled     n   +1h med   +4h med  +24h med   rug%
none      306     +1.6%     -0.1%    -11.2%    23%
<20%      276    +29.7%    -11.2%    -94.0%    19%
20%+       23    +22.3%    -99.0%       -      22%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      597    +22.0%     -0.2%    -16.7%    21%
20-40%      5    -99.6%    -99.6%       -      80%
40%+        3    +39.6%       -         -       0%
tokens analysed: 574 | helius credits today: 5828/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   37    24%     -6.1%   -12.0%   -66.8%
   -6%     20%   37    24%     -8.4%   -12.1%   -85.4%
   -6%     30%   37    24%     -8.2%   -12.1%   -85.4%
  -10%     12%   37    27%     -8.9%   -14.6%   -66.8%
  -10%     20%   37    30%    -11.3%   -15.5%   -85.4%
  -10%     30%   37    24%    -12.2%   -15.9%   -85.4%
  -15%     12%   37    41%     -2.6%    -9.7%   -66.8%
  -15%     20%   37    43%     -5.0%   -13.7%   -85.4%
  -15%     30%   37    38%     -6.4%   -19.6%   -85.4%
  -25%     12%   37    43%     +4.8%    -6.4%   -66.8%
  -25%     20%   37    46%     +2.1%    -9.3%   -85.4%
  -25%     30%   37    46%     +3.3%   -13.7%   -85.4%
  best so far: stop -25%, trail from +12% -> avg +4.8% per trade over n=37
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C
started                  12-05 12:40   12-05 12:40   12-05 12:40
equity                       $449.27       $462.95       $402.50
return                        -10.1%         -7.4%        -19.5%
closed trades                     27            23            33
win rate                         19%           22%           18%
avg net / trade               -14.8%         -7.2%        -12.9%
expectancy $/trade            $-3.39        $-1.76        $-2.95
max drawdown                  -18.9%        -11.0%        -19.5%
open now                           2             1             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $449.27 (-10.1%) | cash $367.44 | open 2 | max drawdown -18.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 27 | win 5/27 (19%) | avg net -14.8% | realized $-91.49 | expectancy $-3.39/trade
exits: stop 22, trail 5
  (n=27 < 100: noise, not evidence)
open:
  QLAUDIA      cost $20.43  now $49.09 (+140.3%)  held 0.7h
  BITPE        cost $20.64  now $32.74 (+58.6%)  held 0.4h
last trades:
  LDR          $21.49 -> $19.00 (-11.6%)  stop  0.2h
  TWO          $21.37 -> $17.97 (-15.9%)  stop  0.2h
  Cupsey       $21.40 -> $15.03 (-29.8%)  stop  0.2h
  REVBTC       $21.20 -> $23.73 (+11.9%)  trail  0.8h
  CLAWDE       $21.00 -> $18.70 (-11.0%)  stop  0.2h
  QEPE         $20.89 -> $17.31 (-17.2%)  stop  0.2h
  SHRINCS      $20.71 -> $18.10 (-12.6%)  stop  0.8h
  SC           $20.58 -> $17.49 (-15.0%)  stop  0.3h
signals skipped by the sizer/risk rules: already_traded_token 193, daily_loss_limit 39, max_open_positions 5, cooldown_after_loss 5

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $462.95 (-7.4%) | cash $436.57 | open 1 | max drawdown -11.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 23 | win 5/23 (22%) | avg net -7.2% | realized $-40.45 | expectancy $-1.76/trade
exits: stop 18, trail 5
  (n=23 < 100: noise, not evidence)
open:
  bob          cost $22.98  now $26.38 (+14.8%)  held 0.5h
last trades:
  MIM          $23.24 -> $19.94 (-14.2%)  stop  0.2h
  GRINDOOR     $23.34 -> $25.86 (+10.8%)  trail  1.7h
  Flokimas     $23.30 -> $20.45 (-12.2%)  stop  0.3h
  URANUS       $23.16 -> $20.04 (-13.5%)  stop  0.8h
  BITCAT       $23.00 -> $17.62 (-23.4%)  stop  0.7h
  UEI          $22.73 -> $20.30 (-10.7%)  stop  0.3h
  QEPE         $22.61 -> $18.45 (-18.4%)  stop  0.2h
  SHRINCS      $22.41 -> $33.85 (+51.0%)  trail  1.5h
signals skipped by the sizer/risk rules: setup_rejected:few_buyers_now 67, setup_rejected:top10_concentrated 17, setup_rejected:volume_dried_up 16, setup_rejected:dumping_now 16, setup_rejected:sellers_dominate_now 9, cooldown_after_loss 9, setup_rejected:lp_not_locked 8, setup_rejected:rc_danger:Low Liquidity 3, setup_rejected:b_bundled 2, max_open_positions 2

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
