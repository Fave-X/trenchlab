# TrenchLab report

Updated: 2026-12-04 13:22 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           189828
passed SCOUT         414
  killed by SCORE    52
  killed by AUDIT    145
FINAL PASS           217

top kill reasons at first sighting (a pool can have several):
  too_young                   187408
  few_unique_buyers           177988
  liquidity_low               175244
  volume_below_liquidity      131774
  sells_dominate               51755
  wash_churn                   40965
  overheated                   17668
  missing                       5603
  too_old                       1602
  copy_trade                     101

OUTCOMES (median price change from first sighting / first pass; 11565 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                  217    -5.0%   -13.2%   -39.9%   -83.3%    58%
SCOUT PASS, killed later    197   +10.1%   +18.4%    +0.0%   -63.7%    40%
KILLED (tracked)          25364    +0.5%   -53.5%   -85.9%    -0.1%    26%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     827    -81.5%    -68.9%    19%
copy_trade                    101    -65.1%    -65.0%     8%
wash_churn                     90     +0.0%    -85.6%    22%
too_old                        56     -0.6%     -0.4%    11%
liquidity_low                  41    -69.9%    -72.0%    56%
overheated                     27     -3.6%    -56.0%    33%
volume_below_liquidity          9     -2.8%    +40.3%    33%
sells_dominate                  3    -75.0%       -      67%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+       129    -43.3%    -93.2%    44%
70-79     169    -40.4%    -77.7%    53%
60-69      84    -28.3%    -86.7%    51%
<60        32     -2.3%    -63.7%    41%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none     1645     +1.2%     -7.2%    -53.4%    23%
<15%      578    +11.5%    -11.2%    -57.7%    26%
15-30%     52     -0.1%    -13.0%     +0.4%    46%
30%+       45     -0.4%     -0.9%     +0.5%    38%
bundled     n   +1h med   +4h med  +24h med   rug%
none     1441     +0.7%     -1.6%    -40.1%    22%
<20%      787    +13.6%    -58.5%    -93.0%    23%
20%+       92     +7.8%    -99.0%  +1071.7%    76%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%     2226     +2.9%     -4.4%    -46.0%    23%
20-40%     46     -1.5%    -99.4%    -99.5%    80%
40%+       48    -24.0%    -99.4%  +1071.7%    60%
tokens analysed: 2121 | helius credits today: 4565/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%  217    22%     -9.9%   -14.9%   -99.7%
   -6%     20%  217    24%     -9.9%   -15.0%   -99.7%
   -6%     30%  217    21%    -10.2%   -15.7%   -99.7%
  -10%     12%  217    25%    -10.4%   -17.5%   -99.7%
  -10%     20%  217    27%    -10.5%   -17.8%   -99.7%
  -10%     30%  217    25%    -10.6%   -18.7%   -99.7%
  -15%     12%  217    29%    -10.5%   -20.1%   -99.7%
  -15%     20%  217    32%    -10.5%   -21.0%   -99.7%
  -15%     30%  217    30%    -10.9%   -21.4%   -99.7%
  -25%     12%  217    32%    -12.7%   -21.3%   -99.7%
  -25%     20%  217    37%    -13.0%   -29.6%   -99.7%
  -25%     30%  217    35%    -14.1%   -30.9%   -99.7%
  best so far: stop -6%, trail from +12% -> avg -9.9% per trade over n=217

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C
started                  11-06 08:00   11-07 04:00   11-24 09:00
equity                       $185.95       $272.07       $232.64
return                        -62.8%        -45.6%        -53.5%
closed trades                    159           119            60
win rate                         21%           22%           15%
avg net / trade               -11.9%         -9.9%        -25.4%
expectancy $/trade            $-1.98        $-1.92        $-4.51
max drawdown                  -97.7%        -49.9%        -55.3%
open now                           0             0             1
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-11-06 08:00 UTC
================================================================
equity $185.95 (-62.8%) | cash $185.95 | open 0 | max drawdown -97.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 159 | win 33/159 (21%) | avg net -11.9% | realized $-314.05 | expectancy $-1.98/trade
exits: stop 120, trail 38, dead_no_route 1
last trades:
  INFINITE     $11.00 -> $0.00 (-100.0%)  stop  0.2h
  PEGE         $10.45 -> $0.15 (-98.5%)  stop  0.5h
  OPCAT        $9.93 -> $7.41 (-25.4%)  stop  0.2h
  qOMPUTE      $9.80 -> $8.81 (-10.1%)  stop  0.2h
  QLESS        $9.76 -> $6.08 (-37.7%)  stop  0.2h
  QI           $9.57 -> $8.53 (-10.8%)  stop  0.5h
  Jesus        $9.52 -> $7.90 (-17.0%)  stop  0.2h
  HI           $9.44 -> $6.62 (-29.9%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 876, daily_loss_limit 341, cooldown_after_loss 29, max_open_positions 5

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-11-07 04:00 UTC
================================================================
equity $272.07 (-45.6%) | cash $272.07 | open 0 | max drawdown -49.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 119 | win 26/119 (22%) | avg net -9.9% | realized $-227.93 | expectancy $-1.92/trade
exits: stop 92, trail 27
last trades:
  Fortnite2    $14.50 -> $11.79 (-18.7%)  stop  0.3h
  MemeGuys     $14.37 -> $12.60 (-12.3%)  stop  0.2h
  MoonDoge     $14.28 -> $11.33 (-20.6%)  stop  0.7h
  CEO          $14.31 -> $20.27 (+41.7%)  trail  2.5h
  OPCAT        $14.43 -> $15.74 (+9.1%)  trail  0.3h
  qOMPUTE      $14.49 -> $0.00 (-100.0%)  stop  1.3h
  MARS         $14.64 -> $13.17 (-10.1%)  stop  0.5h
  Jordglob     $13.70 -> $11.87 (-13.3%)  stop  0.2h
signals skipped by the sizer/risk rules: setup_rejected:few_buyers_now 477, daily_loss_limit 281, setup_rejected:dumping_now 191, setup_rejected:sellers_dominate_now 151, setup_rejected:b_bundled 124, setup_rejected:operator_cluster 71, setup_rejected:volume_dried_up 66, setup_rejected:lp_not_locked 55, setup_rejected:clustered_supply 47, setup_rejected:unknown:rugcheck_no_report 37, setup_rejected:top10_concentrated 33, setup_rejected:bundled_buys 24, setup_rejected:b_received 20, cooldown_after_loss 12, setup_rejected:rc_danger:Low Liquidity 11, setup_rejected:rc_danger:Creator history of rugged tokens 7, setup_rejected:unknown:lp_lock 6, setup_rejected:b_fresh 1, max_open_positions 1

================================================================
PAPER BOOK C: copy-trading watched wallets (30s delay, mirror exits)
  pricing: model | start $500.00 on 2026-11-24 09:00 UTC
================================================================
equity $232.64 (-53.5%) | cash $217.89 | open 1 | max drawdown -55.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 60 | win 9/60 (15%) | avg net -25.4% | realized $-270.64 | expectancy $-4.51/trade
exits: mirror_sell 55, stop 4, time 1
  (n=60 < 100: noise, not evidence)
open:
  Prian        cost $11.47  now $14.74 (+28.5%)  held 0.2h
last trades:
  Tinfoil      $11.88 -> $7.71 (-35.1%)  mirror_sell  0.2h
  ANSEM        $11.67 -> $9.97 (-14.6%)  mirror_sell  0.0h
  Jordglob     $11.59 -> $8.77 (-24.3%)  mirror_sell  0.2h
  Bob          $11.45 -> $7.49 (-34.6%)  mirror_sell  0.0h
  KROG         $11.25 -> $15.53 (+38.0%)  mirror_sell  0.2h
  毒うさぎ         $11.46 -> $14.98 (+30.7%)  mirror_sell  0.2h
  SHELDON      $11.63 -> $9.35 (-19.6%)  mirror_sell  0.0h
  MEME         $11.64 -> $10.49 (-9.9%)  mirror_sell  2.0h
signals skipped by the sizer/risk rules: copy:liquidity_too_low 271, daily_loss_limit 62, copy:no_pool 58, copy:no_price_at_delay 31

BOOK C per wallet  (watching 3 wallets, 1986 wallet trades seen)
wallet        label          closed  open  win%  avg net    P&L $
CdF2qk…TyLu   v2-pass             4     0    0%   -21.2%   -17.47
EDBMUo…Zfj7   t2-GTAVI/XV-a       6     0   17%   -42.4%   -61.84
HSq83t…YPbW   v2-near-hold4      50     1   16%   -23.7%  -191.33
Drop wallets with negative expectancy after ~20 copied trades each.

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
