# TrenchLab report

Updated: 2026-12-05 04:22 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           194383
passed SCOUT         422
  killed by SCORE    52
  killed by AUDIT    150
FINAL PASS           220

top kill reasons at first sighting (a pool can have several):
  too_young                   191922
  few_unique_buyers           182368
  liquidity_low               179447
  volume_below_liquidity      134923
  sells_dominate               53171
  wash_churn                   42027
  overheated                   18054
  missing                       5837
  too_old                       1620
  copy_trade                     105

OUTCOMES (median price change from first sighting / first pass; 11785 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                  220    -4.9%   -13.2%   -40.0%   -83.0%    58%
SCOUT PASS, killed later    202   +10.3%   +18.0%    -0.5%   -52.9%    39%
KILLED (tracked)          25778    +0.5%   -53.1%   -86.1%    -0.4%    26%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     833    -81.9%    -68.9%    19%
copy_trade                    105    -65.1%    -49.2%     8%
wash_churn                     97     -0.5%    -97.5%    24%
too_old                        56     -0.6%     -0.4%    12%
liquidity_low                  42    -72.2%    -72.0%    57%
overheated                     27     -3.6%    -56.0%    33%
volume_below_liquidity          9     -2.8%    +40.3%    33%
sells_dominate                  3    -75.0%       -      67%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+       129    -43.3%    -93.2%    44%
70-79     174    -43.9%    -78.0%    54%
60-69      87    -24.1%    -86.7%    49%
<60        32     +0.6%    -52.9%    41%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none     1666     +1.3%     -7.4%    -56.1%    23%
<15%      592    +11.5%    -11.2%    -57.7%    26%
15-30%     52     -0.1%     -7.9%     +0.4%    46%
30%+       45     -0.4%     -0.9%     +0.1%    38%
bundled     n   +1h med   +4h med  +24h med   rug%
none     1461     +0.7%     -1.8%    -40.1%    22%
<20%      802    +15.1%    -59.6%    -93.0%    24%
20%+       92     +7.8%    -99.0%  +1071.7%    76%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%     2258     +3.0%     -5.1%    -48.4%    23%
20-40%     47     -3.9%    -99.4%    -99.1%    81%
40%+       50    -29.3%    -99.4%  +1071.7%    62%
tokens analysed: 2151 | helius credits today: 904/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%  219    21%    -10.0%   -14.9%   -99.7%
   -6%     20%  219    23%    -10.1%   -15.1%   -99.7%
   -6%     30%  219    21%    -10.4%   -15.9%   -99.7%
  -10%     12%  219    25%    -10.5%   -17.5%   -99.7%
  -10%     20%  219    27%    -10.7%   -17.8%   -99.7%
  -10%     30%  219    25%    -10.8%   -18.7%   -99.7%
  -15%     12%  219    28%    -10.7%   -20.1%   -99.7%
  -15%     20%  219    32%    -10.6%   -21.0%   -99.7%
  -15%     30%  219    30%    -11.0%   -21.4%   -99.7%
  -25%     12%  219    32%    -12.7%   -21.3%   -99.7%
  -25%     20%  219    37%    -13.2%   -29.6%   -99.7%
  -25%     30%  219    34%    -14.2%   -30.9%   -99.7%
  best so far: stop -6%, trail from +12% -> avg -10.0% per trade over n=219

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C
started                  11-06 08:00   11-07 04:00   11-24 09:00
equity                       $180.97       $272.73       $224.08
return                        -63.8%        -45.5%        -55.2%
closed trades                    161           120            65
win rate                         20%           22%           15%
avg net / trade               -12.1%         -9.9%        -24.2%
expectancy $/trade            $-1.98        $-1.92        $-4.24
max drawdown                  -97.8%        -50.4%        -55.5%
open now                           1             1             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-11-06 08:00 UTC
================================================================
equity $180.97 (-63.8%) | cash $171.92 | open 1 | max drawdown -97.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 161 | win 33/161 (20%) | avg net -12.1% | realized $-319.03 | expectancy $-1.98/trade
exits: stop 122, trail 38, dead_no_route 1
open:
  P=NIS        cost $9.05  now $9.05 (+0.0%)  held 0.0h
last trades:
  OPCAT        $9.93 -> $7.41 (-25.4%)  stop  0.2h
  qOMPUTE      $9.80 -> $8.81 (-10.1%)  stop  0.2h
  QLESS        $9.76 -> $6.08 (-37.7%)  stop  0.2h
  QI           $9.57 -> $8.53 (-10.8%)  stop  0.5h
  Jesus        $9.52 -> $7.90 (-17.0%)  stop  0.2h
  HI           $9.44 -> $6.62 (-29.9%)  stop  0.2h
  Suzy         $9.30 -> $7.77 (-16.4%)  stop  0.7h
  JESUSINU     $9.22 -> $5.77 (-37.4%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 884, daily_loss_limit 341, cooldown_after_loss 29, max_open_positions 5

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-11-07 04:00 UTC
================================================================
equity $272.73 (-45.5%) | cash $256.34 | open 1 | max drawdown -50.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 120 | win 26/120 (22%) | avg net -9.9% | realized $-230.17 | expectancy $-1.92/trade
exits: stop 93, trail 27
open:
  P=NIS        cost $13.49  now $16.38 (+21.4%)  held 0.9h
last trades:
  MemeGuys     $14.37 -> $12.60 (-12.3%)  stop  0.2h
  MoonDoge     $14.28 -> $11.33 (-20.6%)  stop  0.7h
  CEO          $14.31 -> $20.27 (+41.7%)  trail  2.5h
  OPCAT        $14.43 -> $15.74 (+9.1%)  trail  0.3h
  qOMPUTE      $14.49 -> $0.00 (-100.0%)  stop  1.3h
  MARS         $14.64 -> $13.17 (-10.1%)  stop  0.5h
  Jordglob     $13.70 -> $11.87 (-13.3%)  stop  0.2h
  Jesus        $13.60 -> $11.36 (-16.5%)  stop  0.5h
signals skipped by the sizer/risk rules: setup_rejected:few_buyers_now 479, daily_loss_limit 295, setup_rejected:dumping_now 198, setup_rejected:sellers_dominate_now 172, setup_rejected:b_bundled 146, setup_rejected:operator_cluster 71, setup_rejected:volume_dried_up 67, setup_rejected:lp_not_locked 63, setup_rejected:clustered_supply 47, setup_rejected:unknown:rugcheck_no_report 37, setup_rejected:top10_concentrated 33, setup_rejected:bundled_buys 24, setup_rejected:b_received 20, cooldown_after_loss 12, setup_rejected:rc_danger:Low Liquidity 11, setup_rejected:rc_danger:Creator history of rugged tokens 7, setup_rejected:unknown:lp_lock 6, setup_rejected:b_fresh 1, max_open_positions 1

================================================================
PAPER BOOK C: copy-trading watched wallets (30s delay, mirror exits)
  pricing: model | start $500.00 on 2026-11-24 09:00 UTC
================================================================
equity $224.08 (-55.2%) | cash $224.08 | open 0 | max drawdown -55.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 65 | win 10/65 (15%) | avg net -24.2% | realized $-275.92 | expectancy $-4.24/trade
exits: mirror_sell 60, stop 4, time 1
  (n=65 < 100: noise, not evidence)
last trades:
  毒うさぎ         $11.46 -> $14.98 (+30.7%)  mirror_sell  0.2h
  SHELDON      $11.63 -> $9.35 (-19.6%)  mirror_sell  0.0h
  MEME         $11.64 -> $10.49 (-9.9%)  mirror_sell  2.0h
  Prian        $11.47 -> $17.90 (+56.1%)  mirror_sell  0.3h
  PQC          $11.79 -> $6.14 (-47.9%)  mirror_sell  0.0h
  VERD         $11.51 -> $9.24 (-19.7%)  mirror_sell  0.0h
  miao         $11.39 -> $10.60 (-6.9%)  mirror_sell  0.0h
  miao         $11.35 -> $8.34 (-26.5%)  mirror_sell  0.2h
signals skipped by the sizer/risk rules: copy:liquidity_too_low 271, daily_loss_limit 62, copy:no_pool 58, copy:no_price_at_delay 31

BOOK C per wallet  (watching 3 wallets, 1998 wallet trades seen)
wallet        label          closed  open  win%  avg net    P&L $
CdF2qk…TyLu   v2-pass             4     0    0%   -21.2%   -17.47
EDBMUo…Zfj7   t2-GTAVI/XV-a       6     0   17%   -42.4%   -61.84
HSq83t…YPbW   v2-near-hold4      55     0   16%   -22.4%  -196.62
Drop wallets with negative expectancy after ~20 copied trades each.

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
