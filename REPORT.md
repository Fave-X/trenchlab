# TrenchLab report

Updated: 2026-12-09 01:52 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           26122
passed SCOUT         54
  killed by SCORE    4
  killed by AUDIT    26
FINAL PASS           24

top kill reasons at first sighting (a pool can have several):
  too_young                    25530
  few_unique_buyers            24599
  liquidity_low                24384
  volume_below_liquidity       18500
  sells_dominate                7675
  wash_churn                    6103
  overheated                    2438
  missing                        564
  too_old                        450
  copy_trade                      25

OUTCOMES (median price change from first sighting / first pass; 1498 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   24    +1.6%   -19.6%   -26.0%   -94.0%    62%
SCOUT PASS, killed later     30   +13.1%   +31.5%    +5.7%   -99.9%    23%
KILLED (tracked)           3055    +2.6%    -0.2%   -21.3%    +7.6%    24%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     100    -99.5%       -      25%
wash_churn                     34    -97.6%       -      15%
copy_trade                     25    -38.2%    -45.9%     0%
too_old                        12     -2.1%     +4.8%     8%
liquidity_low                  10    -52.6%       -      60%
volume_below_liquidity          4    +12.2%       -      75%
overheated                      3   -100.0%       -      33%
sells_dominate                  1    +37.6%       -     100%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        19     +4.0%    -83.5%    26%
70-79      21     -3.1%    -94.0%    38%
60-69      11    -29.7%    -99.6%    64%
<60         3    +38.4%    -99.9%    67%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      229     +9.9%     -2.6%    -44.9%    24%
<15%      153    +27.1%     +1.5%     +5.1%    18%
15-30%      3     -0.2%     -0.0%     +1.5%    33%
30%+       19     +0.0%     -0.2%       -      16%
bundled     n   +1h med   +4h med  +24h med   rug%
none      223     +0.4%     -0.4%     +1.4%    23%
<20%      164    +30.0%    -71.1%    -94.0%    19%
20%+       17    +13.1%    -98.9%       -      24%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      397    +19.2%     -1.0%     +1.1%    21%
20-40%      5    -99.6%    -99.6%       -      80%
40%+        2    +39.6%       -         -       0%
tokens analysed: 381 | helius credits today: 732/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   23    17%    -13.1%   -12.0%   -66.8%
   -6%     20%   23    17%    -16.7%   -12.0%   -85.4%
   -6%     30%   23    17%    -16.3%   -12.0%   -85.4%
  -10%     12%   23    22%    -17.2%   -14.6%   -66.8%
  -10%     20%   23    22%    -21.7%   -16.2%   -85.4%
  -10%     30%   23    17%    -22.0%   -16.2%   -85.4%
  -15%     12%   23    30%    -16.4%   -18.8%   -66.8%
  -15%     20%   23    30%    -21.0%   -22.3%   -85.4%
  -15%     30%   23    26%    -21.5%   -22.3%   -85.4%
  -25%     12%   23    30%    -19.2%   -28.7%   -66.8%
  -25%     20%   23    30%    -24.2%   -30.0%   -85.4%
  -25%     30%   23    26%    -25.3%   -30.3%   -85.4%
  best so far: stop -6%, trail from +12% -> avg -13.1% per trade over n=23
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C
started                  12-05 12:40   12-05 12:40   12-05 12:40
equity                       $426.70       $460.08       $431.00
return                        -14.7%         -8.0%        -13.8%
closed trades                     15            19            26
win rate                         13%           21%           23%
avg net / trade               -20.8%         -8.7%        -11.2%
expectancy $/trade            $-4.87        $-2.10        $-2.65
max drawdown                  -15.6%         -8.4%        -13.8%
open now                           2             0             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $426.70 (-14.7%) | cash $384.15 | open 2 | max drawdown -15.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 15 | win 2/15 (13%) | avg net -20.8% | realized $-73.08 | expectancy $-4.87/trade
exits: stop 13, trail 2
  (n=15 < 100: noise, not evidence)
open:
  bullieve     cost $21.50  now $21.29 (-1.0%)  held 1.5h
  RUMORS       cost $21.27  now $21.27 (+0.0%)  held 0.0h
last trades:
  BITCOINER    $23.51 -> $19.35 (-17.7%)  stop  0.2h
  SATINU       $23.30 -> $24.10 (+3.4%)  trail  1.3h
  BI           $23.34 -> $3.40 (-85.4%)  stop  0.7h
  Squirrel     $22.41 -> $14.28 (-36.3%)  stop  0.8h
  Poppy        $22.34 -> $20.01 (-10.4%)  stop  2.5h
  Flokimas     $21.82 -> $19.56 (-10.4%)  stop  1.0h
  SANTAHAT     $21.84 -> $17.83 (-18.3%)  stop  0.3h
  UEI          $21.50 -> $18.32 (-14.8%)  stop  0.5h
signals skipped by the sizer/risk rules: already_traded_token 75, daily_loss_limit 39, max_open_positions 1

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
signals skipped by the sizer/risk rules: setup_rejected:few_buyers_now 15, setup_rejected:dumping_now 14, setup_rejected:top10_concentrated 13, cooldown_after_loss 9, setup_rejected:volume_dried_up 6, setup_rejected:sellers_dominate_now 6, setup_rejected:lp_not_locked 2, setup_rejected:b_bundled 2, max_open_positions 2

================================================================
PAPER BOOK C: copy-trading watched wallets (30s delay, mirror exits)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $431.00 (-13.8%) | cash $431.00 | open 0 | max drawdown -13.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 26 | win 6/26 (23%) | avg net -11.2% | realized $-69.00 | expectancy $-2.65/trade
exits: mirror_sell 26
  (n=26 < 100: noise, not evidence)
last trades:
  CATMAS       $22.92 -> $20.57 (-10.2%)  mirror_sell  0.7h
  BONSAI       $22.81 -> $17.59 (-22.9%)  mirror_sell  1.3h
  z0           $22.54 -> $19.45 (-13.7%)  mirror_sell  0.2h
  Tamtry       $22.39 -> $28.20 (+26.0%)  mirror_sell  0.0h
  FREEBTC      $22.68 -> $12.94 (-43.0%)  mirror_sell  0.0h
  TWO          $22.19 -> $16.98 (-23.5%)  mirror_sell  0.0h
  CLAV         $21.93 -> $20.38 (-7.1%)  mirror_sell  1.0h
  FOG          $21.86 -> $15.74 (-28.0%)  mirror_sell  0.0h
signals skipped by the sizer/risk rules: copy:no_price_at_delay 3, copy:no_pool 1, copy:liquidity_too_low 1

BOOK C per wallet  (watching 3 wallets, 107 wallet trades seen)
wallet        label          closed  open  win%  avg net    P&L $
CdF2qk…TyLu   v2-pass             3     0   33%    -7.7%    -6.15
HSq83t…YPbW   v2-near-hold4      23     0   22%   -11.6%   -62.85
Drop wallets with negative expectancy after ~20 copied trades each.

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
