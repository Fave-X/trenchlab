# TrenchLab report

Updated: 2026-12-15 23:42 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           15175
passed SCOUT         29
  killed by SCORE    6
  killed by AUDIT    12
FINAL PASS           11

top kill reasons at first sighting (a pool can have several):
  too_young                    14735
  few_unique_buyers            14369
  liquidity_low                14328
  volume_below_liquidity       11269
  sells_dominate                4608
  wash_churn                    3868
  overheated                    1558
  too_old                        311
  missing                        263
  coresight_call                  30

OUTCOMES (median price change from first sighting / first pass; 743 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   11    -3.3%    -3.8%    -8.5%   -87.7%    55%
SCOUT PASS, killed later     18   +15.4%   +19.4%   +20.7%   +17.6%    39%
KILLED (tracked)           1551    +1.1%    -0.6%   -18.6%    -1.5%    28%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      34    -55.7%       -      15%
coresight_call                 29     -5.7%       -      14%
wash_churn                     13    -59.7%       -      31%
too_old                         8     -1.6%    -15.3%     0%
overheated                      6    -77.8%       -      83%
liquidity_low                   6     -0.1%       -      17%
volume_below_liquidity          5    +10.4%    +78.6%     0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         9     -1.6%       -      44%
70-79       9     -7.6%    -99.6%    67%
60-69       7     +6.8%    -62.6%    29%
<60         4    +16.3%    +17.6%    25%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      126     +4.4%     -8.5%     +0.0%    32%
<15%       77     +3.7%     -0.8%     -3.4%    16%
15-30%      1     -0.4%     -0.4%     -0.4%     0%
30%+        4     -0.0%    -33.1%       -      75%
bundled     n   +1h med   +4h med  +24h med   rug%
none      137     +1.5%     -1.2%     -0.9%    26%
<20%       62    +21.3%    -57.1%    +78.6%    31%
20%+        9    +48.9%  +4164.5%       -      11%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      207     +3.1%     -1.5%     -0.6%    26%
20-40%      1+915184.8%+915184.8%       -     100%
tokens analysed: 183 | helius credits today: 5464/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   11    36%     -2.6%   -11.0%   -29.5%
   -6%     20%   11    36%     -2.6%   -11.0%   -29.5%
   -6%     30%   11    27%     -1.8%   -11.6%   -29.5%
  -10%     12%   11    36%     -4.6%   -15.0%   -29.5%
  -10%     20%   11    45%     -2.3%   -15.0%   -29.5%
  -10%     30%   11    36%     -1.5%   -17.2%   -29.5%
  -15%     12%   11    45%     -0.8%    -3.9%   -29.5%
  -15%     20%   11    55%     +1.4%    +0.1%   -29.5%
  -15%     30%   11    55%     +5.3%   +16.8%   -29.5%
  -25%     12%   11    64%     +7.1%    +8.3%   -45.5%
  -25%     20%   11    73%     +9.3%   +10.6%   -45.5%
  -25%     30%   11    64%     +7.6%   +20.7%   -51.4%
  best so far: stop -25%, trail from +20% -> avg +9.3% per trade over n=11
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E
started                  12-13 22:00   12-13 22:00   12-13 22:00   12-13 22:00   12-13 22:00
equity                       $509.78       $543.23       $500.00       $413.13       $461.83
return                         +2.0%         +8.6%         +0.0%        -17.4%         -7.6%
closed trades                     10             9             0            20             5
win rate                         40%           33%             -           30%           20%
avg net / trade                +0.8%        +18.1%             -        -21.5%        -31.1%
expectancy $/trade            $+0.15        $+4.52             -        $-4.97        $-7.63
max drawdown                   -3.8%         -7.3%          0.0%        -32.1%        -25.7%
open now                           1             1             0             1             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-13 22:00 UTC
================================================================
equity $509.78 (+2.0%) | cash $476.42 | open 1 | max drawdown -3.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 10 | win 4/10 (40%) | avg net +0.8% | realized $+1.49 | expectancy $+0.15/trade
exits: stop 6, trail 4
  (n=10 < 100: noise, not evidence)
open:
  Anthropig    cost $25.07  now $33.35 (+33.0%)  held 0.2h
last trades:
  Dogeball     $24.76 -> $35.96 (+45.2%)  trail  0.5h
  WEIGHTS      $25.32 -> $30.97 (+22.3%)  trail  2.0h
  SI-01        $25.60 -> $20.56 (-19.7%)  stop  0.2h
  BDOG         $25.35 -> $21.84 (-13.8%)  stop  0.3h
  BEIGHTS      $25.18 -> $22.26 (-11.6%)  stop  0.2h
  ORDYNALS     $25.18 -> $22.53 (-10.5%)  stop  0.3h
  2HEARTS      $24.90 -> $33.92 (+36.2%)  trail  1.3h
  FINU         $25.35 -> $19.85 (-21.7%)  stop  0.5h
signals skipped by the sizer/risk rules: already_traded_token 59

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-13 22:00 UTC
================================================================
equity $543.23 (+8.6%) | cash $513.62 | open 1 | max drawdown -7.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 9 | win 3/9 (33%) | avg net +18.1% | realized $+40.65 | expectancy $+4.52/trade
exits: stop 5, trail 4
  (n=9 < 100: noise, not evidence)
open:
  DMR          cost $27.03  now $29.61 (+9.5%)  held 0.4h
last trades:
  Dogeball     $26.54 -> $25.70 (-3.2%)  trail  0.7h
  ORDILINK     $26.52 -> $22.90 (-13.6%)  stop  2.0h
  BDOG         $26.30 -> $20.24 (-23.0%)  stop  0.7h
  BEIGHTS      $25.99 -> $22.23 (-14.5%)  stop  0.3h
  WEIGHTS      $25.99 -> $27.08 (+4.2%)  trail  1.8h
  2HEARTS      $26.68 -> $23.76 (-10.9%)  stop  0.2h
  illusion     $25.86 -> $55.32 (+113.9%)  trail  1.0h
  HAMX         $27.19 -> $24.10 (-11.4%)  stop  0.2h
signals skipped by the sizer/risk rules: setup_rejected:lp_not_locked 80, setup_rejected:dumping_now 15, setup_rejected:sellers_dominate_now 14, max_open_positions 3, setup_rejected:few_buyers_now 1, cooldown_after_loss 1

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
equity $413.13 (-17.4%) | cash $380.59 | open 1 | max drawdown -32.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 20 | win 6/20 (30%) | avg net -21.5% | realized $-99.38 | expectancy $-4.97/trade
exits: stop 14, trail 6
  (n=20 < 100: noise, not evidence)
open:
  wifmas       cost $20.03  now $32.54 (+62.5%)  held 0.7h
last trades:
  i will win   $22.73 -> $15.75 (-30.7%)  stop  0.2h
  XTC          $22.38 -> $15.32 (-31.6%)  stop  0.2h
  Dogimus      $22.02 -> $17.53 (-20.4%)  stop  0.3h
  AVENGERS     $21.80 -> $0.25 (-98.9%)  stop  0.3h
  VIBESCHOOL   $21.80 -> $0.02 (-99.9%)  stop  0.7h
  SKLTN        $21.80 -> $24.82 (+13.9%)  trail  2.3h
  DMR          $19.72 -> $22.47 (+13.9%)  trail  1.0h
  WAVE         $19.82 -> $22.02 (+11.1%)  trail  1.2h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 22, daily_loss_limit 2

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: model | start $500.00 on 2026-12-13 22:00 UTC
================================================================
equity $461.83 (-7.6%) | cash $461.83 | open 0 | max drawdown -25.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 5 | win 1/5 (20%) | avg net -31.1% | realized $-38.17 | expectancy $-7.63/trade
exits: stop 4, trail 1
  (n=5 < 100: noise, not evidence)
last trades:
  DREAMOOR     $25.00 -> $19.02 (-23.9%)  stop  0.2h
  NORMALFIT    $24.70 -> $20.36 (-17.6%)  stop  0.5h
  Win          $24.48 -> $17.54 (-28.3%)  stop  0.2h
  VIBESCHOOL   $24.14 -> $0.02 (-99.9%)  stop  0.7h
  DMR          $22.93 -> $26.14 (+14.0%)  trail  1.0h
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 32, cs_e:bundler_high 5, cs_e:top10_high 3

CORESIGHT ARCHIVE (799 calls archived, 798 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             799   798     1.48x    33%     7%
tier 1                   144   144     1.67x    40%    10%
tier 2                   440   439     1.44x    29%     5%
tier 3                   167   167     1.36x    34%     9%
tier 5                    48    48     1.82x    42%    12%
bundler 0%               153   153     1.59x    39%     9%
bundler >0-20%           158   157     1.42x    30%     4%
bundler >20%             488   488     1.44x    32%     8%
smart money 0            216   215     1.52x    36%    10%
smart money 1-4          249   249     1.40x    27%     5%
smart money 5+           334   334     1.56x    35%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
