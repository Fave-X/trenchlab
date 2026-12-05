# TrenchLab report

Updated: 2026-12-05 09:52 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           196131
passed SCOUT         425
  killed by SCORE    52
  killed by AUDIT    150
FINAL PASS           223

top kill reasons at first sighting (a pool can have several):
  too_young                   193653
  few_unique_buyers           184023
  liquidity_low               181081
  volume_below_liquidity      136119
  sells_dominate               53635
  wash_churn                   42523
  overheated                   18229
  missing                       5893
  too_old                       1630
  copy_trade                     105

OUTCOMES (median price change from first sighting / first pass; 11889 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                  223    -4.4%   -12.8%   -39.6%   -82.6%    57%
SCOUT PASS, killed later    202   +10.3%   +18.0%    +0.0%   -52.9%    39%
KILLED (tracked)          25969    +0.6%   -52.9%   -86.2%    -0.4%    26%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     841    -81.9%    -68.9%    19%
copy_trade                    105    -65.1%    -65.0%     8%
wash_churn                     98     -0.5%    -97.5%    23%
too_old                        56     -0.6%     -0.4%    12%
liquidity_low                  43    -74.4%    -72.0%    58%
overheated                     28     -3.6%    -56.0%    32%
volume_below_liquidity          9     -2.8%    +40.3%    33%
sells_dominate                  3    -75.0%       -      67%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+       130    -42.6%    -93.2%    44%
70-79     176    -40.8%    -77.7%    53%
60-69      87    -20.4%    -86.7%    49%
<60        32     +0.6%    -52.9%    41%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none     1677     +1.4%     -7.3%    -53.8%    23%
<15%      605    +12.2%    -11.7%    -57.7%    26%
15-30%     52     -0.1%     -7.9%     +0.4%    46%
30%+       44     -0.5%     -1.1%     +0.5%    39%
bundled     n   +1h med   +4h med  +24h med   rug%
none     1469     +0.7%     -1.8%    -40.0%    22%
<20%      816    +15.7%    -58.5%    -93.0%    23%
20%+       93     +7.9%    -99.0%  +1071.7%    75%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%     2282     +3.1%     -5.0%    -46.6%    23%
20-40%     46     -4.2%    -99.4%    -99.5%    83%
40%+       50    -29.3%    -99.4%  +1071.7%    62%
tokens analysed: 2174 | helius credits today: 2255/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%  223    22%     -9.8%   -14.9%   -99.7%
   -6%     20%  223    24%     -9.8%   -15.1%   -99.7%
   -6%     30%  223    22%    -10.1%   -15.9%   -99.7%
  -10%     12%  223    25%    -10.3%   -17.1%   -99.7%
  -10%     20%  223    27%    -10.4%   -17.7%   -99.7%
  -10%     30%  223    26%    -10.5%   -18.6%   -99.7%
  -15%     12%  223    29%    -10.3%   -19.9%   -99.7%
  -15%     20%  223    32%    -10.3%   -20.7%   -99.7%
  -15%     30%  223    30%    -10.8%   -21.3%   -99.7%
  -25%     12%  223    32%    -12.4%   -21.3%   -99.7%
  -25%     20%  223    37%    -12.9%   -29.6%   -99.7%
  -25%     30%  223    35%    -14.0%   -30.8%   -99.7%
  best so far: stop -6%, trail from +12% -> avg -9.8% per trade over n=223

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C
started                  11-06 08:00   11-07 04:00   11-24 09:00
equity                       $181.59       $268.58       $224.08
return                        -63.7%        -46.3%        -55.2%
closed trades                    164           123            65
win rate                         21%           23%           15%
avg net / trade               -11.9%         -9.8%        -24.2%
expectancy $/trade            $-1.94        $-1.88        $-4.24
max drawdown                  -97.8%        -50.6%        -55.5%
open now                           0             0             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-11-06 08:00 UTC
================================================================
equity $181.59 (-63.7%) | cash $181.59 | open 0 | max drawdown -97.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 164 | win 35/164 (21%) | avg net -11.9% | realized $-318.41 | expectancy $-1.94/trade
exits: stop 123, trail 40, dead_no_route 1
last trades:
  QI           $9.57 -> $8.53 (-10.8%)  stop  0.5h
  Jesus        $9.52 -> $7.90 (-17.0%)  stop  0.2h
  HI           $9.44 -> $6.62 (-29.9%)  stop  0.2h
  Suzy         $9.30 -> $7.77 (-16.4%)  stop  0.7h
  JESUSINU     $9.22 -> $5.77 (-37.4%)  stop  0.2h
  P=NIS        $9.05 -> $7.37 (-18.6%)  stop  0.2h
  bro          $8.96 -> $10.18 (+13.6%)  trail  0.3h
  QAURA        $9.03 -> $10.11 (+11.9%)  trail  0.3h
signals skipped by the sizer/risk rules: already_traded_token 912, daily_loss_limit 341, cooldown_after_loss 32, max_open_positions 5

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-11-07 04:00 UTC
================================================================
equity $268.58 (-46.3%) | cash $268.58 | open 0 | max drawdown -50.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 123 | win 28/123 (23%) | avg net -9.8% | realized $-231.42 | expectancy $-1.88/trade
exits: stop 94, trail 29
last trades:
  OPCAT        $14.43 -> $15.74 (+9.1%)  trail  0.3h
  qOMPUTE      $14.49 -> $0.00 (-100.0%)  stop  1.3h
  MARS         $14.64 -> $13.17 (-10.1%)  stop  0.5h
  Jordglob     $13.70 -> $11.87 (-13.3%)  stop  0.2h
  Jesus        $13.60 -> $11.36 (-16.5%)  stop  0.5h
  P=NIS        $13.49 -> $13.78 (+2.2%)  trail  1.0h
  QAURA        $13.51 -> $14.43 (+6.8%)  trail  1.3h
  QBTC         $13.55 -> $11.08 (-18.2%)  stop  0.5h
signals skipped by the sizer/risk rules: setup_rejected:few_buyers_now 484, daily_loss_limit 295, setup_rejected:dumping_now 201, setup_rejected:sellers_dominate_now 176, setup_rejected:b_bundled 167, setup_rejected:volume_dried_up 76, setup_rejected:operator_cluster 71, setup_rejected:lp_not_locked 63, setup_rejected:clustered_supply 47, setup_rejected:unknown:rugcheck_no_report 37, setup_rejected:top10_concentrated 33, setup_rejected:bundled_buys 24, setup_rejected:b_received 20, cooldown_after_loss 12, setup_rejected:rc_danger:Low Liquidity 11, setup_rejected:rc_danger:Creator history of rugged tokens 7, setup_rejected:unknown:lp_lock 6, setup_rejected:b_fresh 1, max_open_positions 1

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
