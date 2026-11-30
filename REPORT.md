# TrenchLab report

Updated: 2026-11-30 03:56 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           176720
passed SCOUT         386
  killed by SCORE    46
  killed by AUDIT    132
FINAL PASS           208

top kill reasons at first sighting (a pool can have several):
  too_young                   174492
  few_unique_buyers           165680
  liquidity_low               163764
  volume_below_liquidity      123362
  sells_dominate               47951
  wash_churn                   37826
  overheated                   16338
  missing                       4611
  too_old                       1500
  copy_trade                      82

OUTCOMES (median price change from first sighting / first pass; 10753 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                  208    -5.2%   -14.9%   -40.4%   -83.3%    60%
SCOUT PASS, killed later    178    +9.9%   +16.6%    +0.0%   -63.7%    44%
KILLED (tracked)          23831    +0.4%   -55.0%   -85.4%    -0.2%    26%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     737    -75.6%    -68.9%    22%
copy_trade                     82    -68.3%    -65.0%    10%
wash_churn                     70     -0.5%    -85.6%    24%
too_old                        53     -0.6%     -0.4%    11%
liquidity_low                  39    -68.7%    -72.0%    56%
overheated                     24     -3.0%    -56.0%    33%
volume_below_liquidity          9     -2.8%    +40.3%    33%
sells_dominate                  3    -75.0%       -      67%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+       116    -43.3%    -93.2%    48%
70-79     161    -42.3%    -77.5%    57%
60-69      80    -28.3%    -89.4%    54%
<60        29     -6.1%    -63.7%    45%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none     1514     +1.0%     -6.9%    -53.4%    25%
<15%      475     +8.5%    -11.2%    -57.7%    33%
15-30%     49     -0.1%     -2.9%     +0.4%    47%
30%+       43     -0.5%     -0.9%     +0.5%    37%
bundled     n   +1h med   +4h med  +24h med   rug%
none     1320     +0.6%     -1.6%    -40.8%    24%
<20%      677     +9.4%    -58.3%    -92.9%    28%
20%+       84     +7.5%    -99.0%  +1071.7%    79%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%     1995     +1.4%     -4.4%    -46.0%    26%
20-40%     43     -1.5%    -99.4%    -99.5%    84%
40%+       43    -56.2%    -98.6%  +1071.7%    60%
tokens analysed: 1891 | helius credits today: 1099/25000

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
equity                       $231.49       $288.55       $318.46
return                        -53.7%        -42.3%        -36.3%
closed trades                    150           115            45
win rate                         22%           22%           16%
avg net / trade                -9.8%         -9.2%        -19.7%
expectancy $/trade            $-1.79        $-1.84        $-4.03
max drawdown                  -57.9%        -49.4%        -36.8%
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
signals skipped by the sizer/risk rules: setup_rejected:few_buyers_now 462, daily_loss_limit 269, setup_rejected:dumping_now 188, setup_rejected:sellers_dominate_now 151, setup_rejected:b_bundled 124, setup_rejected:operator_cluster 71, setup_rejected:volume_dried_up 62, setup_rejected:lp_not_locked 55, setup_rejected:clustered_supply 47, setup_rejected:unknown:rugcheck_no_report 37, setup_rejected:top10_concentrated 33, setup_rejected:bundled_buys 24, setup_rejected:b_received 20, cooldown_after_loss 12, setup_rejected:rc_danger:Low Liquidity 11, setup_rejected:rc_danger:Creator history of rugged tokens 7, setup_rejected:unknown:lp_lock 6, setup_rejected:b_fresh 1, max_open_positions 1

================================================================
PAPER BOOK C: copy-trading watched wallets (30s delay, mirror exits)
  pricing: model | start $500.00 on 2026-11-24 09:00 UTC
================================================================
equity $318.46 (-36.3%) | cash $318.46 | open 0 | max drawdown -36.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 45 | win 7/45 (16%) | avg net -19.7% | realized $-181.54 | expectancy $-4.03/trade
exits: mirror_sell 42, stop 2, time 1
  (n=45 < 100: noise, not evidence)
last trades:
  pStocks      $16.57 -> $21.39 (+29.1%)  mirror_sell  0.2h
  santa        $21.75 -> $25.89 (+19.0%)  time  72.0h
  DREAM        $16.86 -> $11.63 (-31.0%)  mirror_sell  0.2h
  QUANT        $16.60 -> $15.54 (-6.4%)  mirror_sell  0.0h
  Levy         $16.54 -> $13.75 (-16.9%)  mirror_sell  0.0h
  GRAVITY      $16.54 -> $16.59 (+0.3%)  mirror_sell  0.1h
  SCRAP        $16.41 -> $14.19 (-13.6%)  mirror_sell  0.0h
  dawg         $16.30 -> $8.84 (-45.8%)  mirror_sell  0.0h
signals skipped by the sizer/risk rules: copy:liquidity_too_low 271, copy:no_pool 57, daily_loss_limit 53, copy:no_price_at_delay 31

BOOK C per wallet  (watching 3 wallets, 1917 wallet trades seen)
wallet        label          closed  open  win%  avg net    P&L $
CdF2qk…TyLu   v2-pass             4     0    0%   -21.2%   -17.47
EDBMUo…Zfj7   t2-GTAVI/XV-a       6     0   17%   -42.4%   -61.84
HSq83t…YPbW   v2-near-hold4      35     0   17%   -15.6%  -102.24
Drop wallets with negative expectancy after ~20 copied trades each.

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
