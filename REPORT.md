# TrenchLab report

Updated: 2026-11-28 22:42 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           167957
passed SCOUT         360
  killed by SCORE    42
  killed by AUDIT    113
FINAL PASS           205

top kill reasons at first sighting (a pool can have several):
  too_young                   165786
  few_unique_buyers           157435
  liquidity_low               155554
  volume_below_liquidity      117180
  sells_dominate               45444
  wash_churn                   35807
  overheated                   15488
  missing                       4468
  too_old                       1483
  copy_trade                      72

OUTCOMES (median price change from first sighting / first pass; 10171 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                  205    -5.0%   -17.3%   -43.9%   -85.6%    60%
SCOUT PASS, killed later    155    +7.7%   +15.3%    -7.2%   -74.6%    43%
KILLED (tracked)          22788    +0.3%   -55.6%   -85.1%    -0.4%    26%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     676    -81.5%    -68.9%    21%
copy_trade                     72    -68.7%    -94.2%    10%
wash_churn                     66     -1.1%    -85.6%    24%
too_old                        52     -0.6%     -0.4%    12%
liquidity_low                  38    -68.7%    -72.0%    55%
overheated                     21     -3.6%    -56.0%    38%
volume_below_liquidity          9     -2.8%    +40.3%    33%
sells_dominate                  3    -75.0%       -      67%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+       107    -48.2%    -93.6%    50%
70-79     149    -50.8%    -77.7%    54%
60-69      77    -32.0%    -89.4%    53%
<60        27     -7.2%    -63.7%    48%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none     1432     +0.6%     -9.2%    -58.9%    24%
<15%      409     +5.9%    -25.2%    -57.5%    31%
15-30%     44     -0.2%     -2.9%     +1.0%    45%
30%+       40     -0.7%     -1.4%     +0.5%    40%
bundled     n   +1h med   +4h med  +24h med   rug%
none     1238     +0.4%     -2.1%    -44.5%    23%
<20%      611     +5.3%    -61.6%    -92.9%    26%
20%+       76     +4.3%    -99.0%  +1071.7%    82%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%     1854     +0.8%     -7.3%    -50.6%    25%
20-40%     42     -0.4%    -99.3%    -99.1%    81%
40%+       29    -97.5%    -99.4%  +1071.7%    76%
tokens analysed: 1737 | helius credits today: 8990/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%  205    22%     -9.5%   -14.9%   -99.7%
   -6%     20%  205    24%     -9.5%   -15.0%   -99.7%
   -6%     30%  205    22%     -9.8%   -15.7%   -99.7%
  -10%     12%  205    26%     -9.6%   -17.1%   -99.7%
  -10%     20%  205    28%     -9.7%   -17.8%   -99.7%
  -10%     30%  205    26%    -10.0%   -18.7%   -99.7%
  -15%     12%  205    29%     -9.9%   -20.1%   -99.7%
  -15%     20%  205    33%     -9.9%   -21.0%   -99.7%
  -15%     30%  205    30%    -10.5%   -21.3%   -99.7%
  -25%     12%  205    33%    -12.1%   -21.3%   -99.7%
  -25%     20%  205    38%    -12.8%   -29.5%   -99.7%
  -25%     30%  205    35%    -14.0%   -30.9%   -99.7%
  best so far: stop -6%, trail from +20% -> avg -9.5% per trade over n=205

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C
started                  11-06 08:00   11-07 04:00   11-24 09:00
equity                       $236.53       $290.02       $364.40
return                        -52.7%        -42.0%        -27.1%
closed trades                    146           111            31
win rate                         21%           22%           13%
avg net / trade               -10.0%         -9.5%        -20.4%
expectancy $/trade            $-1.84        $-1.89        $-4.48
max drawdown                  -57.9%        -49.4%        -29.1%
open now                           1             0             1
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-11-06 08:00 UTC
================================================================
equity $236.53 (-52.7%) | cash $220.49 | open 1 | max drawdown -57.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 146 | win 31/146 (21%) | avg net -10.0% | realized $-267.91 | expectancy $-1.84/trade
exits: stop 109, trail 36, dead_no_route 1
open:
  nelson       cost $11.60  now $16.05 (+38.3%)  held 0.4h
last trades:
  MoonBoy      $11.60 -> $10.25 (-11.6%)  stop  0.3h
  STEADY       $11.53 -> $8.80 (-23.7%)  stop  0.2h
  MAYA         $11.40 -> $8.34 (-26.9%)  stop  0.2h
  Memeball     $11.40 -> $10.10 (-11.4%)  stop  2.0h
  SPSC         $11.18 -> $8.27 (-26.0%)  stop  0.3h
  WLFI         $11.03 -> $9.02 (-18.3%)  stop  0.7h
  Artcoin      $10.93 -> $25.71 (+135.3%)  trail  1.5h
  CEO          $11.67 -> $10.33 (-11.5%)  stop  1.0h
signals skipped by the sizer/risk rules: already_traded_token 790, daily_loss_limit 341, cooldown_after_loss 29, max_open_positions 5

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-11-07 04:00 UTC
================================================================
equity $290.02 (-42.0%) | cash $290.02 | open 0 | max drawdown -49.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 111 | win 24/111 (22%) | avg net -9.5% | realized $-209.98 | expectancy $-1.89/trade
exits: stop 86, trail 25
last trades:
  Fireball     $14.30 -> $11.10 (-22.3%)  stop  0.3h
  DIHBALL      $14.30 -> $9.82 (-31.3%)  stop  0.2h
  Split        $13.92 -> $10.35 (-25.6%)  stop  0.7h
  MEMECARD     $13.92 -> $20.01 (+43.7%)  trail  1.3h
  MoonBoy      $14.05 -> $25.11 (+78.7%)  trail  0.8h
  NBA          $14.60 -> $19.15 (+31.2%)  trail  1.3h
  STEADY       $14.83 -> $11.52 (-22.3%)  stop  0.2h
  Artcoin      $14.66 -> $11.43 (-22.1%)  stop  1.3h
signals skipped by the sizer/risk rules: setup_rejected:few_buyers_now 458, daily_loss_limit 269, setup_rejected:dumping_now 184, setup_rejected:sellers_dominate_now 149, setup_rejected:b_bundled 124, setup_rejected:operator_cluster 71, setup_rejected:volume_dried_up 61, setup_rejected:lp_not_locked 55, setup_rejected:clustered_supply 47, setup_rejected:top10_concentrated 33, setup_rejected:bundled_buys 24, setup_rejected:b_received 20, setup_rejected:unknown:rugcheck_no_report 15, cooldown_after_loss 12, setup_rejected:rc_danger:Low Liquidity 11, setup_rejected:rc_danger:Creator history of rugged tokens 7, setup_rejected:unknown:lp_lock 6, max_open_positions 1

================================================================
PAPER BOOK C: copy-trading watched wallets (30s delay, mirror exits)
  pricing: model | start $500.00 on 2026-11-24 09:00 UTC
================================================================
equity $364.40 (-27.1%) | cash $339.36 | open 1 | max drawdown -29.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 31 | win 4/31 (13%) | avg net -20.4% | realized $-138.89 | expectancy $-4.48/trade
exits: mirror_sell 29, stop 2
  (n=31 < 100: noise, not evidence)
open:
  santa        cost $21.75  now $25.05 (+15.2%)  held 53.0h
last trades:
  SKS          $19.45 -> $15.29 (-21.4%)  mirror_sell  0.5h
  WARENBUFET   $19.59 -> $18.12 (-7.5%)  mirror_sell  1.2h
  RWA          $19.52 -> $13.92 (-28.7%)  mirror_sell  0.0h
  VIctory      $19.24 -> $14.02 (-27.1%)  mirror_sell  0.2h
  DOJODOG      $18.98 -> $12.96 (-31.7%)  mirror_sell  0.0h
  WINTER       $18.68 -> $11.93 (-36.1%)  mirror_sell  0.2h
  Solve        $18.32 -> $17.53 (-4.3%)  mirror_sell  0.3h
  Solve        $18.32 -> $16.93 (-7.6%)  mirror_sell  0.3h
signals skipped by the sizer/risk rules: copy:liquidity_too_low 268, copy:no_pool 57, daily_loss_limit 53, copy:no_price_at_delay 31

BOOK C per wallet  (watching 3 wallets, 1880 wallet trades seen)
wallet        label          closed  open  win%  avg net    P&L $
CdF2qk…TyLu   v2-pass             4     0    0%   -21.2%   -17.47
HSq83t…YPbW   v2-near-hold4      21     1   14%   -14.0%   -59.59
EDBMUo…Zfj7   t2-GTAVI/XV-a       6     0   17%   -42.4%   -61.84
Drop wallets with negative expectancy after ~20 copied trades each.

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
