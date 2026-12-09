# TrenchLab report

Updated: 2026-12-09 19:02 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           31334
passed SCOUT         66
  killed by SCORE    4
  killed by AUDIT    35
FINAL PASS           27

top kill reasons at first sighting (a pool can have several):
  too_young                    30676
  few_unique_buyers            29501
  liquidity_low                29284
  volume_below_liquidity       22166
  sells_dominate                9178
  wash_churn                    7500
  overheated                    2973
  missing                        651
  too_old                        484
  copy_trade                      28

OUTCOMES (median price change from first sighting / first pass; 1792 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   27    +0.1%    -8.5%   -22.5%   -99.4%    67%
SCOUT PASS, killed later     39   +12.8%   +31.5%    +4.0%   -94.4%    26%
KILLED (tracked)           3655    +4.2%    -0.2%   -35.4%    +7.4%    24%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     128    -99.5%       -      22%
wash_churn                     41     +1.0%       -      17%
copy_trade                     28    -38.2%    -45.9%     0%
too_old                        12     -2.3%     +4.8%     8%
liquidity_low                  11    -47.6%       -      55%
overheated                      6    -50.0%       -      17%
volume_below_liquidity          5    +12.5%       -      80%
sells_dominate                  1    +37.6%       -     100%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        27     +3.6%    -83.5%    22%
70-79      25    -12.8%    -99.4%    48%
60-69      11    -23.1%    -99.7%    64%
<60         3    +38.4%    -94.4%   100%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      272    +13.6%     -2.4%    -66.2%    25%
<15%      200    +26.2%     +2.9%     +6.1%    16%
15-30%      3     -0.2%     -0.0%     +1.5%    33%
30%+       24     +0.0%     -0.2%       -      17%
bundled     n   +1h med   +4h med  +24h med   rug%
none      264     +1.3%     -0.2%     -5.2%    24%
<20%      214    +29.4%    -24.7%    -94.0%    17%
20%+       21    +21.2%    -99.0%       -      24%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      491    +21.2%     -0.2%     -5.6%    21%
20-40%      5    -99.6%    -99.6%       -      80%
40%+        3    +39.6%       -         -       0%
tokens analysed: 476 | helius credits today: 6549/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   27    19%    -12.3%   -12.0%   -66.8%
   -6%     20%   27    19%    -15.3%   -12.0%   -85.4%
   -6%     30%   27    19%    -15.1%   -12.0%   -85.4%
  -10%     12%   27    22%    -16.0%   -14.6%   -66.8%
  -10%     20%   27    26%    -19.3%   -16.2%   -85.4%
  -10%     30%   27    19%    -20.6%   -16.9%   -85.4%
  -15%     12%   27    33%    -14.6%   -18.8%   -66.8%
  -15%     20%   27    37%    -17.9%   -20.0%   -85.4%
  -15%     30%   27    30%    -19.9%   -20.7%   -85.4%
  -25%     12%   27    37%     -5.1%    -9.7%   -66.8%
  -25%     20%   27    41%     -8.8%   -28.7%   -85.4%
  -25%     30%   27    37%    -10.2%   -30.0%   -85.4%
  best so far: stop -25%, trail from +12% -> avg -5.1% per trade over n=27
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C
started                  12-05 12:40   12-05 12:40   12-05 12:40
equity                       $423.93       $454.01       $418.25
return                        -15.2%         -9.2%        -16.3%
closed trades                     21            20            29
win rate                         19%           20%           21%
avg net / trade               -15.5%         -9.4%        -12.1%
expectancy $/trade            $-3.62        $-2.27        $-2.82
max drawdown                  -15.9%         -9.6%        -16.3%
open now                           0             1             0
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
signals skipped by the sizer/risk rules: already_traded_token 120, daily_loss_limit 39, cooldown_after_loss 4, max_open_positions 1

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $454.01 (-9.2%) | cash $431.97 | open 1 | max drawdown -9.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 20 | win 4/20 (20%) | avg net -9.4% | realized $-45.30 | expectancy $-2.27/trade
exits: stop 16, trail 4
  (n=20 < 100: noise, not evidence)
open:
  UEI          cost $22.73  now $22.04 (-3.0%)  held 0.2h
last trades:
  BTC          $23.93 -> $19.75 (-17.5%)  stop  0.2h
  SOLCAT       $23.72 -> $20.78 (-12.4%)  stop  0.8h
  BitJesus     $23.57 -> $18.99 (-19.4%)  stop  0.2h
  MIM          $23.24 -> $19.94 (-14.2%)  stop  0.2h
  GRINDOOR     $23.34 -> $25.86 (+10.8%)  trail  1.7h
  Flokimas     $23.30 -> $20.45 (-12.2%)  stop  0.3h
  URANUS       $23.16 -> $20.04 (-13.5%)  stop  0.8h
  BITCAT       $23.00 -> $17.62 (-23.4%)  stop  0.7h
signals skipped by the sizer/risk rules: setup_rejected:few_buyers_now 61, setup_rejected:dumping_now 16, setup_rejected:top10_concentrated 15, setup_rejected:volume_dried_up 10, cooldown_after_loss 9, setup_rejected:lp_not_locked 8, setup_rejected:sellers_dominate_now 7, setup_rejected:b_bundled 2, max_open_positions 2

================================================================
PAPER BOOK C: copy-trading watched wallets (30s delay, mirror exits)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $418.25 (-16.3%) | cash $418.25 | open 0 | max drawdown -16.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 29 | win 6/29 (21%) | avg net -12.1% | realized $-81.75 | expectancy $-2.82/trade
exits: mirror_sell 29
  (n=29 < 100: noise, not evidence)
last trades:
  Tamtry       $22.39 -> $28.20 (+26.0%)  mirror_sell  0.0h
  FREEBTC      $22.68 -> $12.94 (-43.0%)  mirror_sell  0.0h
  TWO          $22.19 -> $16.98 (-23.5%)  mirror_sell  0.0h
  CLAV         $21.93 -> $20.38 (-7.1%)  mirror_sell  1.0h
  FOG          $21.86 -> $15.74 (-28.0%)  mirror_sell  0.0h
  CIG          $21.55 -> $17.05 (-20.9%)  mirror_sell  0.0h
  BitKing      $21.33 -> $20.58 (-3.5%)  mirror_sell  1.2h
  PLUG         $21.29 -> $13.79 (-35.2%)  mirror_sell  0.0h
signals skipped by the sizer/risk rules: copy:no_price_at_delay 4, copy:no_pool 1, copy:liquidity_too_low 1

BOOK C per wallet  (watching 3 wallets, 115 wallet trades seen)
wallet        label          closed  open  win%  avg net    P&L $
CdF2qk…TyLu   v2-pass             3     0   33%    -7.7%    -6.15
HSq83t…YPbW   v2-near-hold4      26     0   19%   -12.6%   -75.60
Drop wallets with negative expectancy after ~20 copied trades each.

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
