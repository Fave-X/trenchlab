# TrenchLab report

Updated: 2026-12-04 03:42 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           186878
passed SCOUT         409
  killed by SCORE    50
  killed by AUDIT    144
FINAL PASS           215

top kill reasons at first sighting (a pool can have several):
  too_young                   184491
  few_unique_buyers           175210
  liquidity_low               172515
  volume_below_liquidity      129706
  sells_dominate               50929
  wash_churn                   40219
  overheated                   17352
  missing                       5527
  too_old                       1580
  copy_trade                      99

OUTCOMES (median price change from first sighting / first pass; 11365 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                  215    -5.0%   -13.3%   -39.9%   -83.3%    58%
SCOUT PASS, killed later    194   +10.1%   +18.0%    +0.0%   -63.7%    40%
KILLED (tracked)          25012    +0.4%   -54.2%   -85.7%    -0.1%    26%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     808    -80.4%    -68.9%    19%
copy_trade                     99    -67.4%    -65.0%     8%
wash_churn                     89     -0.5%    -85.6%    22%
too_old                        56     -0.6%     -0.4%    11%
liquidity_low                  41    -69.9%    -72.0%    56%
overheated                     26     -3.6%    -56.0%    35%
volume_below_liquidity          9     -2.8%    +40.3%    33%
sells_dominate                  3    -75.0%       -      67%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+       129    -42.6%    -93.2%    44%
70-79     165    -40.4%    -77.7%    54%
60-69      84    -28.3%    -86.7%    51%
<60        31     -2.3%    -63.7%    42%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none     1617     +1.0%     -6.7%    -53.4%    23%
<15%      557    +10.6%    -11.7%    -57.7%    26%
15-30%     51     -0.1%    -13.0%     +0.4%    47%
30%+       45     -0.4%     -0.9%     +0.5%    38%
bundled     n   +1h med   +4h med  +24h med   rug%
none     1416     +0.7%     -1.5%    -40.1%    22%
<20%      762    +12.3%    -59.6%    -93.0%    24%
20%+       92     +7.8%    -99.0%  +1071.7%    76%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%     2178     +2.2%     -4.4%    -46.0%    23%
20-40%     45     -1.5%    -99.3%    -99.5%    82%
40%+       47    -48.1%    -99.4%  +1071.7%    60%
tokens analysed: 2071 | helius credits today: 1632/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%  214    22%     -9.7%   -14.8%   -99.7%
   -6%     20%  214    24%     -9.8%   -15.0%   -99.7%
   -6%     30%  214    21%    -10.1%   -15.7%   -99.7%
  -10%     12%  214    25%    -10.2%   -17.3%   -99.7%
  -10%     20%  214    28%    -10.4%   -18.0%   -99.7%
  -10%     30%  214    26%    -10.5%   -18.9%   -99.7%
  -15%     12%  214    29%    -10.6%   -20.1%   -99.7%
  -15%     20%  214    32%    -10.5%   -21.0%   -99.7%
  -15%     30%  214    30%    -10.9%   -21.5%   -99.7%
  -25%     12%  214    32%    -12.7%   -21.3%   -99.7%
  -25%     20%  214    37%    -13.1%   -29.5%   -99.7%
  -25%     30%  214    35%    -14.1%   -30.9%   -99.7%
  best so far: stop -6%, trail from +12% -> avg -9.7% per trade over n=214

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C
started                  11-06 08:00   11-07 04:00   11-24 09:00
equity                       $191.43       $273.90       $229.27
return                        -61.7%        -45.2%        -54.1%
closed trades                    156           118            57
win rate                         21%           22%           14%
avg net / trade               -11.8%         -9.9%        -26.8%
expectancy $/trade            $-1.98        $-1.92        $-4.75
max drawdown                  -97.6%        -49.6%        -55.3%
open now                           1             1             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-11-06 08:00 UTC
================================================================
equity $191.43 (-61.7%) | cash $181.86 | open 1 | max drawdown -97.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 156 | win 33/156 (21%) | avg net -11.8% | realized $-308.57 | expectancy $-1.98/trade
exits: stop 117, trail 38, dead_no_route 1
open:
  QI           cost $9.57  now $9.57 (+0.0%)  held 0.0h
last trades:
  SIS          $12.00 -> $7.69 (-35.9%)  stop  0.3h
  GROKTIMUS    $11.77 -> $7.77 (-34.0%)  stop  0.2h
  DUCK         $11.57 -> $0.00 (-100.0%)  stop  0.2h
  INFINITE     $11.00 -> $0.00 (-100.0%)  stop  0.2h
  PEGE         $10.45 -> $0.15 (-98.5%)  stop  0.5h
  OPCAT        $9.93 -> $7.41 (-25.4%)  stop  0.2h
  qOMPUTE      $9.80 -> $8.81 (-10.1%)  stop  0.2h
  QLESS        $9.76 -> $6.08 (-37.7%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 855, daily_loss_limit 341, cooldown_after_loss 29, max_open_positions 5

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-11-07 04:00 UTC
================================================================
equity $273.90 (-45.2%) | cash $260.20 | open 1 | max drawdown -49.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 118 | win 26/118 (22%) | avg net -9.9% | realized $-226.10 | expectancy $-1.92/trade
exits: stop 91, trail 27
open:
  Jordglob     cost $13.70  now $13.70 (+0.0%)  held 0.0h
last trades:
  Artcoin      $14.66 -> $11.43 (-22.1%)  stop  1.3h
  Fortnite2    $14.50 -> $11.79 (-18.7%)  stop  0.3h
  MemeGuys     $14.37 -> $12.60 (-12.3%)  stop  0.2h
  MoonDoge     $14.28 -> $11.33 (-20.6%)  stop  0.7h
  CEO          $14.31 -> $20.27 (+41.7%)  trail  2.5h
  OPCAT        $14.43 -> $15.74 (+9.1%)  trail  0.3h
  qOMPUTE      $14.49 -> $0.00 (-100.0%)  stop  1.3h
  MARS         $14.64 -> $13.17 (-10.1%)  stop  0.5h
signals skipped by the sizer/risk rules: setup_rejected:few_buyers_now 477, daily_loss_limit 269, setup_rejected:dumping_now 189, setup_rejected:sellers_dominate_now 151, setup_rejected:b_bundled 124, setup_rejected:operator_cluster 71, setup_rejected:volume_dried_up 62, setup_rejected:lp_not_locked 55, setup_rejected:clustered_supply 47, setup_rejected:unknown:rugcheck_no_report 37, setup_rejected:top10_concentrated 33, setup_rejected:bundled_buys 24, setup_rejected:b_received 20, cooldown_after_loss 12, setup_rejected:rc_danger:Low Liquidity 11, setup_rejected:rc_danger:Creator history of rugged tokens 7, setup_rejected:unknown:lp_lock 6, setup_rejected:b_fresh 1, max_open_positions 1

================================================================
PAPER BOOK C: copy-trading watched wallets (30s delay, mirror exits)
  pricing: model | start $500.00 on 2026-11-24 09:00 UTC
================================================================
equity $229.27 (-54.1%) | cash $229.27 | open 0 | max drawdown -55.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 57 | win 8/57 (14%) | avg net -26.8% | realized $-270.73 | expectancy $-4.75/trade
exits: mirror_sell 52, stop 4, time 1
  (n=57 < 100: noise, not evidence)
last trades:
  Mirumi       $12.97 -> $10.47 (-19.3%)  mirror_sell  0.0h
  BART         $12.84 -> $0.00 (-100.0%)  mirror_sell  0.2h
  UNPAIR       $12.20 -> $5.80 (-52.5%)  mirror_sell  0.0h
  Tinfoil      $11.88 -> $7.71 (-35.1%)  mirror_sell  0.2h
  ANSEM        $11.67 -> $9.97 (-14.6%)  mirror_sell  0.0h
  Jordglob     $11.59 -> $8.77 (-24.3%)  mirror_sell  0.2h
  Bob          $11.45 -> $7.49 (-34.6%)  mirror_sell  0.0h
  KROG         $11.25 -> $15.53 (+38.0%)  mirror_sell  0.2h
signals skipped by the sizer/risk rules: copy:liquidity_too_low 271, daily_loss_limit 62, copy:no_pool 58, copy:no_price_at_delay 31

BOOK C per wallet  (watching 3 wallets, 1977 wallet trades seen)
wallet        label          closed  open  win%  avg net    P&L $
CdF2qk…TyLu   v2-pass             4     0    0%   -21.2%   -17.47
EDBMUo…Zfj7   t2-GTAVI/XV-a       6     0   17%   -42.4%   -61.84
HSq83t…YPbW   v2-near-hold4      47     0   15%   -25.3%  -191.43
Drop wallets with negative expectancy after ~20 copied trades each.

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
