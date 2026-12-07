# TrenchLab report

Updated: 2026-12-07 08:22 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           13570
passed SCOUT         23
  killed by SCORE    2
  killed by AUDIT    10
FINAL PASS           11

top kill reasons at first sighting (a pool can have several):
  too_young                    13164
  few_unique_buyers            12804
  liquidity_low                12557
  volume_below_liquidity        9694
  sells_dominate                4060
  wash_churn                    3320
  overheated                    1299
  missing                        367
  too_old                        328
  copy_trade                      11

OUTCOMES (median price change from first sighting / first pass; 763 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   11    -3.4%    +8.8%   -12.7%   -96.9%    64%
SCOUT PASS, killed later     12   +11.6%   +42.5%   +38.4%      -      17%
KILLED (tracked)           1627    +1.0%    -0.1%    -7.2%    +9.1%    26%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      43    -99.6%       -      26%
wash_churn                     19    -99.9%       -      11%
copy_trade                     11    -38.2%       -       0%
too_old                         8     -2.3%    -31.0%     0%
liquidity_low                   6    -42.6%       -      50%
volume_below_liquidity          1    +12.0%       -     100%
overheated                      1       -         -       0%
sells_dominate                  1       -         -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        11    -18.2%    -93.9%    27%
70-79       6    +17.0%    -94.0%    33%
60-69       4    -66.4%    -99.8%   100%
<60         2    +95.7%       -       0%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      119    +16.0%     -2.3%     -4.7%    22%
<15%       73    +25.5%     +0.9%     +5.1%    21%
30%+        2    +23.8%       -         -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      114     +3.3%     +0.0%     +2.3%    20%
<20%       76    +31.6%    -71.1%    -94.0%    22%
20%+        4    +23.8%    -99.7%       -      25%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      190    +23.3%     -0.6%     +2.2%    19%
20-40%      4    -99.6%    -99.6%       -     100%
tokens analysed: 177 | helius credits today: 2557/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   11    27%    -13.5%    -9.8%   -66.8%
   -6%     20%   11    27%    -21.0%   -12.1%   -85.4%
   -6%     30%   11    27%    -20.2%   -12.1%   -85.4%
  -10%     12%   11    36%    -12.6%    -9.7%   -66.8%
  -10%     20%   11    36%    -21.3%   -14.6%   -85.4%
  -10%     30%   11    27%    -22.0%   -14.6%   -85.4%
  -15%     12%   11    45%    -11.2%    -1.3%   -66.8%
  -15%     20%   11    45%    -19.8%   -18.8%   -85.4%
  -15%     30%   11    36%    -20.9%   -19.1%   -85.4%
  -25%     12%   11    45%    -14.3%    -1.3%   -66.8%
  -25%     20%   11    45%    -24.1%   -29.3%   -85.4%
  -25%     30%   11    36%    -26.3%   -31.4%   -85.4%
  best so far: stop -15%, trail from +12% -> avg -11.2% per trade over n=11
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C
started                  12-05 12:40   12-05 12:40   12-05 12:40
equity                       $446.83       $474.98       $459.44
return                        -10.6%         -5.0%         -8.1%
closed trades                     10             9            12
win rate                         20%           11%           25%
avg net / trade               -22.2%        -11.4%        -13.8%
expectancy $/trade            $-5.32        $-2.78        $-3.38
max drawdown                  -11.3%         -5.4%         -8.1%
open now                           0             1             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $446.83 (-10.6%) | cash $446.83 | open 0 | max drawdown -11.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 10 | win 2/10 (20%) | avg net -22.2% | realized $-53.17 | expectancy $-5.32/trade
exits: stop 8, trail 2
  (n=10 < 100: noise, not evidence)
last trades:
  PMC          $24.92 -> $19.57 (-21.5%)  stop  0.5h
  qrBTC        $24.92 -> $22.33 (-10.4%)  stop  2.7h
  Blip         $24.52 -> $21.41 (-12.7%)  stop  0.2h
  QROLL        $24.36 -> $17.45 (-28.4%)  stop  0.5h
  WBTC         $24.02 -> $13.76 (-42.7%)  stop  0.2h
  BITCOINER    $23.51 -> $19.35 (-17.7%)  stop  0.2h
  SATINU       $23.30 -> $24.10 (+3.4%)  trail  1.3h
  BI           $23.34 -> $3.40 (-85.4%)  stop  0.7h
signals skipped by the sizer/risk rules: already_traded_token 56, daily_loss_limit 6

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $474.98 (-5.0%) | cash $451.23 | open 1 | max drawdown -5.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 9 | win 1/9 (11%) | avg net -11.4% | realized $-25.02 | expectancy $-2.78/trade
exits: stop 8, trail 1
  (n=9 < 100: noise, not evidence)
open:
  MEME         cost $23.75  now $23.75 (+0.0%)  held 0.0h
last trades:
  QAURA        $24.83 -> $22.17 (-10.7%)  stop  0.5h
  P=NIS        $24.70 -> $21.26 (-13.9%)  stop  0.7h
  PMC          $24.52 -> $19.75 (-19.4%)  stop  1.2h
  qrBTC        $24.61 -> $22.05 (-10.4%)  stop  1.5h
  WBTC         $24.16 -> $19.06 (-21.1%)  stop  0.3h
  BI           $23.90 -> $21.27 (-11.0%)  stop  0.5h
  BITCOINER    $23.77 -> $21.37 (-10.1%)  stop  0.3h
  SATINU       $23.77 -> $25.74 (+8.3%)  trail  0.5h
signals skipped by the sizer/risk rules: setup_rejected:dumping_now 10, cooldown_after_loss 9, setup_rejected:sellers_dominate_now 4, setup_rejected:b_bundled 2, max_open_positions 2

================================================================
PAPER BOOK C: copy-trading watched wallets (30s delay, mirror exits)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $459.44 (-8.1%) | cash $459.44 | open 0 | max drawdown -8.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 12 | win 3/12 (25%) | avg net -13.8% | realized $-40.56 | expectancy $-3.38/trade
exits: mirror_sell 12
  (n=12 < 100: noise, not evidence)
last trades:
  CAT          $23.97 -> $22.36 (-6.7%)  mirror_sell  0.0h
  GIFT         $23.89 -> $19.65 (-17.7%)  mirror_sell  0.0h
  ZRADAR       $23.68 -> $32.43 (+36.9%)  mirror_sell  0.2h
  Auralico     $24.12 -> $14.30 (-40.7%)  mirror_sell  0.0h
  Pregnant     $23.63 -> $25.51 (+7.9%)  mirror_sell  0.2h
  PREGNANT     $23.72 -> $15.51 (-34.6%)  mirror_sell  0.2h
  GOD          $23.31 -> $18.49 (-20.7%)  mirror_sell  0.0h
  FOMOMISS     $23.07 -> $21.16 (-8.3%)  mirror_sell  1.0h
signals skipped by the sizer/risk rules: copy:no_price_at_delay 1

BOOK C per wallet  (watching 3 wallets, 55 wallet trades seen)
wallet        label          closed  open  win%  avg net    P&L $
CdF2qk…TyLu   v2-pass             1     0    0%   -35.5%    -8.87
HSq83t…YPbW   v2-near-hold4      11     0   27%   -11.8%   -31.69
Drop wallets with negative expectancy after ~20 copied trades each.

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
