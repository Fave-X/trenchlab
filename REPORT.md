# TrenchLab report

Updated: 2026-12-07 00:02 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           11022
passed SCOUT         14
  killed by SCORE    0
  killed by AUDIT    6
FINAL PASS           8

top kill reasons at first sighting (a pool can have several):
  too_young                    10667
  few_unique_buyers            10410
  liquidity_low                10155
  volume_below_liquidity        7847
  sells_dominate                3227
  wash_churn                    2695
  overheated                    1038
  missing                        334
  too_old                        295
  copy_trade                      10

OUTCOMES (median price change from first sighting / first pass; 622 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    8    -4.7%   +16.6%    +0.7%   -94.0%    50%
SCOUT PASS, killed later      6   +14.2%   +42.5%   -99.9%      -      33%
KILLED (tracked)           1322    +0.7%    +0.0%    -3.6%   +10.0%    24%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      34    -99.6%       -      26%
wash_churn                     16    -11.5%       -       6%
copy_trade                     10    -56.2%       -       0%
too_old                         6     -0.6%    -66.9%     0%
liquidity_low                   3    -42.6%       -      67%
volume_below_liquidity          1    +12.0%       -       0%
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
none       90    +13.7%     -2.0%     +1.5%    21%
<15%       58    +24.8%     +3.0%     +6.2%    19%
30%+        2    +23.8%       -         -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none       91     +1.6%     +0.0%     +2.3%    18%
<20%       55    +30.9%    -70.7%    -94.0%    24%
20%+        4    +23.8%       -         -      25%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      146    +22.6%     +0.0%     +2.3%    18%
20-40%      4    -99.6%    -99.6%       -     100%
tokens analysed: 136 | helius credits today: 47/25000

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
equity                       $480.38       $483.14       $461.35
return                         -3.9%         -3.4%         -7.7%
closed trades                      6             5            11
win rate                         17%            0%           27%
avg net / trade               -13.3%        -13.6%        -14.3%
expectancy $/trade            $-3.27        $-3.37        $-3.51
max drawdown                   -4.6%         -3.8%         -7.7%
open now                           1             0             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $480.38 (-3.9%) | cash $456.36 | open 1 | max drawdown -4.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 6 | win 1/6 (17%) | avg net -13.3% | realized $-19.62 | expectancy $-3.27/trade
exits: stop 5, trail 1
  (n=6 < 100: noise, not evidence)
open:
  WBTC         cost $24.02  now $24.02 (+0.0%)  held 0.0h
last trades:
  MEMESTONK    $25.00 -> $22.29 (-10.8%)  stop  0.2h
  Blep         $24.86 -> $25.90 (+4.2%)  trail  0.5h
  PMC          $24.92 -> $19.57 (-21.5%)  stop  0.5h
  qrBTC        $24.92 -> $22.33 (-10.4%)  stop  2.7h
  Blip         $24.52 -> $21.41 (-12.7%)  stop  0.2h
  QROLL        $24.36 -> $17.45 (-28.4%)  stop  0.5h
signals skipped by the sizer/risk rules: already_traded_token 37, daily_loss_limit 6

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
equity $461.35 (-7.7%) | cash $461.35 | open 0 | max drawdown -7.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 11 | win 3/11 (27%) | avg net -14.3% | realized $-38.65 | expectancy $-3.51/trade
exits: mirror_sell 11
  (n=11 < 100: noise, not evidence)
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

BOOK C per wallet  (watching 3 wallets, 53 wallet trades seen)
wallet        label          closed  open  win%  avg net    P&L $
CdF2qk…TyLu   v2-pass             1     0    0%   -35.5%    -8.87
HSq83t…YPbW   v2-near-hold4      10     0   30%   -12.2%   -29.78
Drop wallets with negative expectancy after ~20 copied trades each.

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
