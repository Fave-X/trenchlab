# TrenchLab report

Updated: 2026-12-14 08:52 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           3525
passed SCOUT         6
  killed by SCORE    1
  killed by AUDIT    1
FINAL PASS           4

top kill reasons at first sighting (a pool can have several):
  too_young                     3388
  liquidity_low                 3261
  few_unique_buyers             3257
  volume_below_liquidity        2564
  sells_dominate                1107
  wash_churn                     883
  overheated                     372
  too_old                        103
  missing                         59
  coresight_call                   9

OUTCOMES (median price change from first sighting / first pass; 160 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    4    +2.4%    +8.1%    -4.9%      -      25%
SCOUT PASS, killed later      2   +16.5%   +36.0%  +121.1%      -       0%
KILLED (tracked)            421    +1.1%    -0.3%    -1.9%      -      20%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      16       -         -       6%
coresight_call                  9     -8.7%       -       0%
wash_churn                      4  +3785.8%       -       0%
too_old                         3     -9.2%       -       0%
overheated                      2       -         -       0%
volume_below_liquidity          1    +10.4%       -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         1   +170.0%       -       0%
70-79       3    -52.1%       -      33%
60-69       1    +37.2%       -       0%
<60         1    +72.1%       -       0%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none       41     +2.7%     -1.0%       -      12%
<15%       22    +22.8%    +28.6%       -       5%
15-30%      1       -         -         -       0%
30%+        3    -66.2%    -66.2%       -      33%
bundled     n   +1h med   +4h med  +24h med   rug%
none       42     +2.9%     -0.9%       -      10%
<20%       19    +23.4%   +109.4%       -      11%
20%+        6  +4164.5%    -66.2%       -      17%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%       66     +3.4%     -0.7%       -      11%
20-40%      1       -         -         -       0%
tokens analysed: 61 | helius credits today: 3217/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%    4    50%     +2.7%    -1.4%   -29.5%
   -6%     20%    4    50%     +2.7%    -1.4%   -29.5%
   -6%     30%    4    25%     -3.6%   -14.1%   -29.5%
  -10%     12%    4    50%     +4.5%    +2.2%   -29.5%
  -10%     20%    4    75%    +16.0%   +25.2%   -29.5%
  -10%     30%    4    50%     +9.6%   +12.4%   -29.5%
  -15%     12%    4    50%     +4.5%    +2.2%   -29.5%
  -15%     20%    4    75%    +16.0%   +25.2%   -29.5%
  -15%     30%    4    75%    +18.2%   +29.5%   -29.5%
  -25%     12%    4    50%     +4.5%    +2.2%   -29.5%
  -25%     20%    4    75%    +16.0%   +25.2%   -29.5%
  -25%     30%    4    75%    +18.2%   +29.5%   -29.5%
  best so far: stop -15%, trail from +30% -> avg +18.2% per trade over n=4
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E
started                  12-13 22:00   12-13 22:00   12-13 22:00   12-13 22:00   12-13 22:00
equity                       $517.61       $525.93       $500.00       $579.70       $615.66
return                         +3.5%         +5.2%         +0.0%        +15.9%        +23.1%
closed trades                      3             3             0             8             1
win rate                         67%           33%             -           25%            0%
avg net / trade                +8.8%        +34.9%             -        -20.1%        -23.9%
expectancy $/trade            $+2.15        $+8.64             -        $-4.89        $-5.98
max drawdown                   -2.2%         -2.6%          0.0%         -8.6%         -1.2%
open now                           1             0             0             3             1
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-13 22:00 UTC
================================================================
equity $517.61 (+3.5%) | cash $481.12 | open 1 | max drawdown -2.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 3 | win 2/3 (67%) | avg net +8.8% | realized $+6.44 | expectancy $+2.15/trade
exits: trail 2, stop 1
  (n=3 < 100: noise, not evidence)
open:
  WEIGHTS      cost $25.32  now $36.49 (+44.1%)  held 1.9h
last trades:
  ORDILINK     $25.00 -> $27.45 (+9.8%)  trail  1.3h
  BitDog       $25.12 -> $17.92 (-28.7%)  stop  0.2h
  Dogeball     $24.76 -> $35.96 (+45.2%)  trail  0.5h
signals skipped by the sizer/risk rules: already_traded_token 14

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-13 22:00 UTC
================================================================
equity $525.93 (+5.2%) | cash $525.93 | open 0 | max drawdown -2.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 3 | win 1/3 (33%) | avg net +34.9% | realized $+25.93 | expectancy $+8.64/trade
exits: trail 2, stop 1
  (n=3 < 100: noise, not evidence)
last trades:
  SI-01        $25.00 -> $55.38 (+121.5%)  trail  0.8h
  Dogeball     $26.54 -> $25.70 (-3.2%)  trail  0.7h
  ORDILINK     $26.52 -> $22.90 (-13.6%)  stop  2.0h
signals skipped by the sizer/risk rules: setup_rejected:dumping_now 3, max_open_positions 3, setup_rejected:lp_not_locked 1

================================================================
PAPER BOOK C: copy-trading watched wallets (30s delay, mirror exits)
  pricing: - | start $500.00 on 2026-12-13 22:00 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)

