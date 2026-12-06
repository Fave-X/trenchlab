# TrenchLab report

Updated: 2026-12-06 22:42 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           10622
passed SCOUT         12
  killed by SCORE    0
  killed by AUDIT    5
FINAL PASS           7

top kill reasons at first sighting (a pool can have several):
  too_young                    10272
  few_unique_buyers            10036
  liquidity_low                 9771
  volume_below_liquidity        7534
  sells_dominate                3116
  wash_churn                    2642
  overheated                    1002
  missing                        331
  too_old                        293
  copy_trade                       9

OUTCOMES (median price change from first sighting / first pass; 587 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    7    -6.0%   +18.0%    +0.7%      -      29%
SCOUT PASS, killed later      5   +13.1%   +42.5%   -99.9%      -      40%
KILLED (tracked)           1282    +0.7%    -0.0%    -2.9%   +10.4%    23%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      34    -99.6%       -      26%
wash_churn                     15    -11.5%       -       7%
copy_trade                      9    -56.2%       -       0%
too_old                         6     -0.6%    -66.9%     0%
liquidity_low                   3    -25.0%       -      67%
volume_below_liquidity          1    +12.0%       -       0%
overheated                      1       -         -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         4    +57.7%       -      50%
70-79       4    +17.0%       -       0%
60-69       4    -37.2%       -      50%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none       85    +16.5%     -2.0%     +1.8%    21%
<15%       57    +24.2%     +3.0%     +6.2%    18%
30%+        2    +23.8%       -         -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none       87     +3.3%     +0.0%     +3.1%    17%
<20%       53    +30.9%    -70.7%       -      23%
20%+        4    +23.8%       -         -      25%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      140    +22.6%     +0.0%     +3.1%    17%
20-40%      4    -99.6%    -99.6%       -     100%
tokens analysed: 130 | helius credits today: 5007/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%    7    14%    -19.8%   -12.1%   -66.8%
   -6%     20%    7    14%    -19.8%   -12.1%   -66.8%
   -6%     30%    7    14%    -19.3%   -12.1%   -66.8%
  -10%     12%    7    29%    -18.4%   -13.8%   -66.8%
  -10%     20%    7    29%    -20.3%   -14.6%   -66.8%
  -10%     30%    7    14%    -22.1%   -14.6%   -66.8%
  -15%     12%    7    43%    -16.1%    -9.7%   -66.8%
  -15%     20%    7    43%    -17.9%   -22.5%   -66.8%
  -15%     30%    7    29%    -20.5%   -22.5%   -66.8%
  -25%     12%    7    43%    -16.1%    -9.7%   -66.8%
  -25%     20%    7    43%    -19.6%   -29.3%   -66.8%
  -25%     30%    7    29%    -24.0%   -31.4%   -66.8%
  best so far: stop -15%, trail from +12% -> avg -16.1% per trade over n=7
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C
started                  12-05 12:40   12-05 12:40   12-05 12:40
equity                       $480.38       $483.14       $474.39
return                         -3.9%         -3.4%         -5.1%
closed trades                      6             5             9
win rate                         17%            0%           33%
avg net / trade               -13.3%        -13.6%        -11.3%
expectancy $/trade            $-3.27        $-3.37        $-2.85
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
signals skipped by the sizer/risk rules: already_traded_token 37, daily_loss_limit 1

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
equity $474.39 (-5.1%) | cash $450.67 | open 1 | max drawdown -5.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 9 | win 3/9 (33%) | avg net -11.3% | realized $-25.61 | expectancy $-2.85/trade
exits: mirror_sell 9
  (n=9 < 100: noise, not evidence)
open:
  PREGNANT     cost $23.72  now $23.72 (+0.0%)  held 0.0h
last trades:
  DICKBUTT     $24.56 -> $7.06 (-71.3%)  mirror_sell  0.2h
  CURV         $23.68 -> $35.01 (+47.9%)  mirror_sell  0.2h
  HALLEYS      $24.25 -> $18.72 (-22.8%)  mirror_sell  2.2h
  CAT          $23.97 -> $22.36 (-6.7%)  mirror_sell  0.0h
  GIFT         $23.89 -> $19.65 (-17.7%)  mirror_sell  0.0h
  ZRADAR       $23.68 -> $32.43 (+36.9%)  mirror_sell  0.2h
  Auralico     $24.12 -> $14.30 (-40.7%)  mirror_sell  0.0h
  Pregnant     $23.63 -> $25.51 (+7.9%)  mirror_sell  0.2h
signals skipped by the sizer/risk rules: copy:no_price_at_delay 1

BOOK C per wallet  (watching 3 wallets, 43 wallet trades seen)
wallet        label          closed  open  win%  avg net    P&L $
CdF2qk…TyLu   v2-pass             1     0    0%   -35.5%    -8.87
HSq83t…YPbW   v2-near-hold4       8     1   38%    -8.3%   -16.74
Drop wallets with negative expectancy after ~20 copied trades each.

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
