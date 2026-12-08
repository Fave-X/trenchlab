# TrenchLab report

Updated: 2026-12-08 04:32 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           19647
passed SCOUT         36
  killed by SCORE    2
  killed by AUDIT    16
FINAL PASS           18

top kill reasons at first sighting (a pool can have several):
  too_young                    19147
  few_unique_buyers            18504
  liquidity_low                18283
  volume_below_liquidity       13939
  sells_dominate                5856
  wash_churn                    4555
  overheated                    1851
  missing                        478
  too_old                        387
  copy_trade                      15

OUTCOMES (median price change from first sighting / first pass; 1161 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   18    -4.7%   -19.6%   -21.2%   -96.7%    61%
SCOUT PASS, killed later     18    +9.5%   +29.8%   +22.9%   -99.9%    28%
KILLED (tracked)           2334    +1.4%    -0.3%   -17.6%    +7.9%    25%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      63    -99.6%       -      30%
wash_churn                     28    -49.4%       -      11%
copy_trade                     15    -38.2%    -45.9%     0%
too_old                        11     -2.3%    -31.0%     0%
liquidity_low                   9    -42.6%       -      67%
volume_below_liquidity          4    +12.0%       -      75%
overheated                      2       -         -       0%
sells_dominate                  1    +37.6%       -     100%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        13     +2.4%    -83.5%    31%
70-79      14     -1.0%    -96.7%    36%
60-69       7    -33.5%    -99.8%    71%
<60         2    +95.7%    -99.9%   100%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      179    +12.1%     -2.7%     -4.7%    25%
<15%      101    +25.4%     +1.0%     +4.9%    20%
30%+       10     +0.0%     -0.4%       -      10%
bundled     n   +1h med   +4h med  +24h med   rug%
none      171     +0.9%     -1.0%     +2.3%    24%
<20%      111    +30.0%    -71.1%    -83.6%    21%
20%+        8    +23.7%    -99.2%       -      25%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      286    +18.2%     -1.5%     +2.0%    22%
20-40%      4    -99.6%    -99.6%       -     100%
tokens analysed: 272 | helius credits today: 1548/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   18    22%    -13.4%   -11.0%   -66.8%
   -6%     20%   18    22%    -17.9%   -12.0%   -85.4%
   -6%     30%   18    22%    -17.4%   -12.0%   -85.4%
  -10%     12%   18    28%    -18.3%   -15.4%   -66.8%
  -10%     20%   18    28%    -23.6%   -20.7%   -85.4%
  -10%     30%   18    22%    -24.0%   -20.7%   -85.4%
  -15%     12%   18    33%    -18.8%   -21.5%   -66.8%
  -15%     20%   18    33%    -24.1%   -24.8%   -85.4%
  -15%     30%   18    28%    -24.8%   -24.8%   -85.4%
  -25%     12%   18    33%    -21.3%   -29.6%   -66.8%
  -25%     20%   18    33%    -27.3%   -32.4%   -85.4%
  -25%     30%   18    28%    -28.6%   -32.9%   -85.4%
  best so far: stop -6%, trail from +12% -> avg -13.4% per trade over n=18
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C
started                  12-05 12:40   12-05 12:40   12-05 12:40
equity                       $438.21       $471.41       $451.98
return                        -12.4%         -5.7%         -9.6%
closed trades                     12            14            16
win rate                         17%           21%           25%
avg net / trade               -22.4%         -8.3%        -12.3%
expectancy $/trade            $-5.30        $-2.04        $-3.00
max drawdown                  -13.5%         -6.1%        -11.7%
open now                           1             0             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $438.21 (-12.4%) | cash $414.54 | open 1 | max drawdown -13.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 12 | win 2/12 (17%) | avg net -22.4% | realized $-63.64 | expectancy $-5.30/trade
exits: stop 10, trail 2
  (n=12 < 100: noise, not evidence)
open:
  Flokimas     cost $21.82  now $23.66 (+8.4%)  held 0.7h
last trades:
  Blip         $24.52 -> $21.41 (-12.7%)  stop  0.2h
  QROLL        $24.36 -> $17.45 (-28.4%)  stop  0.5h
  WBTC         $24.02 -> $13.76 (-42.7%)  stop  0.2h
  BITCOINER    $23.51 -> $19.35 (-17.7%)  stop  0.2h
  SATINU       $23.30 -> $24.10 (+3.4%)  trail  1.3h
  BI           $23.34 -> $3.40 (-85.4%)  stop  0.7h
  Squirrel     $22.41 -> $14.28 (-36.3%)  stop  0.8h
  Poppy        $22.34 -> $20.01 (-10.4%)  stop  2.5h
signals skipped by the sizer/risk rules: already_traded_token 62, daily_loss_limit 28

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
equity $451.98 (-9.6%) | cash $451.98 | open 0 | max drawdown -11.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 16 | win 4/16 (25%) | avg net -12.3% | realized $-48.02 | expectancy $-3.00/trade
exits: mirror_sell 16
  (n=16 < 100: noise, not evidence)
last trades:
  Pregnant     $23.63 -> $25.51 (+7.9%)  mirror_sell  0.2h
  PREGNANT     $23.72 -> $15.51 (-34.6%)  mirror_sell  0.2h
  GOD          $23.31 -> $18.49 (-20.7%)  mirror_sell  0.0h
  FOMOMISS     $23.07 -> $21.16 (-8.3%)  mirror_sell  1.0h
  Pumpmas      $22.97 -> $17.41 (-24.2%)  mirror_sell  0.0h
  QS           $22.69 -> $15.04 (-33.7%)  mirror_sell  0.2h
  BACKPAY      $22.31 -> $17.78 (-20.3%)  mirror_sell  0.0h
  ROACH        $22.08 -> $32.37 (+46.6%)  mirror_sell  0.2h
signals skipped by the sizer/risk rules: copy:no_price_at_delay 3

BOOK C per wallet  (watching 3 wallets, 69 wallet trades seen)
wallet        label          closed  open  win%  avg net    P&L $
CdF2qk…TyLu   v2-pass             1     0    0%   -35.5%    -8.87
HSq83t…YPbW   v2-near-hold4      15     0   27%   -10.8%   -39.15
Drop wallets with negative expectancy after ~20 copied trades each.

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
