# TrenchLab report

Updated: 2026-12-09 00:32 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           25672
passed SCOUT         52
  killed by SCORE    4
  killed by AUDIT    26
FINAL PASS           22

top kill reasons at first sighting (a pool can have several):
  too_young                    25083
  few_unique_buyers            24174
  liquidity_low                23955
  volume_below_liquidity       18181
  sells_dominate                7542
  wash_churn                    5996
  overheated                    2395
  missing                        563
  too_old                        449
  copy_trade                      24

OUTCOMES (median price change from first sighting / first pass; 1483 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   22    -1.6%   -21.0%   -26.0%   -94.0%    68%
SCOUT PASS, killed later     30   +13.1%   +31.5%    +4.0%   -99.9%    23%
KILLED (tracked)           3003    +2.8%    -0.2%   -16.5%    +7.7%    24%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      95    -99.6%       -      24%
wash_churn                     33    -49.1%       -      15%
copy_trade                     24    -38.2%    -45.9%     0%
too_old                        12     -2.1%     +4.8%     8%
liquidity_low                  10    -52.6%       -      60%
volume_below_liquidity          4    +12.2%       -      75%
overheated                      3   -100.0%       -      33%
sells_dominate                  1    +37.6%       -     100%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        19     +4.0%    -83.5%    26%
70-79      20    -31.2%    -94.0%    40%
60-69      10    -29.7%    -99.6%    70%
<60         3    +38.4%    -99.9%    67%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      223    +12.1%     -2.6%    -29.8%    24%
<15%      150    +26.5%     +1.5%     +5.1%    18%
15-30%      3     -0.2%     -0.0%     +1.5%    33%
30%+       17     +0.0%     -0.2%       -      12%
bundled     n   +1h med   +4h med  +24h med   rug%
none      217     +0.9%     -0.4%     +1.5%    24%
<20%      161    +29.7%    -71.1%    -94.0%    19%
20%+       15    +22.3%    -98.9%       -      20%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      386    +19.5%     -1.0%     +1.4%    21%
20-40%      5    -99.6%    -99.6%       -      80%
40%+        2    +39.6%       -         -       0%
tokens analysed: 370 | helius credits today: 171/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   21    24%    -12.7%   -11.6%   -66.8%
   -6%     20%   21    24%    -16.6%   -12.0%   -85.4%
   -6%     30%   21    24%    -16.1%   -12.0%   -85.4%
  -10%     12%   21    29%    -17.5%   -14.6%   -66.8%
  -10%     20%   21    29%    -22.0%   -18.8%   -85.4%
  -10%     30%   21    24%    -22.4%   -18.8%   -85.4%
  -15%     12%   21    38%    -16.5%   -18.8%   -66.8%
  -15%     20%   21    38%    -21.1%   -22.5%   -85.4%
  -15%     30%   21    33%    -21.6%   -22.5%   -85.4%
  -25%     12%   21    38%    -19.0%   -28.7%   -66.8%
  -25%     20%   21    38%    -24.1%   -30.0%   -85.4%
  -25%     30%   21    33%    -25.3%   -30.3%   -85.4%
  best so far: stop -6%, trail from +12% -> avg -12.7% per trade over n=21
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C
started                  12-05 12:40   12-05 12:40   12-05 12:40
equity                       $431.64       $460.08       $437.12
return                        -13.7%         -8.0%        -12.6%
closed trades                     14            19            25
win rate                         14%           21%           24%
avg net / trade               -21.2%         -8.7%        -10.5%
expectancy $/trade            $-4.99        $-2.10        $-2.52
max drawdown                  -14.6%         -8.4%        -12.6%
open now                           2             0             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $431.64 (-13.7%) | cash $387.10 | open 2 | max drawdown -14.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 14 | win 2/14 (14%) | avg net -21.2% | realized $-69.90 | expectancy $-4.99/trade
exits: stop 12, trail 2
  (n=14 < 100: noise, not evidence)
open:
  bullieve     cost $21.50  now $23.04 (+7.2%)  held 0.2h
  UEI          cost $21.50  now $21.50 (+0.0%)  held 0.0h
last trades:
  WBTC         $24.02 -> $13.76 (-42.7%)  stop  0.2h
  BITCOINER    $23.51 -> $19.35 (-17.7%)  stop  0.2h
  SATINU       $23.30 -> $24.10 (+3.4%)  trail  1.3h
  BI           $23.34 -> $3.40 (-85.4%)  stop  0.7h
  Squirrel     $22.41 -> $14.28 (-36.3%)  stop  0.8h
  Poppy        $22.34 -> $20.01 (-10.4%)  stop  2.5h
  Flokimas     $21.82 -> $19.56 (-10.4%)  stop  1.0h
  SANTAHAT     $21.84 -> $17.83 (-18.3%)  stop  0.3h
signals skipped by the sizer/risk rules: already_traded_token 63, daily_loss_limit 39

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $460.08 (-8.0%) | cash $460.08 | open 0 | max drawdown -8.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 19 | win 4/19 (21%) | avg net -8.7% | realized $-39.92 | expectancy $-2.10/trade
exits: stop 15, trail 4
  (n=19 < 100: noise, not evidence)
last trades:
  SANTAHAT     $24.23 -> $18.10 (-25.3%)  stop  0.3h
  BTC          $23.93 -> $19.75 (-17.5%)  stop  0.2h
  SOLCAT       $23.72 -> $20.78 (-12.4%)  stop  0.8h
  BitJesus     $23.57 -> $18.99 (-19.4%)  stop  0.2h
  MIM          $23.24 -> $19.94 (-14.2%)  stop  0.2h
  GRINDOOR     $23.34 -> $25.86 (+10.8%)  trail  1.7h
  Flokimas     $23.30 -> $20.45 (-12.2%)  stop  0.3h
  URANUS       $23.16 -> $20.04 (-13.5%)  stop  0.8h
signals skipped by the sizer/risk rules: setup_rejected:dumping_now 14, setup_rejected:top10_concentrated 13, setup_rejected:few_buyers_now 13, cooldown_after_loss 9, setup_rejected:sellers_dominate_now 6, setup_rejected:volume_dried_up 4, setup_rejected:lp_not_locked 2, setup_rejected:b_bundled 2, max_open_positions 2

================================================================
PAPER BOOK C: copy-trading watched wallets (30s delay, mirror exits)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $437.12 (-12.6%) | cash $437.12 | open 0 | max drawdown -12.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 25 | win 6/25 (24%) | avg net -10.5% | realized $-62.88 | expectancy $-2.52/trade
exits: mirror_sell 25
  (n=25 < 100: noise, not evidence)
last trades:
  Dede         $23.24 -> $16.93 (-27.2%)  mirror_sell  0.0h
  CATMAS       $22.92 -> $20.57 (-10.2%)  mirror_sell  0.7h
  BONSAI       $22.81 -> $17.59 (-22.9%)  mirror_sell  1.3h
  z0           $22.54 -> $19.45 (-13.7%)  mirror_sell  0.2h
  Tamtry       $22.39 -> $28.20 (+26.0%)  mirror_sell  0.0h
  FREEBTC      $22.68 -> $12.94 (-43.0%)  mirror_sell  0.0h
  TWO          $22.19 -> $16.98 (-23.5%)  mirror_sell  0.0h
  CLAV         $21.93 -> $20.38 (-7.1%)  mirror_sell  1.0h
signals skipped by the sizer/risk rules: copy:no_price_at_delay 3, copy:no_pool 1, copy:liquidity_too_low 1

BOOK C per wallet  (watching 3 wallets, 104 wallet trades seen)
wallet        label          closed  open  win%  avg net    P&L $
CdF2qk…TyLu   v2-pass             3     0   33%    -7.7%    -6.15
HSq83t…YPbW   v2-near-hold4      22     0   23%   -10.9%   -56.73
Drop wallets with negative expectancy after ~20 copied trades each.

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
