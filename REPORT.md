# TrenchLab report

Updated: 2026-11-29 01:52 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           168921
passed SCOUT         365
  killed by SCORE    44
  killed by AUDIT    114
FINAL PASS           207

top kill reasons at first sighting (a pool can have several):
  too_young                   166742
  few_unique_buyers           158341
  liquidity_low               156466
  volume_below_liquidity      117853
  sells_dominate               45719
  wash_churn                   36053
  overheated                   15579
  missing                       4481
  too_old                       1484
  copy_trade                      75

OUTCOMES (median price change from first sighting / first pass; 10255 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                  207    -5.0%   -14.9%   -43.2%   -85.3%    59%
SCOUT PASS, killed later    158    +7.6%   +15.0%    -6.9%   -74.6%    42%
KILLED (tracked)          22891    +0.3%   -55.7%   -85.1%    -0.4%    26%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     682    -78.3%    -68.9%    20%
copy_trade                     75    -68.7%    -94.2%     9%
wash_churn                     66     -1.0%    -85.6%    24%
too_old                        53     -0.6%     -0.4%    11%
liquidity_low                  38    -68.7%    -72.0%    55%
overheated                     21     -3.6%    -56.0%    38%
volume_below_liquidity          9     -2.8%    +40.3%    33%
sells_dominate                  3    -75.0%       -      67%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+       107    -46.1%    -93.4%    50%
70-79     152    -50.1%    -77.5%    53%
60-69      77    -32.0%    -92.1%    53%
<60        29     -7.2%    -63.7%    45%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none     1442     +0.7%     -8.9%    -56.1%    24%
<15%      413     +5.9%    -22.8%    -57.7%    31%
15-30%     46     -0.1%     -2.9%     +1.0%    43%
30%+       40     -0.7%     -1.4%     +0.5%    40%
bundled     n   +1h med   +4h med  +24h med   rug%
none     1247     +0.4%     -2.0%    -42.6%    23%
<20%      617     +5.6%    -60.8%    -93.0%    26%
20%+       77     +2.6%    -99.0%  +1071.7%    81%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%     1867     +0.8%     -6.9%    -49.1%    24%
20-40%     43     -0.4%    -99.3%    -99.5%    79%
40%+       31    -96.5%    -99.4%  +1071.7%    71%
tokens analysed: 1753 | helius credits today: 869/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%  207    23%     -9.4%   -14.9%   -99.7%
   -6%     20%  207    25%     -9.4%   -15.0%   -99.7%
   -6%     30%  207    22%     -9.8%   -15.7%   -99.7%
  -10%     12%  207    26%     -9.5%   -17.1%   -99.7%
  -10%     20%  207    28%     -9.7%   -17.8%   -99.7%
  -10%     30%  207    26%     -9.9%   -18.7%   -99.7%
  -15%     12%  207    29%     -9.9%   -20.1%   -99.7%
  -15%     20%  207    33%     -9.8%   -21.0%   -99.7%
  -15%     30%  207    30%    -10.3%   -21.3%   -99.7%
  -25%     12%  207    33%    -12.0%   -21.3%   -99.7%
  -25%     20%  207    38%    -12.6%   -29.5%   -99.7%
  -25%     30%  207    35%    -13.8%   -30.9%   -99.7%
  best so far: stop -6%, trail from +20% -> avg -9.4% per trade over n=207

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C
started                  11-06 08:00   11-07 04:00   11-24 09:00
equity                       $235.49       $288.58       $341.52
return                        -52.9%        -42.3%        -31.7%
closed trades                    149           111            35
win rate                         22%           22%           11%
avg net / trade                -9.6%         -9.5%        -21.8%
expectancy $/trade            $-1.78        $-1.89        $-4.62
max drawdown                  -57.9%        -49.4%        -32.2%
open now                           0             1             1
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-11-06 08:00 UTC
================================================================
equity $235.49 (-52.9%) | cash $235.49 | open 0 | max drawdown -57.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 149 | win 33/149 (22%) | avg net -9.6% | realized $-264.51 | expectancy $-1.78/trade
exits: stop 110, trail 38, dead_no_route 1
last trades:
  Memeball     $11.40 -> $10.10 (-11.4%)  stop  2.0h
  SPSC         $11.18 -> $8.27 (-26.0%)  stop  0.3h
  WLFI         $11.03 -> $9.02 (-18.3%)  stop  0.7h
  Artcoin      $10.93 -> $25.71 (+135.3%)  trail  1.5h
  CEO          $11.67 -> $10.33 (-11.5%)  stop  1.0h
  nelson       $11.60 -> $16.22 (+39.8%)  trail  1.3h
  KarenBench   $11.84 -> $14.93 (+26.1%)  trail  1.7h
  SIS          $12.00 -> $7.69 (-35.9%)  stop  0.3h
signals skipped by the sizer/risk rules: already_traded_token 806, daily_loss_limit 341, cooldown_after_loss 29, max_open_positions 5

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-11-07 04:00 UTC
================================================================
equity $288.58 (-42.3%) | cash $275.52 | open 1 | max drawdown -49.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 111 | win 24/111 (22%) | avg net -9.5% | realized $-209.98 | expectancy $-1.89/trade
exits: stop 86, trail 25
open:
  Fortnite2    cost $14.50  now $13.07 (-9.9%)  held 0.2h
last trades:
  Fireball     $14.30 -> $11.10 (-22.3%)  stop  0.3h
  DIHBALL      $14.30 -> $9.82 (-31.3%)  stop  0.2h
  Split        $13.92 -> $10.35 (-25.6%)  stop  0.7h
  MEMECARD     $13.92 -> $20.01 (+43.7%)  trail  1.3h
  MoonBoy      $14.05 -> $25.11 (+78.7%)  trail  0.8h
  NBA          $14.60 -> $19.15 (+31.2%)  trail  1.3h
  STEADY       $14.83 -> $11.52 (-22.3%)  stop  0.2h
  Artcoin      $14.66 -> $11.43 (-22.1%)  stop  1.3h
signals skipped by the sizer/risk rules: setup_rejected:few_buyers_now 458, daily_loss_limit 269, setup_rejected:dumping_now 185, setup_rejected:sellers_dominate_now 149, setup_rejected:b_bundled 124, setup_rejected:operator_cluster 71, setup_rejected:volume_dried_up 61, setup_rejected:lp_not_locked 55, setup_rejected:clustered_supply 47, setup_rejected:top10_concentrated 33, setup_rejected:bundled_buys 24, setup_rejected:b_received 20, setup_rejected:unknown:rugcheck_no_report 15, cooldown_after_loss 12, setup_rejected:rc_danger:Low Liquidity 11, setup_rejected:rc_danger:Creator history of rugged tokens 7, setup_rejected:unknown:lp_lock 6, setup_rejected:b_fresh 1, max_open_positions 1

================================================================
PAPER BOOK C: copy-trading watched wallets (30s delay, mirror exits)
  pricing: model | start $500.00 on 2026-11-24 09:00 UTC
================================================================
equity $341.52 (-31.7%) | cash $316.48 | open 1 | max drawdown -32.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 35 | win 4/35 (11%) | avg net -21.8% | realized $-161.77 | expectancy $-4.62/trade
exits: mirror_sell 33, stop 2
  (n=35 < 100: noise, not evidence)
open:
  santa        cost $21.75  now $25.05 (+15.2%)  held 56.2h
last trades:
  DOJODOG      $18.98 -> $12.96 (-31.7%)  mirror_sell  0.0h
  WINTER       $18.68 -> $11.93 (-36.1%)  mirror_sell  0.2h
  Solve        $18.32 -> $17.53 (-4.3%)  mirror_sell  0.3h
  Solve        $18.32 -> $16.93 (-7.6%)  mirror_sell  0.3h
  ACTX         $18.22 -> $16.38 (-10.1%)  mirror_sell  0.0h
  CONTROLLER   $18.13 -> $14.77 (-18.5%)  mirror_sell  0.2h
  FAUCET       $17.96 -> $10.44 (-41.9%)  mirror_sell  0.0h
  Heliveil     $17.58 -> $7.42 (-57.8%)  mirror_sell  0.0h
signals skipped by the sizer/risk rules: copy:liquidity_too_low 268, copy:no_pool 57, daily_loss_limit 53, copy:no_price_at_delay 31

BOOK C per wallet  (watching 3 wallets, 1890 wallet trades seen)
wallet        label          closed  open  win%  avg net    P&L $
CdF2qk…TyLu   v2-pass             4     0    0%   -21.2%   -17.47
EDBMUo…Zfj7   t2-GTAVI/XV-a       6     0   17%   -42.4%   -61.84
HSq83t…YPbW   v2-near-hold4      25     1   12%   -16.9%   -82.47
Drop wallets with negative expectancy after ~20 copied trades each.

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
