# TrenchLab report

Updated: 2026-12-07 21:12 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           17370
passed SCOUT         28
  killed by SCORE    2
  killed by AUDIT    13
FINAL PASS           13

top kill reasons at first sighting (a pool can have several):
  too_young                    16899
  few_unique_buyers            16390
  liquidity_low                16145
  volume_below_liquidity       12406
  sells_dominate                5194
  wash_churn                    4115
  overheated                    1634
  missing                        443
  too_old                        368
  copy_trade                      14

OUTCOMES (median price change from first sighting / first pass; 1021 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   13    -6.0%    +2.3%   -12.7%   -96.7%    62%
SCOUT PASS, killed later     15   +10.1%   +31.5%   +38.4%      -      20%
KILLED (tracked)           2061    +1.3%    -0.2%   -13.0%    +8.3%    26%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      51    -99.5%       -      29%
wash_churn                     25    -99.9%       -       8%
copy_trade                     14    -38.2%    -45.9%     0%
too_old                        10     -2.3%    -31.0%     0%
liquidity_low                   7     -6.0%       -      71%
volume_below_liquidity          3    +12.0%       -      67%
overheated                      1       -         -       0%
sells_dominate                  1    +37.6%       -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        12     +2.4%    +33.3%    33%
70-79       9     +0.0%    -96.7%    33%
60-69       5    -66.4%    -99.8%    80%
<60         2    +95.7%       -       0%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      155    +14.8%     -2.4%     +1.4%    23%
<15%       86    +25.5%     +0.9%     +5.1%    20%
30%+        6     -0.3%     -0.4%       -      17%
bundled     n   +1h med   +4h med  +24h med   rug%
none      149     +1.2%     -0.3%     +2.3%    21%
<20%       92    +30.6%    -71.4%    -94.0%    22%
20%+        6    -37.4%    -99.2%       -      33%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      243    +20.0%     -1.0%     +2.3%    20%
20-40%      4    -99.6%    -99.6%       -     100%
tokens analysed: 229 | helius credits today: 6136/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   13    23%    -13.6%   -12.0%   -66.8%
   -6%     20%   13    23%    -19.9%   -12.1%   -85.4%
   -6%     30%   13    23%    -19.2%   -12.1%   -85.4%
  -10%     12%   13    31%    -12.9%   -12.0%   -66.8%
  -10%     20%   13    31%    -20.2%   -14.6%   -85.4%
  -10%     30%   13    23%    -20.8%   -14.6%   -85.4%
  -15%     12%   13    38%    -13.5%    -9.7%   -66.8%
  -15%     20%   13    38%    -20.8%   -18.8%   -85.4%
  -15%     30%   13    31%    -21.8%   -19.1%   -85.4%
  -25%     12%   13    38%    -16.2%    -9.7%   -66.8%
  -25%     20%   13    38%    -24.4%   -29.3%   -85.4%
  -25%     30%   13    31%    -26.3%   -31.4%   -85.4%
  best so far: stop -10%, trail from +12% -> avg -12.9% per trade over n=13
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C
started                  12-05 12:40   12-05 12:40   12-05 12:40
equity                       $446.83       $478.53       $441.69
return                        -10.6%         -4.3%        -11.7%
closed trades                     10            12            15
win rate                         20%           25%           20%
avg net / trade               -22.2%         -7.2%        -16.3%
expectancy $/trade            $-5.32        $-1.79        $-3.89
max drawdown                  -11.3%         -5.4%        -11.7%
open now                           0             0             0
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
signals skipped by the sizer/risk rules: already_traded_token 58, daily_loss_limit 21

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $478.53 (-4.3%) | cash $478.53 | open 0 | max drawdown -5.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 12 | win 3/12 (25%) | avg net -7.2% | realized $-21.47 | expectancy $-1.79/trade
exits: stop 9, trail 3
  (n=12 < 100: noise, not evidence)
last trades:
  qrBTC        $24.61 -> $22.05 (-10.4%)  stop  1.5h
  WBTC         $24.16 -> $19.06 (-21.1%)  stop  0.3h
  BI           $23.90 -> $21.27 (-11.0%)  stop  0.5h
  BITCOINER    $23.77 -> $21.37 (-10.1%)  stop  0.3h
  SATINU       $23.77 -> $25.74 (+8.3%)  trail  0.5h
  MEME         $23.75 -> $32.44 (+36.6%)  trail  1.2h
  Poppy        $24.18 -> $25.18 (+4.1%)  trail  0.5h
  SANTAHAT     $24.23 -> $18.10 (-25.3%)  stop  0.3h
signals skipped by the sizer/risk rules: setup_rejected:few_buyers_now 12, setup_rejected:dumping_now 12, cooldown_after_loss 9, setup_rejected:sellers_dominate_now 4, setup_rejected:volume_dried_up 2, setup_rejected:b_bundled 2, max_open_positions 2

================================================================
PAPER BOOK C: copy-trading watched wallets (30s delay, mirror exits)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $441.69 (-11.7%) | cash $441.69 | open 0 | max drawdown -11.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 15 | win 3/15 (20%) | avg net -16.3% | realized $-58.31 | expectancy $-3.89/trade
exits: mirror_sell 15
  (n=15 < 100: noise, not evidence)
last trades:
  Auralico     $24.12 -> $14.30 (-40.7%)  mirror_sell  0.0h
  Pregnant     $23.63 -> $25.51 (+7.9%)  mirror_sell  0.2h
  PREGNANT     $23.72 -> $15.51 (-34.6%)  mirror_sell  0.2h
  GOD          $23.31 -> $18.49 (-20.7%)  mirror_sell  0.0h
  FOMOMISS     $23.07 -> $21.16 (-8.3%)  mirror_sell  1.0h
  Pumpmas      $22.97 -> $17.41 (-24.2%)  mirror_sell  0.0h
  QS           $22.69 -> $15.04 (-33.7%)  mirror_sell  0.2h
  BACKPAY      $22.31 -> $17.78 (-20.3%)  mirror_sell  0.0h
signals skipped by the sizer/risk rules: copy:no_price_at_delay 2

BOOK C per wallet  (watching 3 wallets, 63 wallet trades seen)
wallet        label          closed  open  win%  avg net    P&L $
CdF2qk…TyLu   v2-pass             1     0    0%   -35.5%    -8.87
HSq83t…YPbW   v2-near-hold4      14     0   21%   -14.9%   -49.43
Drop wallets with negative expectancy after ~20 copied trades each.

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
