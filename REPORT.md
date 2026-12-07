# TrenchLab report

Updated: 2026-12-07 06:52 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           13109
passed SCOUT         22
  killed by SCORE    2
  killed by AUDIT    9
FINAL PASS           11

top kill reasons at first sighting (a pool can have several):
  too_young                    12708
  few_unique_buyers            12370
  liquidity_low                12125
  volume_below_liquidity        9371
  sells_dominate                3929
  wash_churn                    3206
  overheated                    1249
  missing                        364
  too_old                        325
  copy_trade                      11

OUTCOMES (median price change from first sighting / first pass; 740 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   11    -4.7%   +12.4%    -6.9%   -96.9%    55%
SCOUT PASS, killed later     11   +13.1%   +42.5%   +38.4%      -      18%
KILLED (tracked)           1566    +0.9%    -0.1%    -7.8%   +10.0%    26%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      42    -99.6%       -      24%
wash_churn                     18    -99.9%       -      11%
copy_trade                     11    -38.2%       -       0%
too_old                         8     -1.5%    -66.9%     0%
liquidity_low                   6    -42.6%       -      50%
volume_below_liquidity          1    +12.0%       -     100%
overheated                      1       -         -       0%
sells_dominate                  1       -         -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        10     +2.4%    -93.9%    30%
70-79       5    +17.0%    -94.0%    20%
60-69       5    -66.4%    -99.8%    80%
<60         2    +95.7%       -       0%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      113    +16.0%     -2.4%    -32.0%    21%
<15%       71    +25.6%     +2.0%     +5.1%    18%
30%+        2    +23.8%       -         -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      110     +3.4%     +0.0%     +2.2%    19%
<20%       72    +31.6%    -84.6%    -94.0%    21%
20%+        4    +23.8%    -99.7%       -      25%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      182    +23.4%     -0.1%     +2.0%    18%
20-40%      4    -99.6%    -99.6%       -     100%
tokens analysed: 169 | helius credits today: 1971/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   11    27%    -12.2%    -9.8%   -66.8%
   -6%     20%   11    36%    -11.1%    -9.8%   -66.8%
   -6%     30%   11    36%    -10.8%    -9.8%   -66.8%
  -10%     12%   11    36%    -11.4%    -9.7%   -66.8%
  -10%     20%   11    45%    -11.4%   -13.8%   -66.8%
  -10%     30%   11    36%    -12.6%   -14.3%   -66.8%
  -15%     12%   11    45%     -9.9%    -1.3%   -66.8%
  -15%     20%   11    55%     -9.9%    +2.4%   -66.8%
  -15%     30%   11    45%    -11.5%   -18.8%   -66.8%
  -25%     12%   11    45%    -13.0%    -1.3%   -66.8%
  -25%     20%   11    55%    -14.1%    +2.4%   -66.8%
  -25%     30%   11    45%    -16.9%   -29.3%   -66.8%
  best so far: stop -15%, trail from +12% -> avg -9.9% per trade over n=11
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C
started                  12-05 12:40   12-05 12:40   12-05 12:40
equity                       $472.74       $475.41       $459.44
return                         -5.5%         -4.9%         -8.1%
closed trades                      8             7            12
win rate                         12%            0%           25%
avg net / trade               -17.5%        -14.3%        -13.8%
expectancy $/trade            $-4.25        $-3.51        $-3.38
max drawdown                   -7.5%         -5.3%         -8.1%
open now                           2             0             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $472.74 (-5.5%) | cash $419.33 | open 2 | max drawdown -7.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 8 | win 1/8 (12%) | avg net -17.5% | realized $-34.03 | expectancy $-4.25/trade
exits: stop 7, trail 1
  (n=8 < 100: noise, not evidence)
open:
  SATINU       cost $23.30  now $26.32 (+13.0%)  held 1.0h
  BI           cost $23.34  now $27.10 (+16.1%)  held 0.2h
last trades:
  MEMESTONK    $25.00 -> $22.29 (-10.8%)  stop  0.2h
  Blep         $24.86 -> $25.90 (+4.2%)  trail  0.5h
  PMC          $24.92 -> $19.57 (-21.5%)  stop  0.5h
  qrBTC        $24.92 -> $22.33 (-10.4%)  stop  2.7h
  Blip         $24.52 -> $21.41 (-12.7%)  stop  0.2h
  QROLL        $24.36 -> $17.45 (-28.4%)  stop  0.5h
  WBTC         $24.02 -> $13.76 (-42.7%)  stop  0.2h
  BITCOINER    $23.51 -> $19.35 (-17.7%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 54, daily_loss_limit 6

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $475.41 (-4.9%) | cash $475.41 | open 0 | max drawdown -5.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 7 | win 0/7 (0%) | avg net -14.3% | realized $-24.59 | expectancy $-3.51/trade
exits: stop 7
  (n=7 < 100: noise, not evidence)
last trades:
  QBTC         $25.00 -> $21.57 (-13.7%)  stop  0.3h
  QAURA        $24.83 -> $22.17 (-10.7%)  stop  0.5h
  P=NIS        $24.70 -> $21.26 (-13.9%)  stop  0.7h
  PMC          $24.52 -> $19.75 (-19.4%)  stop  1.2h
  qrBTC        $24.61 -> $22.05 (-10.4%)  stop  1.5h
  WBTC         $24.16 -> $19.06 (-21.1%)  stop  0.3h
  BI           $23.90 -> $21.27 (-11.0%)  stop  0.5h
signals skipped by the sizer/risk rules: setup_rejected:dumping_now 7, setup_rejected:sellers_dominate_now 4, setup_rejected:b_bundled 2, cooldown_after_loss 2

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
