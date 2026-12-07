# TrenchLab report

Updated: 2026-12-07 01:02 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           11316
passed SCOUT         14
  killed by SCORE    0
  killed by AUDIT    6
FINAL PASS           8

top kill reasons at first sighting (a pool can have several):
  too_young                    10955
  few_unique_buyers            10680
  liquidity_low                10430
  volume_below_liquidity        8060
  sells_dominate                3335
  wash_churn                    2763
  overheated                    1068
  missing                        341
  too_old                        299
  copy_trade                      11

OUTCOMES (median price change from first sighting / first pass; 635 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    8    -4.7%   +12.7%    +0.7%   -94.0%    50%
SCOUT PASS, killed later      6   +14.2%   +45.1%   -99.9%      -      33%
KILLED (tracked)           1357    +0.7%    -0.0%    -4.3%   +10.7%    24%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      36    -99.6%       -      28%
wash_churn                     16    -11.5%       -      12%
copy_trade                     11    -38.2%       -       0%
too_old                         6     -1.0%    -66.9%     0%
liquidity_low                   4    -42.6%       -      50%
volume_below_liquidity          1    +12.0%       -     100%
overheated                      1       -         -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         6    +57.7%       -      33%
70-79       4    +17.0%    -94.0%    25%
60-69       4    -37.2%       -      75%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none       91    +12.1%     -2.1%     +1.5%    23%
<15%       62    +24.8%     +2.4%     +6.2%    21%
30%+        2    +23.8%       -         -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none       93     +1.3%     +0.0%     +2.3%    19%
<20%       58    +31.2%    -98.5%    -94.0%    26%
20%+        4    +23.8%    -99.7%       -      25%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      151    +21.5%     +0.0%     +2.3%    20%
20-40%      4    -99.6%    -99.6%       -     100%
tokens analysed: 141 | helius credits today: 330/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%    8    25%    -16.1%   -11.0%   -66.8%
   -6%     20%    8    25%    -16.1%   -11.0%   -66.8%
   -6%     30%    8    25%    -15.7%   -11.0%   -66.8%
  -10%     12%    8    38%    -14.9%   -11.7%   -66.8%
  -10%     20%    8    38%    -16.5%   -14.2%   -66.8%
  -10%     30%    8    25%    -18.2%   -14.5%   -66.8%
  -15%     12%    8    50%    -12.9%    -3.7%   -66.8%
  -15%     20%    8    50%    -14.5%   -10.1%   -66.8%
  -15%     30%    8    38%    -16.7%   -20.8%   -66.8%
  -25%     12%    8    50%    -12.9%    -3.7%   -66.8%
  -25%     20%    8    50%    -16.0%   -13.5%   -66.8%
  -25%     30%    8    38%    -19.7%   -30.4%   -66.8%
  best so far: stop -15%, trail from +12% -> avg -12.9% per trade over n=8
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C
started                  12-05 12:40   12-05 12:40   12-05 12:40
equity                       $470.13       $481.82       $467.06
return                         -6.0%         -3.6%         -6.6%
closed trades                      7             5            11
win rate                         14%            0%           27%
avg net / trade               -17.5%        -13.6%        -14.3%
expectancy $/trade            $-4.27        $-3.37        $-3.51
max drawdown                   -6.7%         -4.0%         -7.7%
open now                           0             1             1
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $470.13 (-6.0%) | cash $470.13 | open 0 | max drawdown -6.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 7 | win 1/7 (14%) | avg net -17.5% | realized $-29.87 | expectancy $-4.27/trade
exits: stop 6, trail 1
  (n=7 < 100: noise, not evidence)
last trades:
  MEMESTONK    $25.00 -> $22.29 (-10.8%)  stop  0.2h
  Blep         $24.86 -> $25.90 (+4.2%)  trail  0.5h
  PMC          $24.92 -> $19.57 (-21.5%)  stop  0.5h
  qrBTC        $24.92 -> $22.33 (-10.4%)  stop  2.7h
  Blip         $24.52 -> $21.41 (-12.7%)  stop  0.2h
  QROLL        $24.36 -> $17.45 (-28.4%)  stop  0.5h
  WBTC         $24.02 -> $13.76 (-42.7%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 42, daily_loss_limit 6

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $481.82 (-3.6%) | cash $458.98 | open 1 | max drawdown -4.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 5 | win 0/5 (0%) | avg net -13.6% | realized $-16.86 | expectancy $-3.37/trade
exits: stop 5
  (n=5 < 100: noise, not evidence)
open:
  WBTC         cost $24.16  now $22.83 (-5.5%)  held 0.2h
last trades:
  QBTC         $25.00 -> $21.57 (-13.7%)  stop  0.3h
  QAURA        $24.83 -> $22.17 (-10.7%)  stop  0.5h
  P=NIS        $24.70 -> $21.26 (-13.9%)  stop  0.7h
  PMC          $24.52 -> $19.75 (-19.4%)  stop  1.2h
  qrBTC        $24.61 -> $22.05 (-10.4%)  stop  1.5h
signals skipped by the sizer/risk rules: setup_rejected:dumping_now 5, setup_rejected:sellers_dominate_now 4, setup_rejected:b_bundled 2, cooldown_after_loss 1

================================================================
PAPER BOOK C: copy-trading watched wallets (30s delay, mirror exits)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $467.06 (-6.6%) | cash $438.28 | open 1 | max drawdown -7.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 11 | win 3/11 (27%) | avg net -14.3% | realized $-38.65 | expectancy $-3.51/trade
exits: mirror_sell 11
  (n=11 < 100: noise, not evidence)
open:
  FOMOMISS     cost $23.07  now $28.78 (+24.8%)  held 0.7h
last trades:
  HALLEYS      $24.25 -> $18.72 (-22.8%)  mirror_sell  2.2h
  CAT          $23.97 -> $22.36 (-6.7%)  mirror_sell  0.0h
  GIFT         $23.89 -> $19.65 (-17.7%)  mirror_sell  0.0h
  ZRADAR       $23.68 -> $32.43 (+36.9%)  mirror_sell  0.2h
  Auralico     $24.12 -> $14.30 (-40.7%)  mirror_sell  0.0h
  Pregnant     $23.63 -> $25.51 (+7.9%)  mirror_sell  0.2h
  PREGNANT     $23.72 -> $15.51 (-34.6%)  mirror_sell  0.2h
  GOD          $23.31 -> $18.49 (-20.7%)  mirror_sell  0.0h
signals skipped by the sizer/risk rules: copy:no_price_at_delay 1

BOOK C per wallet  (watching 3 wallets, 54 wallet trades seen)
wallet        label          closed  open  win%  avg net    P&L $
CdF2qk…TyLu   v2-pass             1     0    0%   -35.5%    -8.87
HSq83t…YPbW   v2-near-hold4      10     1   30%   -12.2%   -29.78
Drop wallets with negative expectancy after ~20 copied trades each.

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
