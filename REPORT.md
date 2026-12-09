# TrenchLab report

Updated: 2026-12-09 14:51 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           30094
passed SCOUT         65
  killed by SCORE    4
  killed by AUDIT    34
FINAL PASS           27

top kill reasons at first sighting (a pool can have several):
  too_young                    29465
  few_unique_buyers            28333
  liquidity_low                28096
  volume_below_liquidity       21274
  sells_dominate                8801
  wash_churn                    7227
  overheated                    2863
  missing                        639
  too_old                        469
  copy_trade                      27

OUTCOMES (median price change from first sighting / first pass; 1744 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   27    +0.9%    -8.9%   -22.5%   -99.4%    63%
SCOUT PASS, killed later     38   +13.1%   +32.5%    +4.0%   -99.9%    24%
KILLED (tracked)           3520    +4.2%    -0.2%   -28.2%    +7.4%    23%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     125    -99.3%       -      20%
wash_churn                     38     +1.0%       -      16%
copy_trade                     27    -38.2%    -45.9%     0%
too_old                        12     -2.3%     +4.8%     8%
liquidity_low                  10    -47.6%       -      60%
volume_below_liquidity          5    +12.5%       -      80%
overheated                      4    -50.0%       -      25%
sells_dominate                  1    +37.6%       -     100%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        26     +3.6%    -83.5%    23%
70-79      25    -12.8%    -99.4%    44%
60-69      11    -29.7%    -99.7%    64%
<60         3    +38.4%    -99.9%    67%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      262    +13.6%     -2.6%    -65.5%    24%
<15%      193    +26.2%     +2.9%     +5.1%    16%
15-30%      3     -0.2%     -0.0%     +1.5%    33%
30%+       24     +0.0%     -0.2%       -      12%
bundled     n   +1h med   +4h med  +24h med   rug%
none      254     +1.0%     -0.4%     -5.2%    24%
<20%      206    +29.4%    -41.4%    -94.0%    16%
20%+       22    +15.3%    -99.0%       -      18%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      474    +21.3%     -0.4%     -5.6%    20%
20-40%      5    -99.6%    -99.6%       -      80%
40%+        3    +39.6%       -         -       0%
tokens analysed: 459 | helius credits today: 5512/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   27    19%    -12.3%   -12.0%   -66.8%
   -6%     20%   27    19%    -15.3%   -12.0%   -85.4%
   -6%     30%   27    19%    -15.1%   -12.0%   -85.4%
  -10%     12%   27    22%    -16.0%   -14.6%   -66.8%
  -10%     20%   27    26%    -19.3%   -16.2%   -85.4%
  -10%     30%   27    19%    -20.6%   -16.9%   -85.4%
  -15%     12%   27    30%    -15.7%   -18.8%   -66.8%
  -15%     20%   27    33%    -19.0%   -20.0%   -85.4%
  -15%     30%   27    26%    -20.9%   -20.7%   -85.4%
  -25%     12%   27    33%     -6.1%   -16.9%   -66.8%
  -25%     20%   27    37%     -9.8%   -28.7%   -85.4%
  -25%     30%   27    33%    -11.3%   -30.0%   -85.4%
  best so far: stop -25%, trail from +12% -> avg -6.1% per trade over n=27
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C
started                  12-05 12:40   12-05 12:40   12-05 12:40
equity                       $423.93       $454.70       $425.85
return                        -15.2%         -9.1%        -14.8%
closed trades                     21            20            27
win rate                         19%           20%           22%
avg net / trade               -15.5%         -9.4%        -11.5%
expectancy $/trade            $-3.62        $-2.27        $-2.72
max drawdown                  -15.9%         -9.4%        -14.8%
open now                           0             0             1
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $423.93 (-15.2%) | cash $423.93 | open 0 | max drawdown -15.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 21 | win 4/21 (19%) | avg net -15.5% | realized $-76.07 | expectancy $-3.62/trade
exits: stop 17, trail 4
  (n=21 < 100: noise, not evidence)
last trades:
  SANTAHAT     $21.84 -> $17.83 (-18.3%)  stop  0.3h
  UEI          $21.50 -> $18.32 (-14.8%)  stop  0.5h
  bullieve     $21.50 -> $19.32 (-10.1%)  stop  1.7h
  AMEP         $21.43 -> $25.26 (+17.9%)  trail  0.7h
  RUMORS       $21.27 -> $17.78 (-16.4%)  stop  1.8h
  BITCAT       $21.25 -> $25.99 (+22.3%)  trail  0.3h
  LDR          $21.49 -> $19.00 (-11.6%)  stop  0.2h
  TWO          $21.37 -> $17.97 (-15.9%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 116, daily_loss_limit 39, cooldown_after_loss 4, max_open_positions 1

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $454.70 (-9.1%) | cash $454.70 | open 0 | max drawdown -9.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 20 | win 4/20 (20%) | avg net -9.4% | realized $-45.30 | expectancy $-2.27/trade
exits: stop 16, trail 4
  (n=20 < 100: noise, not evidence)
last trades:
  BTC          $23.93 -> $19.75 (-17.5%)  stop  0.2h
  SOLCAT       $23.72 -> $20.78 (-12.4%)  stop  0.8h
  BitJesus     $23.57 -> $18.99 (-19.4%)  stop  0.2h
  MIM          $23.24 -> $19.94 (-14.2%)  stop  0.2h
  GRINDOOR     $23.34 -> $25.86 (+10.8%)  trail  1.7h
  Flokimas     $23.30 -> $20.45 (-12.2%)  stop  0.3h
  URANUS       $23.16 -> $20.04 (-13.5%)  stop  0.8h
  BITCAT       $23.00 -> $17.62 (-23.4%)  stop  0.7h
signals skipped by the sizer/risk rules: setup_rejected:few_buyers_now 52, setup_rejected:dumping_now 16, setup_rejected:top10_concentrated 15, setup_rejected:volume_dried_up 10, cooldown_after_loss 9, setup_rejected:sellers_dominate_now 7, setup_rejected:lp_not_locked 7, setup_rejected:b_bundled 2, max_open_positions 2

================================================================
PAPER BOOK C: copy-trading watched wallets (30s delay, mirror exits)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $425.85 (-14.8%) | cash $405.17 | open 1 | max drawdown -14.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 27 | win 6/27 (22%) | avg net -11.5% | realized $-73.50 | expectancy $-2.72/trade
exits: mirror_sell 27
  (n=27 < 100: noise, not evidence)
open:
  BitKing      cost $21.33  now $20.68 (-3.1%)  held 0.7h
last trades:
  BONSAI       $22.81 -> $17.59 (-22.9%)  mirror_sell  1.3h
  z0           $22.54 -> $19.45 (-13.7%)  mirror_sell  0.2h
  Tamtry       $22.39 -> $28.20 (+26.0%)  mirror_sell  0.0h
  FREEBTC      $22.68 -> $12.94 (-43.0%)  mirror_sell  0.0h
  TWO          $22.19 -> $16.98 (-23.5%)  mirror_sell  0.0h
  CLAV         $21.93 -> $20.38 (-7.1%)  mirror_sell  1.0h
  FOG          $21.86 -> $15.74 (-28.0%)  mirror_sell  0.0h
  CIG          $21.55 -> $17.05 (-20.9%)  mirror_sell  0.0h
signals skipped by the sizer/risk rules: copy:no_price_at_delay 4, copy:no_pool 1, copy:liquidity_too_low 1

BOOK C per wallet  (watching 3 wallets, 112 wallet trades seen)
wallet        label          closed  open  win%  avg net    P&L $
CdF2qk…TyLu   v2-pass             3     0   33%    -7.7%    -6.15
HSq83t…YPbW   v2-near-hold4      24     1   21%   -12.0%   -67.35
Drop wallets with negative expectancy after ~20 copied trades each.

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
