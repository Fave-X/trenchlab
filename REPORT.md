# TrenchLab report

Updated: 2026-12-15 06:32 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           10054
passed SCOUT         19
  killed by SCORE    3
  killed by AUDIT    7
FINAL PASS           9

top kill reasons at first sighting (a pool can have several):
  too_young                     9713
  few_unique_buyers             9489
  liquidity_low                 9438
  volume_below_liquidity        7528
  sells_dominate                3101
  wash_churn                    2490
  overheated                    1020
  too_old                        253
  missing                        191
  coresight_call                  22

OUTCOMES (median price change from first sighting / first pass; 462 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    9    -7.4%    -7.6%    -8.0%   -81.1%    33%
SCOUT PASS, killed later     10   +23.1%   +41.4%   +25.1%      -      20%
KILLED (tracked)           1063    +0.8%    -0.9%   -15.1%    -5.5%    26%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      24  +4158.4%       -       8%
coresight_call                 21     -3.5%       -       5%
wash_churn                      8    -59.7%       -      38%
too_old                         7     -3.1%    -24.9%     0%
liquidity_low                   5    +53.1%       -      20%
volume_below_liquidity          4    +11.6%       -       0%
overheated                      3    -70.3%       -      33%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         4    +85.7%       -      25%
70-79       9     -8.5%    -99.7%    33%
60-69       4    +16.3%    -62.6%    25%
<60         2    +16.3%       -       0%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none       82     +3.0%     -8.5%     -8.0%    28%
<15%       58     +3.0%     -0.0%    -13.1%     7%
30%+        4     -0.0%    -33.1%       -      75%
bundled     n   +1h med   +4h med  +24h med   rug%
none       94     +1.0%     -4.2%     -8.6%    21%
<20%       45    +22.8%     +4.5%       -      20%
20%+        5  +4164.5%  +4164.5%       -      20%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      143     +2.8%     -4.2%     -8.6%    20%
20-40%      1+915184.8%+915184.8%       -     100%
tokens analysed: 126 | helius credits today: 1411/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%    9    33%     -5.5%   -11.6%   -29.5%
   -6%     20%    9    33%     -5.5%   -11.6%   -29.5%
   -6%     30%    9    22%     +1.0%   -12.7%   -29.5%
  -10%     12%    9    33%     -6.5%   -15.0%   -29.5%
  -10%     20%    9    44%     -3.8%   -15.0%   -29.5%
  -10%     30%    9    33%     +2.7%   -17.2%   -29.5%
  -15%     12%    9    44%     -1.9%    -3.9%   -29.5%
  -15%     20%    9    56%     +0.8%    +0.1%   -29.5%
  -15%     30%    9    56%    +11.0%   +16.8%   -29.5%
  -25%     12%    9    56%     +4.0%    +0.1%   -45.5%
  -25%     20%    9    67%     +6.8%    +8.3%   -45.5%
  -25%     30%    9    67%    +17.0%   +20.7%   -45.5%
  best so far: stop -25%, trail from +30% -> avg +17.0% per trade over n=9
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E
started                  12-13 22:00   12-13 22:00   12-13 22:00   12-13 22:00   12-13 22:00
equity                       $519.42       $525.69       $500.00       $440.47       $482.74
return                         +3.9%         +5.1%         +0.0%        -11.9%         -3.5%
closed trades                      8             6             0            14             3
win rate                         38%           33%             -           21%            0%
avg net / trade                -0.9%        +11.9%             -        -17.9%        -23.3%
expectancy $/trade            $-0.25        $+2.87             -        $-4.25        $-5.75
max drawdown                   -3.8%         -4.7%          0.0%        -24.0%        -21.6%
open now                           1             1             0             0             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-13 22:00 UTC
================================================================
equity $519.42 (+3.9%) | cash $473.07 | open 1 | max drawdown -3.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 8 | win 3/8 (38%) | avg net -0.9% | realized $-2.03 | expectancy $-0.25/trade
exits: stop 5, trail 3
  (n=8 < 100: noise, not evidence)
open:
  2HEARTS      cost $24.90  now $46.35 (+86.1%)  held 1.2h
last trades:
  ORDILINK     $25.00 -> $27.45 (+9.8%)  trail  1.3h
  BitDog       $25.12 -> $17.92 (-28.7%)  stop  0.2h
  Dogeball     $24.76 -> $35.96 (+45.2%)  trail  0.5h
  WEIGHTS      $25.32 -> $30.97 (+22.3%)  trail  2.0h
  SI-01        $25.60 -> $20.56 (-19.7%)  stop  0.2h
  BDOG         $25.35 -> $21.84 (-13.8%)  stop  0.3h
  BEIGHTS      $25.18 -> $22.26 (-11.6%)  stop  0.2h
  ORDYNALS     $25.18 -> $22.53 (-10.5%)  stop  0.3h
signals skipped by the sizer/risk rules: already_traded_token 56

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-13 22:00 UTC
================================================================
equity $525.69 (+5.1%) | cash $491.34 | open 1 | max drawdown -4.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 6 | win 2/6 (33%) | avg net +11.9% | realized $+17.20 | expectancy $+2.87/trade
exits: trail 3, stop 3
  (n=6 < 100: noise, not evidence)
open:
  illusion     cost $25.86  now $34.36 (+32.9%)  held 0.2h
last trades:
  SI-01        $25.00 -> $55.38 (+121.5%)  trail  0.8h
  Dogeball     $26.54 -> $25.70 (-3.2%)  trail  0.7h
  ORDILINK     $26.52 -> $22.90 (-13.6%)  stop  2.0h
  BDOG         $26.30 -> $20.24 (-23.0%)  stop  0.7h
  BEIGHTS      $25.99 -> $22.23 (-14.5%)  stop  0.3h
  WEIGHTS      $25.99 -> $27.08 (+4.2%)  trail  1.8h
signals skipped by the sizer/risk rules: setup_rejected:lp_not_locked 27, setup_rejected:sellers_dominate_now 13, setup_rejected:dumping_now 5, max_open_positions 3, cooldown_after_loss 1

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
equity $440.47 (-11.9%) | cash $440.47 | open 0 | max drawdown -24.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 14 | win 3/14 (21%) | avg net -17.9% | realized $-59.53 | expectancy $-4.25/trade
exits: stop 11, trail 3
  (n=14 < 100: noise, not evidence)
last trades:
  LOLCAT       $23.28 -> $17.03 (-26.9%)  stop  1.0h
  BOB          $22.97 -> $24.41 (+6.3%)  trail  1.0h
  NORMALFIT    $23.22 -> $19.14 (-17.6%)  stop  0.5h
  DAUNTLESS    $22.94 -> $17.85 (-22.2%)  stop  0.8h
  FAUCAT       $22.97 -> $29.64 (+29.0%)  trail  3.5h
  BTCSEAL      $23.35 -> $19.50 (-16.5%)  stop  2.5h
  i will win   $22.73 -> $15.75 (-30.7%)  stop  0.2h
  XTC          $22.38 -> $15.32 (-31.6%)  stop  0.2h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 19, daily_loss_limit 2

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: model | start $500.00 on 2026-12-13 22:00 UTC
================================================================
equity $482.74 (-3.5%) | cash $482.74 | open 0 | max drawdown -21.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 3 | win 0/3 (0%) | avg net -23.3% | realized $-17.26 | expectancy $-5.75/trade
exits: stop 3
  (n=3 < 100: noise, not evidence)
last trades:
  DREAMOOR     $25.00 -> $19.02 (-23.9%)  stop  0.2h
  NORMALFIT    $24.70 -> $20.36 (-17.6%)  stop  0.5h
  Win          $24.48 -> $17.54 (-28.3%)  stop  0.2h
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 26, cs_e:bundler_high 4, cs_e:top10_high 2

CORESIGHT ARCHIVE (787 calls archived, 785 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             787   785     1.48x    33%     7%
tier 1                   139   138     1.67x    40%     9%
tier 2                   434   433     1.44x    29%     5%
tier 3                   167   167     1.36x    34%     9%
tier 5                    47    47     1.85x    43%    13%
bundler 0%               148   147     1.58x    38%     8%
bundler >0-20%           155   154     1.42x    31%     5%
bundler >20%             484   484     1.44x    32%     8%
smart money 0            207   206     1.51x    36%     9%
smart money 1-4          246   245     1.40x    27%     5%
smart money 5+           334   334     1.56x    35%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
