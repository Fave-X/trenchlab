# TrenchLab report

Updated: 2026-12-03 23:11 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           185523
passed SCOUT         403
  killed by SCORE    49
  killed by AUDIT    142
FINAL PASS           212

top kill reasons at first sighting (a pool can have several):
  too_young                   183163
  few_unique_buyers           173938
  liquidity_low               171295
  volume_below_liquidity      128817
  sells_dominate               50593
  wash_churn                   39884
  overheated                   17207
  missing                       5467
  too_old                       1570
  copy_trade                      96

OUTCOMES (median price change from first sighting / first pass; 11279 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                  212    -4.9%   -13.9%   -40.0%   -83.3%    58%
SCOUT PASS, killed later    191   +10.1%   +17.8%    +0.0%   -63.7%    40%
KILLED (tracked)          24850    +0.5%   -54.2%   -85.9%    -0.1%    26%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     792    -80.4%    -68.9%    20%
copy_trade                     96    -68.3%    -65.0%     8%
wash_churn                     84     -1.0%    -85.6%    24%
too_old                        56     -0.6%     -0.4%    11%
liquidity_low                  40    -69.9%    -72.0%    57%
overheated                     26     -3.6%    -56.0%    35%
volume_below_liquidity          9     -2.8%    +40.3%    33%
sells_dominate                  3    -75.0%       -      67%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+       126    -42.6%    -93.2%    44%
70-79     164    -40.8%    -77.7%    54%
60-69      83    -28.3%    -86.7%    51%
<60        30     -5.2%    -63.7%    43%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none     1598     +1.0%     -6.7%    -53.4%    23%
<15%      542    +10.2%    -13.1%    -57.7%    27%
15-30%     51     -0.1%    -13.0%     +0.4%    47%
30%+       44     -0.5%     -1.1%     +0.5%    39%
bundled     n   +1h med   +4h med  +24h med   rug%
none     1398     +0.7%     -1.5%    -40.1%    22%
<20%      745    +11.8%    -59.6%    -93.0%    24%
20%+       92     +7.8%    -99.0%  +1071.7%    76%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%     2146     +2.1%     -4.5%    -46.0%    23%
20-40%     43     -1.5%    -99.4%    -99.5%    84%
40%+       46    -24.0%    -99.4%  +1071.7%    59%
tokens analysed: 2036 | helius credits today: 540/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%  211    22%     -9.5%   -14.7%   -99.7%
   -6%     20%  211    24%     -9.6%   -15.0%   -99.7%
   -6%     30%  211    22%     -9.9%   -15.6%   -99.7%
  -10%     12%  211    26%     -9.6%   -17.1%   -99.7%
  -10%     20%  211    28%     -9.7%   -17.7%   -99.7%
  -10%     30%  211    26%     -9.9%   -18.6%   -99.7%
  -15%     12%  211    29%     -9.9%   -19.9%   -99.7%
  -15%     20%  211    33%     -9.9%   -21.0%   -99.7%
  -15%     30%  211    30%    -10.3%   -21.3%   -99.7%
  -25%     12%  211    32%    -12.1%   -20.7%   -99.7%
  -25%     20%  211    38%    -12.4%   -29.3%   -99.7%
  -25%     30%  211    35%    -13.5%   -30.9%   -99.7%
  best so far: stop -6%, trail from +12% -> avg -9.5% per trade over n=211

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C
started                  11-06 08:00   11-07 04:00   11-24 09:00
equity                       $198.62       $288.55       $237.65
return                        -60.3%        -42.3%        -52.5%
closed trades                    153           115            52
win rate                         22%           22%           13%
avg net / trade               -11.5%         -9.2%        -28.0%
expectancy $/trade            $-1.97        $-1.84        $-5.05
max drawdown                  -97.6%        -49.4%        -52.8%
open now                           1             0             1
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-11-06 08:00 UTC
================================================================
equity $198.62 (-60.3%) | cash $188.69 | open 1 | max drawdown -97.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 153 | win 33/153 (22%) | avg net -11.5% | realized $-301.38 | expectancy $-1.97/trade
exits: stop 114, trail 38, dead_no_route 1
open:
  OPCAT        cost $9.93  now $9.93 (+0.0%)  held 0.0h
last trades:
  CEO          $11.67 -> $10.33 (-11.5%)  stop  1.0h
  nelson       $11.60 -> $16.22 (+39.8%)  trail  1.3h
  KarenBench   $11.84 -> $14.93 (+26.1%)  trail  1.7h
  SIS          $12.00 -> $7.69 (-35.9%)  stop  0.3h
  GROKTIMUS    $11.77 -> $7.77 (-34.0%)  stop  0.2h
  DUCK         $11.57 -> $0.00 (-100.0%)  stop  0.2h
  INFINITE     $11.00 -> $0.00 (-100.0%)  stop  0.2h
  PEGE         $10.45 -> $0.15 (-98.5%)  stop  0.5h
signals skipped by the sizer/risk rules: already_traded_token 840, daily_loss_limit 341, cooldown_after_loss 29, max_open_positions 5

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
signals skipped by the sizer/risk rules: setup_rejected:few_buyers_now 477, daily_loss_limit 269, setup_rejected:dumping_now 188, setup_rejected:sellers_dominate_now 151, setup_rejected:b_bundled 124, setup_rejected:operator_cluster 71, setup_rejected:volume_dried_up 62, setup_rejected:lp_not_locked 55, setup_rejected:clustered_supply 47, setup_rejected:unknown:rugcheck_no_report 37, setup_rejected:top10_concentrated 33, setup_rejected:bundled_buys 24, setup_rejected:b_received 20, cooldown_after_loss 12, setup_rejected:rc_danger:Low Liquidity 11, setup_rejected:rc_danger:Creator history of rugged tokens 7, setup_rejected:unknown:lp_lock 6, setup_rejected:b_fresh 1, max_open_positions 1

================================================================
PAPER BOOK C: copy-trading watched wallets (30s delay, mirror exits)
  pricing: model | start $500.00 on 2026-11-24 09:00 UTC
================================================================
equity $237.65 (-52.5%) | cash $225.77 | open 1 | max drawdown -52.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 52 | win 7/52 (13%) | avg net -28.0% | realized $-262.35 | expectancy $-5.05/trade
exits: mirror_sell 47, stop 4, time 1
  (n=52 < 100: noise, not evidence)
open:
  Tinfoil      cost $11.88  now $11.88 (+0.0%)  held 0.0h
last trades:
  dawg         $16.30 -> $8.84 (-45.8%)  mirror_sell  0.0h
  QED          $15.92 -> $0.00 (-100.0%)  mirror_sell  0.0h
  DIT          $15.13 -> $0.00 (-100.0%)  mirror_sell  0.0h
  TOWER        $14.37 -> $0.00 (-100.0%)  stop  0.3h
  MiHaoPepe    $13.65 -> $0.00 (-100.0%)  stop  0.3h
  Mirumi       $12.97 -> $10.47 (-19.3%)  mirror_sell  0.0h
  BART         $12.84 -> $0.00 (-100.0%)  mirror_sell  0.2h
  UNPAIR       $12.20 -> $5.80 (-52.5%)  mirror_sell  0.0h
signals skipped by the sizer/risk rules: copy:liquidity_too_low 271, daily_loss_limit 62, copy:no_pool 58, copy:no_price_at_delay 31

BOOK C per wallet  (watching 3 wallets, 1965 wallet trades seen)
wallet        label          closed  open  win%  avg net    P&L $
CdF2qk…TyLu   v2-pass             4     0    0%   -21.2%   -17.47
EDBMUo…Zfj7   t2-GTAVI/XV-a       6     0   17%   -42.4%   -61.84
HSq83t…YPbW   v2-near-hold4      42     1   14%   -26.6%  -183.05
Drop wallets with negative expectancy after ~20 copied trades each.

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
