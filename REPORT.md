# TrenchLab report

Updated: 2026-12-14 10:12 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           3915
passed SCOUT         7
  killed by SCORE    0
  killed by AUDIT    2
FINAL PASS           5

top kill reasons at first sighting (a pool can have several):
  too_young                     3762
  liquidity_low                 3632
  few_unique_buyers             3624
  volume_below_liquidity        2847
  sells_dominate                1196
  wash_churn                     985
  overheated                     413
  too_old                        115
  missing                         62
  coresight_call                  10

OUTCOMES (median price change from first sighting / first pass; 180 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    5    -7.4%    +8.1%    -4.9%      -      40%
SCOUT PASS, killed later      2   +23.1%   +55.8%  +170.0%      -       0%
KILLED (tracked)            475    +1.1%    -0.3%    -2.7%      -      22%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      17  +4158.4%       -      12%
coresight_call                 10     -8.7%       -       0%
wash_churn                      4  +3785.8%       -       0%
too_old                         3     -9.2%       -       0%
volume_below_liquidity          1    +10.4%       -       0%
overheated                      1       -         -       0%
liquidity_low                   1       -         -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         2   +170.0%       -       0%
70-79       4    -52.1%       -      50%
60-69       1    +37.2%       -       0%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none       44     +1.3%     -1.0%       -      18%
<15%       22    +23.4%    +37.2%       -       5%
15-30%      1     +4.3%       -         -       0%
30%+        3+457559.3%    -66.2%       -      33%
bundled     n   +1h med   +4h med  +24h med   rug%
none       43     +2.7%     -0.9%       -      14%
<20%       21    +24.6%    +59.9%       -      14%
20%+        6     +4.3%  +4164.5%       -      17%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%       69     +3.2%     -0.7%       -      14%
20-40%      1+915184.8%       -         -       0%
tokens analysed: 64 | helius credits today: 3356/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%    5    40%     -2.0%   -11.0%   -29.5%
   -6%     20%    5    40%     -2.0%   -11.0%   -29.5%
   -6%     30%    5    20%     -7.1%   -17.2%   -29.5%
  -10%     12%    5    40%     -0.5%    -3.9%   -29.5%
  -10%     20%    5    60%     +4.4%    +8.3%   -29.5%
  -10%     30%    5    40%     -0.7%   -17.2%   -29.5%
  -15%     12%    5    40%     -0.5%    -3.9%   -29.5%
  -15%     20%    5    60%     +4.4%    +8.3%   -29.5%
  -15%     30%    5    60%     +6.1%   +16.8%   -29.5%
  -25%     12%    5    40%     -5.5%    -3.9%   -45.5%
  -25%     20%    5    60%     -0.6%    +8.3%   -45.5%
  -25%     30%    5    60%     +1.1%   +16.8%   -45.5%
  best so far: stop -15%, trail from +30% -> avg +6.1% per trade over n=5
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E
started                  12-13 22:00   12-13 22:00   12-13 22:00   12-13 22:00   12-13 22:00
equity                       $507.06       $525.93       $500.00       $457.16       $489.68
return                         +1.4%         +5.2%         +0.0%         -8.6%         -2.1%
closed trades                      5             3             0             9             2
win rate                         60%           33%             -           22%            0%
avg net / trade                +5.8%        +34.9%             -        -19.9%        -20.7%
expectancy $/trade            $+1.41        $+8.64             -        $-4.80        $-5.16
max drawdown                   -2.2%         -2.6%          0.0%        -21.5%        -20.5%
open now                           0             0             0             3             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-13 22:00 UTC
================================================================
equity $507.06 (+1.4%) | cash $507.06 | open 0 | max drawdown -2.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 5 | win 3/5 (60%) | avg net +5.8% | realized $+7.06 | expectancy $+1.41/trade
exits: trail 3, stop 2
  (n=5 < 100: noise, not evidence)
last trades:
  ORDILINK     $25.00 -> $27.45 (+9.8%)  trail  1.3h
  BitDog       $25.12 -> $17.92 (-28.7%)  stop  0.2h
  Dogeball     $24.76 -> $35.96 (+45.2%)  trail  0.5h
  WEIGHTS      $25.32 -> $30.97 (+22.3%)  trail  2.0h
  SI-01        $25.60 -> $20.56 (-19.7%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 19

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
equity $457.16 (-8.6%) | cash $387.53 | open 3 | max drawdown -21.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 9 | win 2/9 (22%) | avg net -19.9% | realized $-43.21 | expectancy $-4.80/trade
exits: stop 7, trail 2
  (n=9 < 100: noise, not evidence)
open:
  FAUCAT       cost $22.97  now $25.92 (+12.8%)  held 3.0h
  BTCSEAL      cost $23.35  now $23.14 (-0.9%)  held 2.0h
  DAUNTLESS    cost $22.94  now $20.57 (-10.3%)  held 0.5h
last trades:
  GIN          $24.70 -> $8.74 (-64.6%)  stop  0.2h
  BCAT         $23.90 -> $19.88 (-16.8%)  stop  0.2h
  vVAULT       $23.65 -> $7.64 (-67.7%)  stop  0.2h
  CHESHIRE     $23.65 -> $35.49 (+50.1%)  trail  0.5h
  BUDDY        $23.90 -> $19.71 (-17.5%)  stop  2.5h
  LOLCAT       $23.28 -> $17.03 (-26.9%)  stop  1.0h
  BOB          $22.97 -> $24.41 (+6.3%)  trail  1.0h
  NORMALFIT    $23.22 -> $19.14 (-17.6%)  stop  0.5h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 5

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: model | start $500.00 on 2026-12-13 22:00 UTC
================================================================
equity $489.68 (-2.1%) | cash $489.68 | open 0 | max drawdown -20.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 2 | win 0/2 (0%) | avg net -20.7% | realized $-10.32 | expectancy $-5.16/trade
exits: stop 2
  (n=2 < 100: noise, not evidence)
last trades:
  DREAMOOR     $25.00 -> $19.02 (-23.9%)  stop  0.2h
  NORMALFIT    $24.70 -> $20.36 (-17.6%)  stop  0.5h
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 10, cs_e:bundler_high 4, cs_e:top10_high 1

CORESIGHT ARCHIVE (766 calls archived, 766 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             766   766     1.48x    33%     7%
tier 1                   135   135     1.69x    41%     9%
tier 2                   419   419     1.44x    29%     5%
tier 3                   166   166     1.36x    34%     9%
tier 5                    46    46     1.87x    43%    13%
bundler 0%               144   144     1.59x    39%     8%
bundler >0-20%           150   150     1.42x    31%     5%
bundler >20%             472   472     1.46x    32%     8%
smart money 0            193   193     1.55x    37%     9%
smart money 1-4          239   239     1.41x    28%     5%
smart money 5+           334   334     1.54x    35%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