BOOK C per wallet  (watching 3 wallets, 0 wallet trades seen)
  no copied trades yet

================================================================
PAPER BOOK D: CoreSight alerts (raw, 15m Starter delay)
  pricing: model | start $500.00 on 2026-12-13 22:00 UTC
================================================================
equity $579.70 (+15.9%) | cash $391.33 | open 3 | max drawdown -8.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 8 | win 2/8 (25%) | avg net -20.1% | realized $-39.13 | expectancy $-4.89/trade
exits: stop 6, trail 2
  (n=8 < 100: noise, not evidence)
open:
  FAUCAT       cost $22.97  now $23.10 (+0.6%)  held 1.7h
  BTCSEAL      cost $23.35  now $27.60 (+18.2%)  held 0.7h
  NORMALFIT    cost $23.22  now $137.67 (+492.9%)  held 0.4h
last trades:
  DREAMOOR     $25.00 -> $19.02 (-23.9%)  stop  0.2h
  GIN          $24.70 -> $8.74 (-64.6%)  stop  0.2h
  BCAT         $23.90 -> $19.88 (-16.8%)  stop  0.2h
  vVAULT       $23.65 -> $7.64 (-67.7%)  stop  0.2h
  CHESHIRE     $23.65 -> $35.49 (+50.1%)  trail  0.5h
  BUDDY        $23.90 -> $19.71 (-17.5%)  stop  2.5h
  LOLCAT       $23.28 -> $17.03 (-26.9%)  stop  1.0h
  BOB          $22.97 -> $24.41 (+6.3%)  trail  1.0h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 5

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: model | start $500.00 on 2026-12-13 22:00 UTC
================================================================
equity $615.66 (+23.1%) | cash $469.32 | open 1 | max drawdown -1.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 0/1 (0%) | avg net -23.9% | realized $-5.98 | expectancy $-5.98/trade
exits: stop 1
  (n=1 < 100: noise, not evidence)
open:
  NORMALFIT    cost $24.70  now $146.34 (+492.5%)  held 0.4h
last trades:
  DREAMOOR     $25.00 -> $19.02 (-23.9%)  stop  0.2h
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 10, cs_e:bundler_high 3, cs_e:top10_high 1

CORESIGHT ARCHIVE (765 calls archived, 765 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             765   765     1.48x    33%     7%
tier 1                   135   135     1.69x    41%     8%
tier 2                   418   418     1.44x    29%     5%
tier 3                   166   166     1.36x    34%     9%
tier 5                    46    46     1.87x    43%    13%
bundler 0%               144   144     1.59x    39%     8%
bundler >0-20%           150   150     1.41x    31%     5%
bundler >20%             471   471     1.45x    32%     8%
smart money 0            192   192     1.54x    37%     9%
smart money 1-4          239   239     1.41x    28%     5%
smart money 5+           334   334     1.54x    35%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
