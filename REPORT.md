# TrenchLab report

Updated: 2026-12-06 22:11 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           10479
passed SCOUT         11
  killed by SCORE    0
  killed by AUDIT    5
FINAL PASS           6

top kill reasons at first sighting (a pool can have several):
  too_young                    10130
  few_unique_buyers             9911
  liquidity_low                 9646
  volume_below_liquidity        7443
  sells_dominate                3074
  wash_churn                    2622
  overheated                     988
  missing                        319
  too_old                        293
  copy_trade                       8

OUTCOMES (median price change from first sighting / first pass; 582 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    6    -4.7%   +18.0%    +0.7%      -      17%
SCOUT PASS, killed later      5   +13.1%   +42.5%   -99.9%      -      40%
KILLED (tracked)           1264    +0.8%    -0.0%    -2.7%   +10.4%    23%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      32    -99.6%       -      28%
wash_churn                     15    -11.5%       -       7%
copy_trade                      8    -56.2%       -       0%
too_old                         6     -0.6%    -66.9%     0%
liquidity_low                   3    -25.0%       -      67%
volume_below_liquidity          1    +12.0%       -       0%
overheated                      1       -         -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         4    +57.7%       -      25%
70-79       4    +17.0%       -       0%
60-69       3    -37.2%       -      67%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none       83    +13.7%     -2.0%     +1.7%    22%
<15%       56    +24.8%     +3.1%     +6.2%    16%
30%+        2    +23.8%       -         -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none       85     +3.3%     +0.0%     +2.3%    16%
<20%       52    +30.9%    -69.1%       -      23%
20%+        4    +23.8%       -         -      25%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      137    +22.6%     +0.1%     +2.3%    17%
20-40%      4    -99.6%    -99.6%       -     100%
tokens analysed: 127 | helius credits today: 4781/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%    6    17%    -12.0%   -11.0%   -29.3%
   -6%     20%    6    17%    -12.0%   -11.0%   -29.3%
   -6%     30%    6    17%    -11.4%   -11.0%   -29.3%
  -10%     12%    6    33%    -10.4%   -11.7%   -29.3%
  -10%     20%    6    33%    -12.5%   -14.2%   -29.3%
  -10%     30%    6    17%    -14.7%   -14.5%   -29.3%
  -15%     12%    6    50%     -7.6%    -3.7%   -36.3%
  -15%     20%    6    50%     -9.8%   -10.1%   -36.3%
  -15%     30%    6    33%    -12.8%   -20.8%   -36.3%
  -25%     12%    6    50%     -7.6%    -3.7%   -36.3%
  -25%     20%    6    50%    -11.8%   -13.5%   -36.3%
  -25%     30%    6    33%    -16.8%   -30.4%   -36.3%
  best so far: stop -15%, trail from +12% -> avg -7.6% per trade over n=6
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C
started                  12-05 12:40   12-05 12:40   12-05 12:40
equity                       $480.38       $483.14       $472.51
return                         -3.9%         -3.4%         -5.5%
closed trades                      6             5             8
win rate                         17%            0%           25%
avg net / trade               -13.3%        -13.6%        -13.7%
expectancy $/trade            $-3.27        $-3.37        $-3.44
max drawdown                   -4.6%         -3.8%         -5.5%
open now                           0             0             1
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $480.38 (-3.9%) | cash $480.38 | open 0 | max drawdown -4.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 6 | win 1/6 (17%) | avg net -13.3% | realized $-19.62 | expectancy $-3.27/trade
exits: stop 5, trail 1
  (n=6 < 100: noise, not evidence)
last trades:
  MEMESTONK    $25.00 -> $22.29 (-10.8%)  stop  0.2h
  Blep         $24.86 -> $25.90 (+4.2%)  trail  0.5h
  PMC          $24.92 -> $19.57 (-21.5%)  stop  0.5h
  qrBTC        $24.92 -> $22.33 (-10.4%)  stop  2.7h
  Blip         $24.52 -> $21.41 (-12.7%)  stop  0.2h
  QROLL        $24.36 -> $17.45 (-28.4%)  stop  0.5h
signals skipped by the sizer/risk rules: already_traded_token 37

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $483.14 (-3.4%) | cash $483.14 | open 0 | max drawdown -3.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 5 | win 0/5 (0%) | avg net -13.6% | realized $-16.86 | expectancy $-3.37/trade
exits: stop 5
  (n=5 < 100: noise, not evidence)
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
equity $472.51 (-5.5%) | cash $448.88 | open 1 | max drawdown -5.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 8 | win 2/8 (25%) | avg net -13.7% | realized $-27.49 | expectancy $-3.44/trade
exits: mirror_sell 8
  (n=8 < 100: noise, not evidence)
open:
  Pregnant     cost $23.63  now $23.63 (+0.0%)  held 0.0h
last trades:
  Trev         $25.00 -> $16.13 (-35.5%)  mirror_sell  0.0h
  DICKBUTT     $24.56 -> $7.06 (-71.3%)  mirror_sell  0.2h
  CURV         $23.68 -> $35.01 (+47.9%)  mirror_sell  0.2h
  HALLEYS      $24.25 -> $18.72 (-22.8%)  mirror_sell  2.2h
  CAT          $23.97 -> $22.36 (-6.7%)  mirror_sell  0.0h
  GIFT         $23.89 -> $19.65 (-17.7%)  mirror_sell  0.0h
  ZRADAR       $23.68 -> $32.43 (+36.9%)  mirror_sell  0.2h
  Auralico     $24.12 -> $14.30 (-40.7%)  mirror_sell  0.0h
signals skipped by the sizer/risk rules: copy:no_price_at_delay 1

BOOK C per wallet  (watching 3 wallets, 40 wallet trades seen)
wallet        label          closed  open  win%  avg net    P&L $
CdF2qk…TyLu   v2-pass             1     0    0%   -35.5%    -8.87
HSq83t…YPbW   v2-near-hold4       7     1   29%   -10.6%   -18.62
Drop wallets with negative expectancy after ~20 copied trades each.

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
