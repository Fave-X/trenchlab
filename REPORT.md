# TrenchLab report

Updated: 2026-12-10 12:12 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           36212
passed SCOUT         79
  killed by SCORE    5
  killed by AUDIT    41
FINAL PASS           33

top kill reasons at first sighting (a pool can have several):
  too_young                    35426
  few_unique_buyers            34122
  liquidity_low                33537
  volume_below_liquidity       25317
  sells_dominate               10563
  wash_churn                    8699
  overheated                    3441
  missing                       1112
  too_old                        538
  copy_trade                      30

OUTCOMES (median price change from first sighting / first pass; 2132 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   33    -0.2%    -8.2%   -17.5%   -99.4%    64%
SCOUT PASS, killed later     46   +12.8%   +28.7%    +4.0%   -94.4%    30%
KILLED (tracked)           4139    +4.0%    -0.2%   -52.5%    +7.3%    26%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     148    -99.0%       -      20%
wash_churn                     43    -39.6%       -      19%
copy_trade                     30    -20.2%    -57.6%     0%
too_old                        13     -2.1%     +4.8%    15%
liquidity_low                  13    -52.6%       -      54%
volume_below_liquidity          6    +12.2%       -      83%
overheated                      6     +0.0%       -      17%
sells_dominate                  1    +37.6%       -     100%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        30    +28.8%    -92.0%    27%
70-79      32    -12.8%    -99.3%    53%
60-69      13    -23.1%    -99.7%    54%
<60         4    +12.0%    -94.4%    75%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      300    +13.7%     -1.6%    -66.9%    25%
<15%      235    +26.5%     +3.1%     +5.1%    17%
15-30%      3     -0.2%     -0.0%     +1.5%    33%
30%+       24     +0.0%     -0.2%       -      17%
bundled     n   +1h med   +4h med  +24h med   rug%
none      286     +1.6%     +0.0%    -36.6%    24%
<20%      252    +28.7%    -11.2%    -94.0%    18%
20%+       24    +21.7%    -98.8%       -      21%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      554    +21.8%     +0.0%    -43.5%    21%
20-40%      5    -99.6%    -99.6%       -      80%
40%+        3    +39.6%       -         -       0%
tokens analysed: 537 | helius credits today: 3396/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   33    18%    -12.3%   -12.0%   -66.8%
   -6%     20%   33    18%    -14.8%   -12.1%   -85.4%
   -6%     30%   33    18%    -14.6%   -12.1%   -85.4%
  -10%     12%   33    21%    -15.3%   -14.6%   -66.8%
  -10%     20%   33    24%    -18.0%   -15.9%   -85.4%
  -10%     30%   33    18%    -19.1%   -16.2%   -85.4%
  -15%     12%   33    33%    -10.0%   -13.7%   -66.8%
  -15%     20%   33    36%    -12.7%   -19.6%   -85.4%
  -15%     30%   33    30%    -14.3%   -20.4%   -85.4%
  -25%     12%   33    36%     -1.7%    -9.3%   -66.8%
  -25%     20%   33    39%     -4.8%   -13.7%   -85.4%
  -25%     30%   33    39%     -3.4%   -28.7%   -85.4%
  best so far: stop -25%, trail from +12% -> avg -1.7% per trade over n=33
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C
started                  12-05 12:40   12-05 12:40   12-05 12:40
equity                       $410.73       $459.55       $402.50
return                        -17.9%         -8.1%        -19.5%
closed trades                     26            23            33
win rate                         19%           22%           18%
avg net / trade               -14.8%         -7.2%        -12.9%
expectancy $/trade            $-3.40        $-1.76        $-2.95
max drawdown                  -18.5%        -11.0%        -19.5%
open now                           1             0             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $410.73 (-17.9%) | cash $391.02 | open 1 | max drawdown -18.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 26 | win 5/26 (19%) | avg net -14.8% | realized $-88.40 | expectancy $-3.40/trade
exits: stop 21, trail 5
  (n=26 < 100: noise, not evidence)
open:
  SC           cost $20.58  now $19.71 (-4.2%)  held 0.2h
last trades:
  BITCAT       $21.25 -> $25.99 (+22.3%)  trail  0.3h
  LDR          $21.49 -> $19.00 (-11.6%)  stop  0.2h
  TWO          $21.37 -> $17.97 (-15.9%)  stop  0.2h
  Cupsey       $21.40 -> $15.03 (-29.8%)  stop  0.2h
  REVBTC       $21.20 -> $23.73 (+11.9%)  trail  0.8h
  CLAWDE       $21.00 -> $18.70 (-11.0%)  stop  0.2h
  QEPE         $20.89 -> $17.31 (-17.2%)  stop  0.2h
  SHRINCS      $20.71 -> $18.10 (-12.6%)  stop  0.8h
signals skipped by the sizer/risk rules: already_traded_token 183, daily_loss_limit 39, cooldown_after_loss 5, max_open_positions 2

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $459.55 (-8.1%) | cash $459.55 | open 0 | max drawdown -11.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 23 | win 5/23 (22%) | avg net -7.2% | realized $-40.45 | expectancy $-1.76/trade
exits: stop 18, trail 5
  (n=23 < 100: noise, not evidence)
last trades:
  MIM          $23.24 -> $19.94 (-14.2%)  stop  0.2h
  GRINDOOR     $23.34 -> $25.86 (+10.8%)  trail  1.7h
  Flokimas     $23.30 -> $20.45 (-12.2%)  stop  0.3h
  URANUS       $23.16 -> $20.04 (-13.5%)  stop  0.8h
  BITCAT       $23.00 -> $17.62 (-23.4%)  stop  0.7h
  UEI          $22.73 -> $20.30 (-10.7%)  stop  0.3h
  QEPE         $22.61 -> $18.45 (-18.4%)  stop  0.2h
  SHRINCS      $22.41 -> $33.85 (+51.0%)  trail  1.5h
signals skipped by the sizer/risk rules: setup_rejected:few_buyers_now 66, setup_rejected:top10_concentrated 17, setup_rejected:dumping_now 16, setup_rejected:volume_dried_up 10, setup_rejected:sellers_dominate_now 9, cooldown_after_loss 9, setup_rejected:lp_not_locked 8, setup_rejected:rc_danger:Low Liquidity 3, setup_rejected:b_bundled 2, max_open_positions 2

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
