# TrenchLab report

Updated: 2026-11-28 21:22 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           167493
passed SCOUT         359
  killed by SCORE    42
  killed by AUDIT    113
FINAL PASS           204

top kill reasons at first sighting (a pool can have several):
  too_young                   165328
  few_unique_buyers           156998
  liquidity_low               155117
  volume_below_liquidity      116845
  sells_dominate               45310
  wash_churn                   35704
  overheated                   15449
  missing                       4457
  too_old                       1479
  copy_trade                      70

OUTCOMES (median price change from first sighting / first pass; 10151 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                  204    -5.2%   -18.2%   -43.9%   -85.9%    60%
SCOUT PASS, killed later    155    +7.7%   +15.3%    -7.2%   -74.6%    43%
KILLED (tracked)          22742    +0.3%   -55.7%   -85.0%    -0.4%    26%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     676    -81.5%    -68.9%    21%
copy_trade                     70    -69.0%    -94.2%    10%
wash_churn                     66     -1.1%    -85.6%    24%
too_old                        52     -0.6%     -0.4%    10%
liquidity_low                  37    -68.7%    -72.0%    57%
overheated                     21     -3.6%    -56.0%    38%
volume_below_liquidity          9     -2.8%    +40.3%    33%
sells_dominate                  3    -75.0%       -      67%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+       107    -49.4%    -93.6%    50%
70-79     148    -50.8%    -78.0%    55%
60-69      77    -32.0%    -89.4%    53%
<60        27     -7.2%    -63.7%    48%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none     1431     +0.6%     -9.2%    -59.3%    24%
<15%      408     +5.9%    -25.2%    -57.5%    31%
15-30%     44     -0.2%     -2.9%     +1.0%    45%
30%+       40     -0.7%     -1.4%     +0.5%    40%
bundled     n   +1h med   +4h med  +24h med   rug%
none     1238     +0.4%     -2.1%    -45.0%    23%
<20%      609     +5.2%    -61.6%    -92.9%    26%
20%+       76     +4.3%    -99.0%  +1071.7%    82%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%     1852     +0.8%     -7.4%    -51.4%    25%
20-40%     42     -0.4%    -99.3%    -99.1%    81%
40%+       29    -97.5%    -99.4%  +1071.7%    76%
tokens analysed: 1735 | helius credits today: 8742/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%  204    22%     -9.7%   -14.9%   -99.7%
   -6%     20%  204    24%     -9.7%   -15.0%   -99.7%
   -6%     30%  204    22%    -10.0%   -15.8%   -99.7%
  -10%     12%  204    25%     -9.8%   -17.3%   -99.7%
  -10%     20%  204    27%     -9.9%   -18.0%   -99.7%
  -10%     30%  204    25%    -10.2%   -18.9%   -99.7%
  -15%     12%  204    29%    -10.2%   -20.1%   -99.7%
  -15%     20%  204    32%    -10.3%   -21.0%   -99.7%
  -15%     30%  204    29%    -10.8%   -21.4%   -99.7%
  -25%     12%  204    32%    -12.4%   -21.3%   -99.7%
  -25%     20%  204    37%    -13.2%   -29.5%   -99.7%
  -25%     30%  204    34%    -14.4%   -30.9%   -99.7%
  best so far: stop -6%, trail from +20% -> avg -9.7% per trade over n=204

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C
started                  11-06 08:00   11-07 04:00   11-24 09:00
equity                       $233.00       $290.02       $373.52
return                        -53.4%        -42.0%        -25.3%
closed trades                    145           111            28
win rate                         21%           22%           14%
avg net / trade               -10.0%         -9.5%        -20.9%
expectancy $/trade            $-1.84        $-1.89        $-4.64
max drawdown                  -57.9%        -49.4%        -25.8%
open now                           1             0             2
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-11-06 08:00 UTC
================================================================
equity $233.00 (-53.4%) | cash $221.76 | open 1 | max drawdown -57.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 145 | win 31/145 (21%) | avg net -10.0% | realized $-266.57 | expectancy $-1.84/trade
exits: stop 108, trail 36, dead_no_route 1
open:
  CEO          cost $11.67  now $11.24 (-3.7%)  held 0.7h
last trades:
  Zhaki        $12.38 -> $9.55 (-22.9%)  stop  0.2h
  MoonBoy      $11.60 -> $10.25 (-11.6%)  stop  0.3h
  STEADY       $11.53 -> $8.80 (-23.7%)  stop  0.2h
  MAYA         $11.40 -> $8.34 (-26.9%)  stop  0.2h
  Memeball     $11.40 -> $10.10 (-11.4%)  stop  2.0h
  SPSC         $11.18 -> $8.27 (-26.0%)  stop  0.3h
  WLFI         $11.03 -> $9.02 (-18.3%)  stop  0.7h
  Artcoin      $10.93 -> $25.71 (+135.3%)  trail  1.5h
signals skipped by the sizer/risk rules: already_traded_token 780, daily_loss_limit 341, cooldown_after_loss 29, max_open_positions 5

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
equity $373.52 (-25.3%) | cash $329.61 | open 2 | max drawdown -25.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 28 | win 4/28 (14%) | avg net -20.9% | realized $-129.96 | expectancy $-4.64/trade
exits: mirror_sell 26, stop 2
  (n=28 < 100: noise, not evidence)
open:
  santa        cost $21.75  now $25.23 (+16.0%)  held 51.7h
  WINTER       cost $18.68  now $18.68 (+0.0%)  held 0.0h
last trades:
  BUIDL        $19.62 -> $18.95 (-3.4%)  mirror_sell  0.3h
  HUSS         $19.58 -> $17.36 (-11.3%)  mirror_sell  0.5h
  RALLY        $19.45 -> $26.94 (+38.5%)  mirror_sell  0.5h
  SKS          $19.45 -> $15.29 (-21.4%)  mirror_sell  0.5h
  WARENBUFET   $19.59 -> $18.12 (-7.5%)  mirror_sell  1.2h
  RWA          $19.52 -> $13.92 (-28.7%)  mirror_sell  0.0h
  VIctory      $19.24 -> $14.02 (-27.1%)  mirror_sell  0.2h
  DOJODOG      $18.98 -> $12.96 (-31.7%)  mirror_sell  0.0h
signals skipped by the sizer/risk rules: copy:liquidity_too_low 268, copy:no_pool 57, daily_loss_limit 53, copy:no_price_at_delay 31

BOOK C per wallet  (watching 3 wallets, 1867 wallet trades seen)
wallet        label          closed  open  win%  avg net    P&L $
CdF2qk…TyLu   v2-pass             2     0    0%   -36.5%   -15.28
HSq83t…YPbW   v2-near-hold4      20     2   15%   -12.9%   -52.84
EDBMUo…Zfj7   t2-GTAVI/XV-a       6     0   17%   -42.4%   -61.84
Drop wallets with negative expectancy after ~20 copied trades each.

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
