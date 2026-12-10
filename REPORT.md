# TrenchLab report

Updated: 2026-12-10 02:22 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           33315
passed SCOUT         77
  killed by SCORE    5
  killed by AUDIT    41
FINAL PASS           31

top kill reasons at first sighting (a pool can have several):
  too_young                    32572
  few_unique_buyers            31386
  liquidity_low                30827
  volume_below_liquidity       23255
  sells_dominate                9763
  wash_churn                    7957
  overheated                    3138
  missing                       1037
  too_old                        507
  copy_trade                      30

OUTCOMES (median price change from first sighting / first pass; 1969 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   31    -0.2%    -8.9%   -22.5%   -99.4%    61%
SCOUT PASS, killed later     46   +12.8%   +28.7%    +5.7%   -94.4%    30%
KILLED (tracked)           3810    +3.6%    -0.2%   -43.2%    +7.4%    25%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     135    -99.5%       -      21%
wash_churn                     42    -39.6%       -      19%
copy_trade                     30    -38.2%    -45.9%     0%
liquidity_low                  13    -47.6%       -      54%
too_old                        12     -2.3%     +4.8%     8%
overheated                      6     +0.0%       -      17%
volume_below_liquidity          5    +12.5%       -      80%
sells_dominate                  1    +37.6%       -     100%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        28    +11.6%    -92.0%    29%
70-79      31    -22.5%    -99.3%    48%
60-69      14    -23.1%    -99.7%    50%
<60         4    +38.4%    -94.4%    75%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      284    +13.6%     -2.4%    -70.0%    25%
<15%      208    +25.8%     +3.0%     +5.1%    17%
15-30%      3     -0.2%     -0.0%     +1.5%    33%
30%+       24     +0.0%     -0.2%       -      17%
bundled     n   +1h med   +4h med  +24h med   rug%
none      274     +1.2%     -0.2%    -29.8%    24%
<20%      224    +28.7%     -8.1%    -94.0%    17%
20%+       21    +21.2%    -99.0%       -      24%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      511    +21.2%     -0.2%    -36.6%    21%
20-40%      5    -99.6%    -99.6%       -      80%
40%+        3    +39.6%       -         -       0%
tokens analysed: 496 | helius credits today: 738/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   30    20%    -12.2%   -12.0%   -66.8%
   -6%     20%   30    20%    -15.0%   -12.0%   -85.4%
   -6%     30%   30    20%    -14.8%   -12.0%   -85.4%
  -10%     12%   30    23%    -15.6%   -15.1%   -66.8%
  -10%     20%   30    27%    -18.6%   -16.0%   -85.4%
  -10%     30%   30    20%    -19.8%   -16.5%   -85.4%
  -15%     12%   30    33%    -14.7%   -19.2%   -66.8%
  -15%     20%   30    37%    -17.6%   -20.2%   -85.4%
  -15%     30%   30    30%    -19.4%   -21.5%   -85.4%
  -25%     12%   30    40%     -4.9%    -8.0%   -66.8%
  -25%     20%   30    43%     -8.3%   -28.4%   -85.4%
  -25%     30%   30    40%     -9.5%   -29.6%   -85.4%
  best so far: stop -25%, trail from +12% -> avg -4.9% per trade over n=30
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C
started                  12-05 12:40   12-05 12:40   12-05 12:40
equity                       $417.79       $452.27       $402.50
return                        -16.4%         -9.5%        -19.5%
closed trades                     24            21            33
win rate                         21%           19%           18%
avg net / trade               -14.8%         -9.5%        -12.9%
expectancy $/trade            $-3.43        $-2.27        $-2.95
max drawdown                  -17.1%         -9.9%        -19.5%
open now                           1             0             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $417.79 (-16.4%) | cash $396.90 | open 1 | max drawdown -17.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 24 | win 5/24 (21%) | avg net -14.8% | realized $-82.21 | expectancy $-3.43/trade
exits: stop 19, trail 5
  (n=24 < 100: noise, not evidence)
open:
  QEPE         cost $20.89  now $20.89 (+0.0%)  held 0.0h
last trades:
  AMEP         $21.43 -> $25.26 (+17.9%)  trail  0.7h
  RUMORS       $21.27 -> $17.78 (-16.4%)  stop  1.8h
  BITCAT       $21.25 -> $25.99 (+22.3%)  trail  0.3h
  LDR          $21.49 -> $19.00 (-11.6%)  stop  0.2h
  TWO          $21.37 -> $17.97 (-15.9%)  stop  0.2h
  Cupsey       $21.40 -> $15.03 (-29.8%)  stop  0.2h
  REVBTC       $21.20 -> $23.73 (+11.9%)  trail  0.8h
  CLAWDE       $21.00 -> $18.70 (-11.0%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 146, daily_loss_limit 39, cooldown_after_loss 5, max_open_positions 2

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $452.27 (-9.5%) | cash $452.27 | open 0 | max drawdown -9.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 21 | win 4/21 (19%) | avg net -9.5% | realized $-47.73 | expectancy $-2.27/trade
exits: stop 17, trail 4
  (n=21 < 100: noise, not evidence)
last trades:
  SOLCAT       $23.72 -> $20.78 (-12.4%)  stop  0.8h
  BitJesus     $23.57 -> $18.99 (-19.4%)  stop  0.2h
  MIM          $23.24 -> $19.94 (-14.2%)  stop  0.2h
  GRINDOOR     $23.34 -> $25.86 (+10.8%)  trail  1.7h
  Flokimas     $23.30 -> $20.45 (-12.2%)  stop  0.3h
  URANUS       $23.16 -> $20.04 (-13.5%)  stop  0.8h
  BITCAT       $23.00 -> $17.62 (-23.4%)  stop  0.7h
  UEI          $22.73 -> $20.30 (-10.7%)  stop  0.3h
signals skipped by the sizer/risk rules: setup_rejected:few_buyers_now 61, setup_rejected:dumping_now 16, setup_rejected:top10_concentrated 15, setup_rejected:volume_dried_up 10, cooldown_after_loss 9, setup_rejected:lp_not_locked 8, setup_rejected:sellers_dominate_now 7, setup_rejected:b_bundled 2, max_open_positions 2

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
