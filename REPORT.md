# TrenchLab report

Updated: 2026-11-29 18:32 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           173901
passed SCOUT         379
  killed by SCORE    45
  killed by AUDIT    127
FINAL PASS           207

top kill reasons at first sighting (a pool can have several):
  too_young                   171693
  few_unique_buyers           163016
  liquidity_low               161123
  volume_below_liquidity      121334
  sells_dominate               47134
  wash_churn                   37260
  overheated                   16074
  missing                       4561
  too_old                       1493
  copy_trade                      79

OUTCOMES (median price change from first sighting / first pass; 10583 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                  207    -5.0%   -14.7%   -40.8%   -84.3%    59%
SCOUT PASS, killed later    172   +10.1%   +16.5%    -2.3%   -74.6%    40%
KILLED (tracked)          23503    +0.3%   -55.4%   -85.4%    -0.3%    26%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     722    -77.2%    -68.9%    20%
copy_trade                     79    -68.3%    -90.7%     9%
wash_churn                     69     +0.0%    -85.6%    23%
too_old                        53     -0.6%     -0.4%    11%
liquidity_low                  38    -68.7%    -72.0%    55%
overheated                     24     -3.0%    -56.0%    33%
volume_below_liquidity          9     -2.8%    +40.3%    33%
sells_dominate                  3    -75.0%       -      67%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+       115    -43.9%    -93.3%    47%
70-79     157    -44.3%    -77.5%    53%
60-69      78    -30.1%    -92.1%    54%
<60        29     -6.1%    -63.7%    45%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none     1499     +0.9%     -7.3%    -56.1%    24%
<15%      456     +7.9%    -14.2%    -57.7%    29%
15-30%     47     -0.1%     -7.9%     +0.4%    45%
30%+       42     -0.6%     -0.9%     +0.5%    38%
bundled     n   +1h med   +4h med  +24h med   rug%
none     1305     +0.6%     -1.7%    -42.1%    23%
<20%      658     +8.2%    -58.4%    -93.0%    25%
20%+       81     +5.9%    -99.0%  +1071.7%    78%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%     1961     +1.1%     -5.1%    -48.4%    24%
20-40%     44     -0.7%    -99.2%    -99.5%    80%
40%+       39    -87.3%    -99.4%  +1071.7%    62%
tokens analysed: 1854 | helius credits today: 7508/25000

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
equity                       $235.49       $288.55       $337.18
return                        -52.9%        -42.3%        -32.6%
closed trades                    149           115            39
win rate                         22%           22%           15%
avg net / trade                -9.6%         -9.2%        -19.8%
expectancy $/trade            $-1.78        $-1.84        $-4.17
max drawdown                  -57.9%        -49.4%        -34.2%
open now                           0             0             1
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
equity $288.55 (-42.3%) | cash $288.55 | open 0 | max drawdown -49.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 115 | win 25/115 (22%) | avg net -9.2% | realized $-211.45 | expectancy $-1.84/trade
exits: stop 89, trail 26
last trades:
  MoonBoy      $14.05 -> $25.11 (+78.7%)  trail  0.8h
  NBA          $14.60 -> $19.15 (+31.2%)  trail  1.3h
  STEADY       $14.83 -> $11.52 (-22.3%)  stop  0.2h
  Artcoin      $14.66 -> $11.43 (-22.1%)  stop  1.3h
  Fortnite2    $14.50 -> $11.79 (-18.7%)  stop  0.3h
  MemeGuys     $14.37 -> $12.60 (-12.3%)  stop  0.2h
  MoonDoge     $14.28 -> $11.33 (-20.6%)  stop  0.7h
  CEO          $14.31 -> $20.27 (+41.7%)  trail  2.5h
signals skipped by the sizer/risk rules: setup_rejected:few_buyers_now 458, daily_loss_limit 269, setup_rejected:dumping_now 188, setup_rejected:sellers_dominate_now 151, setup_rejected:b_bundled 124, setup_rejected:operator_cluster 71, setup_rejected:volume_dried_up 62, setup_rejected:lp_not_locked 55, setup_rejected:clustered_supply 47, setup_rejected:unknown:rugcheck_no_report 34, setup_rejected:top10_concentrated 33, setup_rejected:bundled_buys 24, setup_rejected:b_received 20, cooldown_after_loss 12, setup_rejected:rc_danger:Low Liquidity 11, setup_rejected:rc_danger:Creator history of rugged tokens 7, setup_rejected:unknown:lp_lock 6, setup_rejected:b_fresh 1, max_open_positions 1

================================================================
PAPER BOOK C: copy-trading watched wallets (30s delay, mirror exits)
  pricing: model | start $500.00 on 2026-11-24 09:00 UTC
================================================================
equity $337.18 (-32.6%) | cash $320.32 | open 1 | max drawdown -34.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 39 | win 6/39 (15%) | avg net -19.8% | realized $-162.82 | expectancy $-4.17/trade
exits: mirror_sell 36, stop 2, time 1
  (n=39 < 100: noise, not evidence)
open:
  DREAM        cost $16.86  now $16.86 (+0.0%)  held 0.0h
last trades:
  ACTX         $18.22 -> $16.38 (-10.1%)  mirror_sell  0.0h
  CONTROLLER   $18.13 -> $14.77 (-18.5%)  mirror_sell  0.2h
  FAUCET       $17.96 -> $10.44 (-41.9%)  mirror_sell  0.0h
  Heliveil     $17.58 -> $7.42 (-57.8%)  mirror_sell  0.0h
  beanies      $17.08 -> $9.89 (-42.1%)  mirror_sell  0.3h
  丁未           $16.72 -> $13.91 (-16.8%)  mirror_sell  0.0h
  pStocks      $16.57 -> $21.39 (+29.1%)  mirror_sell  0.2h
  santa        $21.75 -> $25.89 (+19.0%)  time  72.0h
signals skipped by the sizer/risk rules: copy:liquidity_too_low 270, copy:no_pool 57, daily_loss_limit 53, copy:no_price_at_delay 31

BOOK C per wallet  (watching 3 wallets, 1903 wallet trades seen)
wallet        label          closed  open  win%  avg net    P&L $
CdF2qk…TyLu   v2-pass             4     0    0%   -21.2%   -17.47
EDBMUo…Zfj7   t2-GTAVI/XV-a       6     0   17%   -42.4%   -61.84
HSq83t…YPbW   v2-near-hold4      29     1   17%   -14.9%   -83.51
Drop wallets with negative expectancy after ~20 copied trades each.

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
