# TrenchLab report

Updated: 2026-11-29 23:52 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           175578
passed SCOUT         383
  killed by SCORE    45
  killed by AUDIT    130
FINAL PASS           208

top kill reasons at first sighting (a pool can have several):
  too_young                   173361
  few_unique_buyers           164595
  liquidity_low               162711
  volume_below_liquidity      122575
  sells_dominate               47608
  wash_churn                   37570
  overheated                   16233
  missing                       4580
  too_old                       1495
  copy_trade                      82

OUTCOMES (median price change from first sighting / first pass; 10670 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                  208    -5.2%   -14.9%   -40.8%   -84.3%    59%
SCOUT PASS, killed later    175   +10.1%   +16.6%    -0.5%   -63.7%    40%
KILLED (tracked)          23705    +0.3%   -55.0%   -85.5%    -0.2%    26%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     730    -76.2%    -68.9%    20%
copy_trade                     82    -68.3%    -65.0%     9%
wash_churn                     70     +0.0%    -85.6%    24%
too_old                        53     -0.6%     -0.4%    11%
liquidity_low                  38    -68.7%    -72.0%    55%
overheated                     24     -3.0%    -56.0%    33%
volume_below_liquidity          9     -2.8%    +40.3%    33%
sells_dominate                  3    -75.0%       -      67%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+       116    -43.3%    -93.2%    47%
70-79     158    -43.9%    -77.5%    53%
60-69      80    -29.5%    -92.1%    52%
<60        29     -6.1%    -63.7%    45%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none     1507     +0.9%     -7.2%    -53.8%    24%
<15%      467     +8.3%    -12.1%    -57.7%    29%
15-30%     48     -0.1%     -7.9%     +0.4%    44%
30%+       43     -0.5%     -0.9%     +0.5%    37%
bundled     n   +1h med   +4h med  +24h med   rug%
none     1313     +0.6%     -1.7%    -42.1%    23%
<20%      668     +8.7%    -58.3%    -92.8%    25%
20%+       84     +7.5%    -99.0%  +1071.7%    76%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%     1982     +1.3%     -4.5%    -46.6%    24%
20-40%     42     -3.9%    -99.4%    -99.5%    83%
40%+       41    -56.2%    -99.4%  +1071.7%    59%
tokens analysed: 1875 | helius credits today: 8997/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%  208    23%     -9.6%   -14.9%   -99.7%
   -6%     20%  208    25%     -9.6%   -15.0%   -99.7%
   -6%     30%  208    22%     -9.9%   -15.8%   -99.7%
  -10%     12%  208    26%     -9.7%   -17.3%   -99.7%
  -10%     20%  208    28%     -9.8%   -18.0%   -99.7%
  -10%     30%  208    26%    -10.1%   -18.9%   -99.7%
  -15%     12%  208    29%    -10.0%   -20.1%   -99.7%
  -15%     20%  208    33%     -9.9%   -21.0%   -99.7%
  -15%     30%  208    30%    -10.4%   -21.4%   -99.7%
  -25%     12%  208    33%    -12.2%   -21.3%   -99.7%
  -25%     20%  208    38%    -12.7%   -29.5%   -99.7%
  -25%     30%  208    35%    -13.9%   -30.9%   -99.7%
  best so far: stop -6%, trail from +20% -> avg -9.6% per trade over n=208

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C
started                  11-06 08:00   11-07 04:00   11-24 09:00
equity                       $231.49       $288.55       $325.92
return                        -53.7%        -42.3%        -34.8%
closed trades                    150           115            44
win rate                         22%           22%           16%
avg net / trade                -9.8%         -9.2%        -19.1%
expectancy $/trade            $-1.79        $-1.84        $-3.96
max drawdown                  -57.9%        -49.4%        -35.3%
open now                           0             0             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-11-06 08:00 UTC
================================================================
equity $231.49 (-53.7%) | cash $231.49 | open 0 | max drawdown -57.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 150 | win 33/150 (22%) | avg net -9.8% | realized $-268.51 | expectancy $-1.79/trade
exits: stop 111, trail 38, dead_no_route 1
last trades:
  SPSC         $11.18 -> $8.27 (-26.0%)  stop  0.3h
  WLFI         $11.03 -> $9.02 (-18.3%)  stop  0.7h
  Artcoin      $10.93 -> $25.71 (+135.3%)  trail  1.5h
  CEO          $11.67 -> $10.33 (-11.5%)  stop  1.0h
  nelson       $11.60 -> $16.22 (+39.8%)  trail  1.3h
  KarenBench   $11.84 -> $14.93 (+26.1%)  trail  1.7h
  SIS          $12.00 -> $7.69 (-35.9%)  stop  0.3h
  GROKTIMUS    $11.77 -> $7.77 (-34.0%)  stop  0.2h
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
signals skipped by the sizer/risk rules: setup_rejected:few_buyers_now 462, daily_loss_limit 269, setup_rejected:dumping_now 188, setup_rejected:sellers_dominate_now 151, setup_rejected:b_bundled 124, setup_rejected:operator_cluster 71, setup_rejected:volume_dried_up 62, setup_rejected:lp_not_locked 55, setup_rejected:clustered_supply 47, setup_rejected:unknown:rugcheck_no_report 34, setup_rejected:top10_concentrated 33, setup_rejected:bundled_buys 24, setup_rejected:b_received 20, cooldown_after_loss 12, setup_rejected:rc_danger:Low Liquidity 11, setup_rejected:rc_danger:Creator history of rugged tokens 7, setup_rejected:unknown:lp_lock 6, setup_rejected:b_fresh 1, max_open_positions 1

================================================================
PAPER BOOK C: copy-trading watched wallets (30s delay, mirror exits)
  pricing: model | start $500.00 on 2026-11-24 09:00 UTC
================================================================
equity $325.92 (-34.8%) | cash $325.92 | open 0 | max drawdown -35.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 44 | win 7/44 (16%) | avg net -19.1% | realized $-174.08 | expectancy $-3.96/trade
exits: mirror_sell 41, stop 2, time 1
  (n=44 < 100: noise, not evidence)
last trades:
  丁未           $16.72 -> $13.91 (-16.8%)  mirror_sell  0.0h
  pStocks      $16.57 -> $21.39 (+29.1%)  mirror_sell  0.2h
  santa        $21.75 -> $25.89 (+19.0%)  time  72.0h
  DREAM        $16.86 -> $11.63 (-31.0%)  mirror_sell  0.2h
  QUANT        $16.60 -> $15.54 (-6.4%)  mirror_sell  0.0h
  Levy         $16.54 -> $13.75 (-16.9%)  mirror_sell  0.0h
  GRAVITY      $16.54 -> $16.59 (+0.3%)  mirror_sell  0.1h
  SCRAP        $16.41 -> $14.19 (-13.6%)  mirror_sell  0.0h
signals skipped by the sizer/risk rules: copy:liquidity_too_low 271, copy:no_pool 57, daily_loss_limit 53, copy:no_price_at_delay 31

BOOK C per wallet  (watching 3 wallets, 1915 wallet trades seen)
wallet        label          closed  open  win%  avg net    P&L $
CdF2qk…TyLu   v2-pass             4     0    0%   -21.2%   -17.47
EDBMUo…Zfj7   t2-GTAVI/XV-a       6     0   17%   -42.4%   -61.84
HSq83t…YPbW   v2-near-hold4      34     0   18%   -14.7%   -94.78
Drop wallets with negative expectancy after ~20 copied trades each.

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
