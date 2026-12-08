# TrenchLab report

Updated: 2026-12-08 02:42 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           19032
passed SCOUT         35
  killed by SCORE    2
  killed by AUDIT    16
FINAL PASS           17

top kill reasons at first sighting (a pool can have several):
  too_young                    18540
  few_unique_buyers            17934
  liquidity_low                17705
  volume_below_liquidity       13522
  sells_dominate                5689
  wash_churn                    4416
  overheated                    1794
  missing                        474
  too_old                        385
  copy_trade                      15

OUTCOMES (median price change from first sighting / first pass; 1107 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   17    -6.0%   -13.5%   -12.7%   -99.4%    65%
SCOUT PASS, killed later     18    +9.5%   +29.8%   +38.4%   -99.9%    28%
KILLED (tracked)           2253    +1.4%    -0.3%   -15.8%    +8.1%    25%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      62    -99.6%       -      29%
wash_churn                     25    -49.4%       -      12%
copy_trade                     15    -38.2%    -45.9%     0%
too_old                        11     -2.3%    -31.0%     0%
liquidity_low                   8    -42.6%       -      75%
volume_below_liquidity          3    +12.0%       -     100%
overheated                      2       -         -       0%
sells_dominate                  1    +37.6%       -     100%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        13     +2.4%    -93.9%    31%
70-79      14     -1.0%    -96.7%    36%
60-69       6    -33.5%    -99.8%    83%
<60         2    +95.7%    -99.9%   100%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      173    +12.8%     -2.7%     -4.7%    25%
<15%       96    +25.2%     +0.6%     +5.1%    21%
30%+       10     -0.1%     -0.4%       -      10%
bundled     n   +1h med   +4h med  +24h med   rug%
none      166     +0.9%     -1.0%     +2.3%    24%
<20%      105    +29.5%    -71.4%    -94.0%    22%
20%+        8    -37.4%    -99.2%       -      25%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      275    +18.2%     -1.5%     +2.2%    22%
20-40%      4    -99.6%    -99.6%       -     100%
tokens analysed: 261 | helius credits today: 953/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   17    24%    -13.8%   -12.0%   -66.8%
   -6%     20%   17    24%    -18.7%   -12.1%   -85.4%
   -6%     30%   17    24%    -18.1%   -12.1%   -85.4%
  -10%     12%   17    29%    -17.5%   -14.6%   -66.8%
  -10%     20%   17    29%    -23.1%   -18.8%   -85.4%
  -10%     30%   17    24%    -23.5%   -18.8%   -85.4%
  -15%     12%   17    35%    -18.0%   -18.8%   -66.8%
  -15%     20%   17    35%    -23.6%   -24.2%   -85.4%
  -15%     30%   17    29%    -24.3%   -24.2%   -85.4%
  -25%     12%   17    35%    -20.7%   -29.3%   -66.8%
  -25%     20%   17    35%    -27.0%   -30.3%   -85.4%
  -25%     30%   17    29%    -28.4%   -31.4%   -85.4%
  best so far: stop -6%, trail from +12% -> avg -13.8% per trade over n=17
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C
started                  12-05 12:40   12-05 12:40   12-05 12:40
equity                       $448.45       $471.41       $441.69
return                        -10.3%         -5.7%        -11.7%
closed trades                     10            14            15
win rate                         20%           21%           20%
avg net / trade               -22.2%         -8.3%        -16.3%
expectancy $/trade            $-5.32        $-2.04        $-3.89
max drawdown                  -11.7%         -6.1%        -11.7%
open now                           2             0             1
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $448.45 (-10.3%) | cash $402.08 | open 2 | max drawdown -11.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 10 | win 2/10 (20%) | avg net -22.2% | realized $-53.17 | expectancy $-5.32/trade
exits: stop 8, trail 2
  (n=10 < 100: noise, not evidence)
open:
  Poppy        cost $22.34  now $23.18 (+3.8%)  held 2.0h
  Squirrel     cost $22.41  now $23.19 (+3.5%)  held 0.5h
last trades:
  PMC          $24.92 -> $19.57 (-21.5%)  stop  0.5h
  qrBTC        $24.92 -> $22.33 (-10.4%)  stop  2.7h
  Blip         $24.52 -> $21.41 (-12.7%)  stop  0.2h
  QROLL        $24.36 -> $17.45 (-28.4%)  stop  0.5h
  WBTC         $24.02 -> $13.76 (-42.7%)  stop  0.2h
  BITCOINER    $23.51 -> $19.35 (-17.7%)  stop  0.2h
  SATINU       $23.30 -> $24.10 (+3.4%)  trail  1.3h
  BI           $23.34 -> $3.40 (-85.4%)  stop  0.7h
signals skipped by the sizer/risk rules: already_traded_token 60, daily_loss_limit 28

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $471.41 (-5.7%) | cash $471.41 | open 0 | max drawdown -6.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 14 | win 3/14 (21%) | avg net -8.3% | realized $-28.59 | expectancy $-2.04/trade
exits: stop 11, trail 3
  (n=14 < 100: noise, not evidence)
last trades:
  BI           $23.90 -> $21.27 (-11.0%)  stop  0.5h
  BITCOINER    $23.77 -> $21.37 (-10.1%)  stop  0.3h
  SATINU       $23.77 -> $25.74 (+8.3%)  trail  0.5h
  MEME         $23.75 -> $32.44 (+36.6%)  trail  1.2h
  Poppy        $24.18 -> $25.18 (+4.1%)  trail  0.5h
  SANTAHAT     $24.23 -> $18.10 (-25.3%)  stop  0.3h
  BTC          $23.93 -> $19.75 (-17.5%)  stop  0.2h
  SOLCAT       $23.72 -> $20.78 (-12.4%)  stop  0.8h
signals skipped by the sizer/risk rules: setup_rejected:few_buyers_now 12, setup_rejected:dumping_now 12, cooldown_after_loss 9, setup_rejected:sellers_dominate_now 4, setup_rejected:volume_dried_up 2, setup_rejected:lp_not_locked 2, setup_rejected:b_bundled 2, max_open_positions 2

================================================================
PAPER BOOK C: copy-trading watched wallets (30s delay, mirror exits)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $441.69 (-11.7%) | cash $419.61 | open 1 | max drawdown -11.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 15 | win 3/15 (20%) | avg net -16.3% | realized $-58.31 | expectancy $-3.89/trade
exits: mirror_sell 15
  (n=15 < 100: noise, not evidence)
open:
  ROACH        cost $22.08  now $22.08 (+0.0%)  held 0.0h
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

BOOK C per wallet  (watching 3 wallets, 64 wallet trades seen)
wallet        label          closed  open  win%  avg net    P&L $
CdF2qk…TyLu   v2-pass             1     0    0%   -35.5%    -8.87
HSq83t…YPbW   v2-near-hold4      14     1   21%   -14.9%   -49.43
Drop wallets with negative expectancy after ~20 copied trades each.

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
