# TrenchLab report

Updated: 2026-12-14 23:52 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           7995
passed SCOUT         14
  killed by SCORE    1
  killed by AUDIT    5
FINAL PASS           8

top kill reasons at first sighting (a pool can have several):
  too_young                     7723
  few_unique_buyers             7537
  liquidity_low                 7490
  volume_below_liquidity        5932
  sells_dominate                2423
  wash_churn                    1950
  overheated                     803
  too_old                        204
  missing                        153
  coresight_call                  21

OUTCOMES (median price change from first sighting / first pass; 396 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    8    -7.7%   -15.5%    -8.0%   -62.6%    38%
SCOUT PASS, killed later      6   +15.4%   +48.1%   +55.4%      -      33%
KILLED (tracked)            879    +1.0%    -0.7%   -11.6%    -2.1%    25%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      22  +4158.4%       -       9%
coresight_call                 20     -3.5%       -       0%
too_old                         6     -4.6%       -       0%
wash_churn                      6    +14.2%       -      17%
volume_below_liquidity          4    +11.6%       -       0%
liquidity_low                   3     +3.7%       -      33%
overheated                      2    -70.3%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         3    +85.7%       -      33%
70-79       6     -8.0%       -      50%
60-69       4    +16.3%    -62.6%    25%
<60         1    +16.3%       -       0%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none       67     +1.2%     -6.7%     -2.9%    30%
<15%       49     +3.1%    +10.4%    -13.1%     4%
30%+        4     -0.0%    -33.1%       -      75%
bundled     n   +1h med   +4h med  +24h med   rug%
none       76     +0.3%     -1.0%     -7.7%    22%
<20%       39    +22.1%    +10.4%       -      18%
20%+        5  +4164.5%  +4164.5%       -      20%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      119     +2.4%     -0.9%     -7.7%    20%
20-40%      1+915184.8%+915184.8%       -     100%
tokens analysed: 105 | helius credits today: 6907/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%    8    25%     -6.2%   -12.2%   -29.5%
   -6%     20%    8    25%     -6.2%   -12.2%   -29.5%
   -6%     30%    8    12%     -9.3%   -13.9%   -29.5%
  -10%     12%    8    25%     -7.4%   -17.5%   -29.5%
  -10%     20%    8    38%     -4.3%   -17.5%   -29.5%
  -10%     30%    8    25%     -7.5%   -18.7%   -29.5%
  -15%     12%    8    38%     -2.2%   -12.0%   -29.5%
  -15%     20%    8    50%     +0.9%    -5.9%   -29.5%
  -15%     30%    8    50%     +2.0%    -1.6%   -29.5%
  -25%     12%    8    50%     +4.5%    +2.2%   -45.5%
  -25%     20%    8    62%     +7.6%   +14.5%   -45.5%
  -25%     30%    8    62%     +8.7%   +18.7%   -45.5%
  best so far: stop -25%, trail from +30% -> avg +8.7% per trade over n=8
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E
started                  12-13 22:00   12-13 22:00   12-13 22:00   12-13 22:00   12-13 22:00
equity                       $497.97       $517.20       $500.00       $440.47       $489.68
return                         -0.4%         +3.4%         +0.0%        -11.9%         -2.1%
closed trades                      8             6             0            14             2
win rate                         38%           33%             -           21%            0%
avg net / trade                -0.9%        +11.9%             -        -17.9%        -20.7%
expectancy $/trade            $-0.25        $+2.87             -        $-4.25        $-5.16
max drawdown                   -3.8%         -4.7%          0.0%        -24.0%        -20.5%
open now                           0             0             0             0             1
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-13 22:00 UTC
================================================================
equity $497.97 (-0.4%) | cash $497.97 | open 0 | max drawdown -3.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 8 | win 3/8 (38%) | avg net -0.9% | realized $-2.03 | expectancy $-0.25/trade
exits: stop 5, trail 3
  (n=8 < 100: noise, not evidence)
last trades:
  ORDILINK     $25.00 -> $27.45 (+9.8%)  trail  1.3h
  BitDog       $25.12 -> $17.92 (-28.7%)  stop  0.2h
  Dogeball     $24.76 -> $35.96 (+45.2%)  trail  0.5h
  WEIGHTS      $25.32 -> $30.97 (+22.3%)  trail  2.0h
  SI-01        $25.60 -> $20.56 (-19.7%)  stop  0.2h
  BDOG         $25.35 -> $21.84 (-13.8%)  stop  0.3h
  BEIGHTS      $25.18 -> $22.26 (-11.6%)  stop  0.2h
  ORDYNALS     $25.18 -> $22.53 (-10.5%)  stop  0.3h
signals skipped by the sizer/risk rules: already_traded_token 54

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-13 22:00 UTC
================================================================
equity $517.20 (+3.4%) | cash $517.20 | open 0 | max drawdown -4.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 6 | win 2/6 (33%) | avg net +11.9% | realized $+17.20 | expectancy $+2.87/trade
exits: trail 3, stop 3
  (n=6 < 100: noise, not evidence)
last trades:
  SI-01        $25.00 -> $55.38 (+121.5%)  trail  0.8h
  Dogeball     $26.54 -> $25.70 (-3.2%)  trail  0.7h
  ORDILINK     $26.52 -> $22.90 (-13.6%)  stop  2.0h
  BDOG         $26.30 -> $20.24 (-23.0%)  stop  0.7h
  BEIGHTS      $25.99 -> $22.23 (-14.5%)  stop  0.3h
  WEIGHTS      $25.99 -> $27.08 (+4.2%)  trail  1.8h
signals skipped by the sizer/risk rules: setup_rejected:lp_not_locked 17, setup_rejected:sellers_dominate_now 7, setup_rejected:dumping_now 4, max_open_positions 3, cooldown_after_loss 1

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
signals skipped by the sizer/risk rules: cs:liquidity_too_low 16, daily_loss_limit 2

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: model | start $500.00 on 2026-12-13 22:00 UTC
================================================================
equity $489.68 (-2.1%) | cash $465.20 | open 1 | max drawdown -20.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 2 | win 0/2 (0%) | avg net -20.7% | realized $-10.32 | expectancy $-5.16/trade
exits: stop 2
  (n=2 < 100: noise, not evidence)
open:
  Win          cost $24.48  now $24.48 (+0.0%)  held 0.0h
last trades:
  DREAMOOR     $25.00 -> $19.02 (-23.9%)  stop  0.2h
  NORMALFIT    $24.70 -> $20.36 (-17.6%)  stop  0.5h
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 23, cs_e:bundler_high 4, cs_e:top10_high 2

CORESIGHT ARCHIVE (784 calls archived, 783 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             784   783     1.48x    33%     7%
tier 1                   138   138     1.67x    40%     9%
tier 2                   432   432     1.44x    29%     6%
tier 3                   167   167     1.36x    34%     9%
tier 5                    47    46     1.87x    43%    13%
bundler 0%               147   147     1.58x    38%     8%
bundler >0-20%           154   153     1.42x    31%     5%
bundler >20%             483   483     1.45x    32%     8%
smart money 0            205   205     1.51x    36%     9%
smart money 1-4          245   244     1.40x    28%     5%
smart money 5+           334   334     1.56x    35%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
