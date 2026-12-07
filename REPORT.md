# TrenchLab report

Updated: 2026-12-07 10:33 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           14213
passed SCOUT         23
  killed by SCORE    2
  killed by AUDIT    10
FINAL PASS           11

top kill reasons at first sighting (a pool can have several):
  too_young                    13797
  few_unique_buyers            13392
  liquidity_low                13176
  volume_below_liquidity       10138
  sells_dominate                4246
  wash_churn                    3472
  overheated                    1356
  missing                        372
  too_old                        332
  copy_trade                      13

OUTCOMES (median price change from first sighting / first pass; 799 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   11    -3.4%    +8.8%    -6.9%   -96.9%    64%
SCOUT PASS, killed later     12   +11.6%   +37.0%   +75.7%      -      25%
KILLED (tracked)           1704    +1.2%    -0.1%    -8.7%    +9.5%    25%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      45    -99.6%       -      24%
wash_churn                     21    -99.9%       -      10%
copy_trade                     13    -38.2%       -       0%
too_old                         8     -2.3%    -31.0%     0%
liquidity_low                   6    -42.6%       -      50%
volume_below_liquidity          1    +12.0%       -     100%
overheated                      1       -         -       0%
sells_dominate                  1    +37.6%       -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        11     +2.4%    -93.9%    36%
70-79       6    +21.9%    -94.0%    33%
60-69       4    -66.4%    -99.8%   100%
<60         2    +95.7%       -       0%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      123    +20.3%     -1.6%     -4.7%    22%
<15%       76    +26.6%     +0.9%     +5.1%    20%
30%+        3    +23.8%       -         -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      117     +5.0%     +0.0%     +2.3%    20%
<20%       80    +31.6%    -71.1%    -94.0%    22%
20%+        5    +23.8%    -99.7%       -      20%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      198    +24.1%     -0.1%     +2.2%    19%
20-40%      4    -99.6%    -99.6%       -     100%
tokens analysed: 185 | helius credits today: 3072/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   11    27%    -13.5%    -9.8%   -66.8%
   -6%     20%   11    27%    -21.0%   -12.1%   -85.4%
   -6%     30%   11    27%    -20.2%   -12.1%   -85.4%
  -10%     12%   11    36%    -12.6%    -9.7%   -66.8%
  -10%     20%   11    36%    -21.3%   -14.6%   -85.4%
  -10%     30%   11    27%    -22.0%   -14.6%   -85.4%
  -15%     12%   11    45%    -11.2%    -1.3%   -66.8%
  -15%     20%   11    45%    -19.8%   -18.8%   -85.4%
  -15%     30%   11    36%    -20.9%   -19.1%   -85.4%
  -25%     12%   11    45%    -14.3%    -1.3%   -66.8%
  -25%     20%   11    45%    -24.1%   -29.3%   -85.4%
  -25%     30%   11    36%    -26.3%   -31.4%   -85.4%
  best so far: stop -15%, trail from +12% -> avg -11.2% per trade over n=11
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C
started                  12-05 12:40   12-05 12:40   12-05 12:40
equity                       $446.83       $483.67       $453.88
return                        -10.6%         -3.3%         -9.2%
closed trades                     10            10            13
win rate                         20%           20%           23%
avg net / trade               -22.2%         -6.6%        -14.6%
expectancy $/trade            $-5.32        $-1.63        $-3.55
max drawdown                  -11.3%         -5.4%         -9.2%
open now                           0             0             1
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
signals skipped by the sizer/risk rules: already_traded_token 56, daily_loss_limit 6

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $483.67 (-3.3%) | cash $483.67 | open 0 | max drawdown -5.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 10 | win 2/10 (20%) | avg net -6.6% | realized $-16.33 | expectancy $-1.63/trade
exits: stop 8, trail 2
  (n=10 < 100: noise, not evidence)
last trades:
  P=NIS        $24.70 -> $21.26 (-13.9%)  stop  0.7h
  PMC          $24.52 -> $19.75 (-19.4%)  stop  1.2h
  qrBTC        $24.61 -> $22.05 (-10.4%)  stop  1.5h
  WBTC         $24.16 -> $19.06 (-21.1%)  stop  0.3h
  BI           $23.90 -> $21.27 (-11.0%)  stop  0.5h
  BITCOINER    $23.77 -> $21.37 (-10.1%)  stop  0.3h
  SATINU       $23.77 -> $25.74 (+8.3%)  trail  0.5h
  MEME         $23.75 -> $32.44 (+36.6%)  trail  1.2h
signals skipped by the sizer/risk rules: setup_rejected:dumping_now 10, cooldown_after_loss 9, setup_rejected:sellers_dominate_now 4, setup_rejected:volume_dried_up 2, setup_rejected:few_buyers_now 2, setup_rejected:b_bundled 2, max_open_positions 2

================================================================
PAPER BOOK C: copy-trading watched wallets (30s delay, mirror exits)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $453.88 (-9.2%) | cash $431.19 | open 1 | max drawdown -9.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 13 | win 3/13 (23%) | avg net -14.6% | realized $-46.12 | expectancy $-3.55/trade
exits: mirror_sell 13
  (n=13 < 100: noise, not evidence)
open:
  QS           cost $22.69  now $22.69 (+0.0%)  held 0.0h
last trades:
  GIFT         $23.89 -> $19.65 (-17.7%)  mirror_sell  0.0h
  ZRADAR       $23.68 -> $32.43 (+36.9%)  mirror_sell  0.2h
  Auralico     $24.12 -> $14.30 (-40.7%)  mirror_sell  0.0h
  Pregnant     $23.63 -> $25.51 (+7.9%)  mirror_sell  0.2h
  PREGNANT     $23.72 -> $15.51 (-34.6%)  mirror_sell  0.2h
  GOD          $23.31 -> $18.49 (-20.7%)  mirror_sell  0.0h
  FOMOMISS     $23.07 -> $21.16 (-8.3%)  mirror_sell  1.0h
  Pumpmas      $22.97 -> $17.41 (-24.2%)  mirror_sell  0.0h
signals skipped by the sizer/risk rules: copy:no_price_at_delay 1

BOOK C per wallet  (watching 3 wallets, 58 wallet trades seen)
wallet        label          closed  open  win%  avg net    P&L $
CdF2qk…TyLu   v2-pass             1     0    0%   -35.5%    -8.87
HSq83t…YPbW   v2-near-hold4      12     1   25%   -12.9%   -37.25
Drop wallets with negative expectancy after ~20 copied trades each.

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
