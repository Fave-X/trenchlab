# TrenchLab report

Updated: 2026-12-09 06:02 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           27409
passed SCOUT         60
  killed by SCORE    4
  killed by AUDIT    31
FINAL PASS           25

top kill reasons at first sighting (a pool can have several):
  too_young                    26799
  few_unique_buyers            25788
  liquidity_low                25595
  volume_below_liquidity       19380
  sells_dominate                8027
  wash_churn                    6500
  overheated                    2592
  missing                        576
  too_old                        461
  copy_trade                      26

OUTCOMES (median price change from first sighting / first pass; 1558 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   25    +1.6%    -9.2%   -22.3%   -99.4%    64%
SCOUT PASS, killed later     35   +13.9%   +31.5%    +5.7%   -99.9%    26%
KILLED (tracked)           3216    +3.2%    -0.2%   -22.8%    +7.5%    23%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     106    -99.5%       -      24%
wash_churn                     34    -48.3%       -      15%
copy_trade                     26    -38.2%    -45.9%     0%
too_old                        12     -2.3%     +4.8%     8%
liquidity_low                  10    -47.6%       -      60%
volume_below_liquidity          5    +12.2%       -      60%
overheated                      4   -100.0%       -      25%
sells_dominate                  1    +37.6%       -     100%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        24     +4.0%    -83.5%    25%
70-79      24     -2.1%    -96.7%    42%
60-69       9    -29.7%    -99.7%    78%
<60         3    +38.4%    -99.9%    67%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      242    +10.7%     -2.5%    -65.5%    24%
<15%      165    +27.1%     +2.4%     +5.1%    17%
15-30%      3     -0.2%     -0.0%     +1.5%    33%
30%+       21     +0.0%     -0.5%       -      14%
bundled     n   +1h med   +4h med  +24h med   rug%
none      237     +0.7%     -0.4%     -2.0%    23%
<20%      177    +30.0%    -69.1%    -94.0%    18%
20%+       17    +13.1%    -99.0%       -      24%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      423    +20.4%     -0.7%     -4.7%    20%
20-40%      5    -99.6%    -99.6%       -      80%
40%+        3    +39.6%       -         -       0%
tokens analysed: 408 | helius credits today: 2311/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   25    20%    -12.1%   -11.6%   -66.8%
   -6%     20%   25    20%    -15.4%   -12.0%   -85.4%
   -6%     30%   25    20%    -15.2%   -12.0%   -85.4%
  -10%     12%   25    24%    -15.9%   -14.6%   -66.8%
  -10%     20%   25    28%    -19.5%   -15.9%   -85.4%
  -10%     30%   25    20%    -20.9%   -16.2%   -85.4%
  -15%     12%   25    32%    -15.5%   -18.8%   -66.8%
  -15%     20%   25    36%    -19.1%   -20.4%   -85.4%
  -15%     30%   25    28%    -21.2%   -22.3%   -85.4%
  -25%     12%   25    36%    -16.1%    -9.7%   -66.8%
  -25%     20%   25    40%    -20.2%   -29.3%   -85.4%
  -25%     30%   25    36%    -21.7%   -30.3%   -85.4%
  best so far: stop -6%, trail from +12% -> avg -12.1% per trade over n=25
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C
started                  12-05 12:40   12-05 12:40   12-05 12:40
equity                       $429.82       $464.61       $426.50
return                        -14.0%         -7.1%        -14.7%
closed trades                     19            19            27
win rate                         21%           21%           22%
avg net / trade               -15.7%         -8.7%        -11.5%
expectancy $/trade            $-3.69        $-2.10        $-2.72
max drawdown                  -15.7%         -8.7%        -14.7%
open now                           0             1             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $429.82 (-14.0%) | cash $429.82 | open 0 | max drawdown -15.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 19 | win 4/19 (21%) | avg net -15.7% | realized $-70.18 | expectancy $-3.69/trade
exits: stop 15, trail 4
  (n=19 < 100: noise, not evidence)
last trades:
  Poppy        $22.34 -> $20.01 (-10.4%)  stop  2.5h
  Flokimas     $21.82 -> $19.56 (-10.4%)  stop  1.0h
  SANTAHAT     $21.84 -> $17.83 (-18.3%)  stop  0.3h
  UEI          $21.50 -> $18.32 (-14.8%)  stop  0.5h
  bullieve     $21.50 -> $19.32 (-10.1%)  stop  1.7h
  AMEP         $21.43 -> $25.26 (+17.9%)  trail  0.7h
  RUMORS       $21.27 -> $17.78 (-16.4%)  stop  1.8h
  BITCAT       $21.25 -> $25.99 (+22.3%)  trail  0.3h
signals skipped by the sizer/risk rules: already_traded_token 102, daily_loss_limit 39, cooldown_after_loss 4, max_open_positions 1

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $464.61 (-7.1%) | cash $437.08 | open 1 | max drawdown -8.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 19 | win 4/19 (21%) | avg net -8.7% | realized $-39.92 | expectancy $-2.10/trade
exits: stop 15, trail 4
  (n=19 < 100: noise, not evidence)
open:
  BITCAT       cost $23.00  now $27.53 (+19.7%)  held 0.4h
last trades:
  SANTAHAT     $24.23 -> $18.10 (-25.3%)  stop  0.3h
  BTC          $23.93 -> $19.75 (-17.5%)  stop  0.2h
  SOLCAT       $23.72 -> $20.78 (-12.4%)  stop  0.8h
  BitJesus     $23.57 -> $18.99 (-19.4%)  stop  0.2h
  MIM          $23.24 -> $19.94 (-14.2%)  stop  0.2h
  GRINDOOR     $23.34 -> $25.86 (+10.8%)  trail  1.7h
  Flokimas     $23.30 -> $20.45 (-12.2%)  stop  0.3h
  URANUS       $23.16 -> $20.04 (-13.5%)  stop  0.8h
signals skipped by the sizer/risk rules: setup_rejected:few_buyers_now 25, setup_rejected:top10_concentrated 15, setup_rejected:dumping_now 14, cooldown_after_loss 9, setup_rejected:sellers_dominate_now 7, setup_rejected:volume_dried_up 6, setup_rejected:lp_not_locked 6, setup_rejected:b_bundled 2, max_open_positions 2

================================================================
PAPER BOOK C: copy-trading watched wallets (30s delay, mirror exits)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $426.50 (-14.7%) | cash $426.50 | open 0 | max drawdown -14.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 27 | win 6/27 (22%) | avg net -11.5% | realized $-73.50 | expectancy $-2.72/trade
exits: mirror_sell 27
  (n=27 < 100: noise, not evidence)
last trades:
  BONSAI       $22.81 -> $17.59 (-22.9%)  mirror_sell  1.3h
  z0           $22.54 -> $19.45 (-13.7%)  mirror_sell  0.2h
  Tamtry       $22.39 -> $28.20 (+26.0%)  mirror_sell  0.0h
  FREEBTC      $22.68 -> $12.94 (-43.0%)  mirror_sell  0.0h
  TWO          $22.19 -> $16.98 (-23.5%)  mirror_sell  0.0h
  CLAV         $21.93 -> $20.38 (-7.1%)  mirror_sell  1.0h
  FOG          $21.86 -> $15.74 (-28.0%)  mirror_sell  0.0h
  CIG          $21.55 -> $17.05 (-20.9%)  mirror_sell  0.0h
signals skipped by the sizer/risk rules: copy:no_price_at_delay 3, copy:no_pool 1, copy:liquidity_too_low 1

BOOK C per wallet  (watching 3 wallets, 109 wallet trades seen)
wallet        label          closed  open  win%  avg net    P&L $
CdF2qk…TyLu   v2-pass             3     0   33%    -7.7%    -6.15
HSq83t…YPbW   v2-near-hold4      24     0   21%   -12.0%   -67.35
Drop wallets with negative expectancy after ~20 copied trades each.

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
