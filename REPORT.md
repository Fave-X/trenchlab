# TrenchLab report

Updated: 2026-12-07 18:12 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           16486
passed SCOUT         26
  killed by SCORE    2
  killed by AUDIT    12
FINAL PASS           12

top kill reasons at first sighting (a pool can have several):
  too_young                    16024
  few_unique_buyers            15555
  liquidity_low                15300
  volume_below_liquidity       11782
  sells_dominate                4945
  wash_churn                    3918
  overheated                    1554
  missing                        430
  too_old                        365
  copy_trade                      14

OUTCOMES (median price change from first sighting / first pass; 952 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   12    -4.7%    +8.8%   -12.7%   -96.7%    67%
SCOUT PASS, killed later     14    +9.5%   +29.8%   +19.2%      -      21%
KILLED (tracked)           1970    +1.4%    -0.2%   -13.0%    +9.1%    25%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      50    -99.6%       -      28%
wash_churn                     22    -99.9%       -       9%
copy_trade                     14    -38.2%       -       0%
too_old                        10     -2.3%    -31.0%     0%
liquidity_low                   6     -6.0%       -      67%
volume_below_liquidity          3    +12.2%       -      67%
overheated                      1       -         -       0%
sells_dominate                  1    +37.6%       -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        12    -18.2%    +33.3%    33%
70-79       8     +0.0%    -96.7%    38%
60-69       4    -66.4%    -99.8%   100%
<60         2    +95.7%       -       0%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      144    +16.0%     -2.4%     -1.7%    22%
<15%       83    +25.6%     +1.5%     +5.1%    20%
30%+        6     -0.3%    -98.6%       -      17%
bundled     n   +1h med   +4h med  +24h med   rug%
none      140     +1.3%     -0.2%     +2.3%    20%
<20%       87    +30.6%    -71.1%    -94.0%    23%
20%+        6    -37.4%    -99.2%       -      33%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      229    +21.3%     -1.0%     +2.3%    20%
20-40%      4    -99.6%    -99.6%       -     100%
tokens analysed: 215 | helius credits today: 5149/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   12    25%    -13.7%   -11.0%   -66.8%
   -6%     20%   12    25%    -20.6%   -13.0%   -85.4%
   -6%     30%   12    25%    -19.8%   -13.0%   -85.4%
  -10%     12%   12    33%    -12.9%   -11.7%   -66.8%
  -10%     20%   12    33%    -20.9%   -15.4%   -85.4%
  -10%     30%   12    25%    -21.5%   -15.4%   -85.4%
  -15%     12%   12    42%    -13.6%    -5.5%   -66.8%
  -15%     20%   12    42%    -21.6%   -20.7%   -85.4%
  -15%     30%   12    33%    -22.6%   -20.8%   -85.4%
  -25%     12%   12    42%    -16.5%    -5.5%   -66.8%
  -25%     20%   12    42%    -25.4%   -31.9%   -85.4%
  -25%     30%   12    33%    -27.5%   -32.9%   -85.4%
  best so far: stop -10%, trail from +12% -> avg -12.9% per trade over n=12
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C
started                  12-05 12:40   12-05 12:40   12-05 12:40
equity                       $446.83       $489.58       $441.69
return                        -10.6%         -2.1%        -11.7%
closed trades                     10            10            15
win rate                         20%           20%           20%
avg net / trade               -22.2%         -6.6%        -16.3%
expectancy $/trade            $-5.32        $-1.63        $-3.89
max drawdown                  -11.3%         -5.4%        -11.7%
open now                           0             1             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $446.83 (-10.6%) | cash $446.83 | open 0 | max drawdown -11.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 10 | win 2/10 (20%) | avg net -22.2% | realized $-53.17 | expectancy $-5.32/trade
exits: stop 8, trail 2
  (n=10 < 100: noise, not evidence)
last trades:
  PMC          $24.92 -> $19.57 (-21.5%)  stop  0.5h
  qrBTC        $24.92 -> $22.33 (-10.4%)  stop  2.7h
  Blip         $24.52 -> $21.41 (-12.7%)  stop  0.2h
  QROLL        $24.36 -> $17.45 (-28.4%)  stop  0.5h
  WBTC         $24.02 -> $13.76 (-42.7%)  stop  0.2h
  BITCOINER    $23.51 -> $19.35 (-17.7%)  stop  0.2h
  SATINU       $23.30 -> $24.10 (+3.4%)  trail  1.3h
  BI           $23.34 -> $3.40 (-85.4%)  stop  0.7h
signals skipped by the sizer/risk rules: already_traded_token 58, daily_loss_limit 11

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $489.58 (-2.1%) | cash $459.49 | open 1 | max drawdown -5.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 10 | win 2/10 (20%) | avg net -6.6% | realized $-16.33 | expectancy $-1.63/trade
exits: stop 8, trail 2
  (n=10 < 100: noise, not evidence)
open:
  Poppy        cost $24.18  now $30.09 (+24.4%)  held 0.2h
last trades:
  P=NIS        $24.70 -> $21.26 (-13.9%)  stop  0.7h
  PMC          $24.52 -> $19.75 (-19.4%)  stop  1.2h
  qrBTC        $24.61 -> $22.05 (-10.4%)  stop  1.5h
  WBTC         $24.16 -> $19.06 (-21.1%)  stop  0.3h
  BI           $23.90 -> $21.27 (-11.0%)  stop  0.5h
  BITCOINER    $23.77 -> $21.37 (-10.1%)  stop  0.3h
  SATINU       $23.77 -> $25.74 (+8.3%)  trail  0.5h
  MEME         $23.75 -> $32.44 (+36.6%)  trail  1.2h
signals skipped by the sizer/risk rules: setup_rejected:few_buyers_now 12, setup_rejected:dumping_now 11, cooldown_after_loss 9, setup_rejected:sellers_dominate_now 4, setup_rejected:volume_dried_up 2, setup_rejected:b_bundled 2, max_open_positions 2

================================================================
PAPER BOOK C: copy-trading watched wallets (30s delay, mirror exits)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $441.69 (-11.7%) | cash $441.69 | open 0 | max drawdown -11.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 15 | win 3/15 (20%) | avg net -16.3% | realized $-58.31 | expectancy $-3.89/trade
exits: mirror_sell 15
  (n=15 < 100: noise, not evidence)
last trades:
  Auralico     $24.12 -> $14.30 (-40.7%)  mirror_sell  0.0h
  Pregnant     $23.63 -> $25.51 (+7.9%)  mirror_sell  0.2h
  PREGNANT     $23.72 -> $15.51 (-34.6%)  mirror_sell  0.2h
  GOD          $23.31 -> $18.49 (-20.7%)  mirror_sell  0.0h
  FOMOMISS     $23.07 -> $21.16 (-8.3%)  mirror_sell  1.0h
  Pumpmas      $22.97 -> $17.41 (-24.2%)  mirror_sell  0.0h
  QS           $22.69 -> $15.04 (-33.7%)  mirror_sell  0.2h
  BACKPAY      $22.31 -> $17.78 (-20.3%)  mirror_sell  0.0h
signals skipped by the sizer/risk rules: copy:no_price_at_delay 2

BOOK C per wallet  (watching 3 wallets, 62 wallet trades seen)
wallet        label          closed  open  win%  avg net    P&L $
CdF2qk…TyLu   v2-pass             1     0    0%   -35.5%    -8.87
HSq83t…YPbW   v2-near-hold4      14     0   21%   -14.9%   -49.43
Drop wallets with negative expectancy after ~20 copied trades each.

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
