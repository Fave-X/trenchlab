# TrenchLab report

Updated: 2026-12-12 18:21 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           7565
passed SCOUT         20
  killed by SCORE    0
  killed by AUDIT    9
FINAL PASS           11

top kill reasons at first sighting (a pool can have several):
  too_young                     7339
  liquidity_low                 7055
  few_unique_buyers             7040
  volume_below_liquidity        5529
  sells_dominate                2221
  wash_churn                    1910
  overheated                     777
  too_old                        158
  missing                        145
  coresight_call                  22

OUTCOMES (median price change from first sighting / first pass; 357 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   11    +2.4%   -15.5%   -47.8%      -      36%
SCOUT PASS, killed later      9    +9.0%   +11.8%   -12.4%      -      56%
KILLED (tracked)            846    +0.1%    -3.3%   -51.9%    +3.0%    28%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      36     +0.0%       -      17%
coresight_call                 21    -68.3%       -      29%
wash_churn                      8    -31.2%       -      38%
overheated                      5    -99.4%       -      40%
too_old                         4    -15.2%    -36.3%     0%
liquidity_low                   4     -7.3%       -       0%
volume_below_liquidity          2    +41.4%       -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         4     -7.1%       -      50%
70-79      11    -14.5%       -      45%
60-69       5    -47.8%       -      40%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      100     +0.6%    -22.9%    -36.3%    26%
<15%       64    +20.6%     +2.1%     +1.6%    14%
15-30%      1     +0.4%     +1.9%       -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none       99     +0.3%     -0.7%    -17.4%    24%
<20%       60    +22.2%     +6.8%       -      15%
20%+        6    -96.9%    -96.9%       -      33%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      165     +3.4%     -0.4%    -17.4%    21%
tokens analysed: 145 | helius credits today: 6786/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   11    36%     +0.9%   -18.1%   -99.8%
   -6%     20%   11    36%     -2.0%   -18.7%   -99.8%
   -6%     30%   11    36%     -2.0%   -18.7%   -99.8%
  -10%     12%   11    36%     +0.9%   -18.1%   -99.8%
  -10%     20%   11    36%     -2.0%   -18.7%   -99.8%
  -10%     30%   11    36%     -2.0%   -18.7%   -99.8%
  -15%     12%   11    36%     +1.0%   -17.0%   -99.8%
  -15%     20%   11    36%     -1.9%   -18.7%   -99.8%
  -15%     30%   11    36%     -1.9%   -18.7%   -99.8%
  -25%     12%   11    36%     +0.7%    -7.6%   -99.8%
  -25%     20%   11    45%     +0.4%   -17.0%   -99.8%
  -25%     30%   11    45%     +0.4%   -17.0%   -99.8%
  best so far: stop -15%, trail from +12% -> avg +1.0% per trade over n=11
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E
started                  12-11 17:30   12-11 17:30   12-11 17:30   12-11 17:30   12-11 17:30
equity                       $461.89       $498.83       $500.00       $433.35       $528.32
return                         -7.6%         -0.2%         +0.0%        -13.3%         +5.7%
closed trades                      5             7             0            12             2
win rate                         20%           57%             -           25%           50%
avg net / trade               -31.9%         -0.6%             -        -24.0%        +57.7%
expectancy $/trade            $-7.78        $-0.17             -        $-5.88       $+14.16
max drawdown                   -7.9%         -2.6%          0.0%        -18.3%         -4.3%
open now                           1             0             0             1             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-11 17:30 UTC
================================================================
equity $461.89 (-7.6%) | cash $436.45 | open 1 | max drawdown -7.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 5 | win 1/5 (20%) | avg net -31.9% | realized $-38.90 | expectancy $-7.78/trade
exits: stop 4, trail 1
  (n=5 < 100: noise, not evidence)
open:
  QOGE         cost $24.65  now $25.43 (+3.2%)  held 15.0h
last trades:
  PUNCH        $25.00 -> $15.46 (-38.2%)  stop  0.3h
  CALYPSO      $24.52 -> $19.65 (-19.9%)  stop  0.2h
  TA           $24.28 -> $27.87 (+14.8%)  trail  0.5h
  Calypsius    $24.46 -> $16.14 (-34.0%)  stop  0.4h
  MoonPepe     $24.08 -> $4.33 (-82.0%)  stop  0.8h
signals skipped by the sizer/risk rules: already_traded_token 29, daily_loss_limit 27, cooldown_after_loss 2, max_open_positions 1

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-11 17:30 UTC
================================================================
equity $498.83 (-0.2%) | cash $498.83 | open 0 | max drawdown -2.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 7 | win 4/7 (57%) | avg net -0.6% | realized $-1.17 | expectancy $-0.17/trade
exits: trail 4, stop 3
  (n=7 < 100: noise, not evidence)
last trades:
  TRUMP        $25.00 -> $20.98 (-16.1%)  stop  0.2h
  TA           $24.80 -> $25.59 (+3.2%)  trail  0.8h
  Calypsius    $24.84 -> $30.03 (+20.9%)  trail  1.0h
  BEAT         $25.10 -> $26.22 (+4.5%)  trail  1.2h
  CALYPSO      $25.39 -> $29.76 (+17.2%)  trail  1.5h
  ASTRA        $25.37 -> $21.90 (-13.7%)  stop  0.2h
  ADAM         $25.20 -> $20.06 (-20.4%)  stop  1.2h
signals skipped by the sizer/risk rules: setup_rejected:sellers_dominate_now 8, setup_rejected:lp_not_locked 3

================================================================
PAPER BOOK C: copy-trading watched wallets (30s delay, mirror exits)
  pricing: - | start $500.00 on 2026-12-11 17:30 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)

BOOK C per wallet  (watching 3 wallets, 0 wallet trades seen)
  no copied trades yet

================================================================
PAPER BOOK D: CoreSight alerts (raw, 15m Starter delay)
  pricing: model | start $500.00 on 2026-12-11 17:30 UTC
================================================================
equity $433.35 (-13.3%) | cash $407.96 | open 1 | max drawdown -18.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 12 | win 3/12 (25%) | avg net -24.0% | realized $-70.57 | expectancy $-5.88/trade
exits: stop 9, trail 3
  (n=12 < 100: noise, not evidence)
open:
  WDOG         cost $21.47  now $25.39 (+18.3%)  held 0.2h
last trades:
  ASTRA        $21.48 -> $22.14 (+3.1%)  trail  0.8h
  BEAT         $21.51 -> $52.54 (+144.3%)  trail  1.2h
  MM           $23.06 -> $16.29 (-29.4%)  stop  0.2h
  ignite       $22.72 -> $18.90 (-16.8%)  stop  0.7h
  WIPEOUT      $22.53 -> $8.00 (-64.5%)  stop  0.3h
  briefed      $21.81 -> $15.49 (-29.0%)  stop  0.2h
  MOPWHEEL     $21.49 -> $12.05 (-43.9%)  stop  0.3h
  QSD          $21.02 -> $30.06 (+43.0%)  trail  0.5h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 14, daily_loss_limit 1

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: model | start $500.00 on 2026-12-11 17:30 UTC
================================================================
equity $528.32 (+5.7%) | cash $528.32 | open 0 | max drawdown -4.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 2 | win 1/2 (50%) | avg net +57.7% | realized $+28.32 | expectancy $+14.16/trade
exits: trail 1, stop 1
  (n=2 < 100: noise, not evidence)
last trades:
  BEAT         $25.00 -> $61.07 (+144.3%)  trail  1.2h
  briefed      $26.80 -> $19.05 (-28.9%)  stop  0.2h
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 20, cs_e:bundler_high 5, cs_e:top10_high 1

CORESIGHT ARCHIVE (789 calls archived, 789 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             789   789     1.50x    34%     7%
tier 1                   124   124     1.73x    42%     9%
tier 2                   431   431     1.47x    32%     6%
tier 3                   187   187     1.41x    33%     9%
tier 5                    47    47     1.67x    38%    11%
bundler 0%               134   134     1.66x    40%     8%
bundler >0-20%           161   161     1.42x    30%     5%
bundler >20%             494   494     1.50x    33%     8%
smart money 0            166   166     1.58x    39%     9%
smart money 1-4          250   250     1.43x    29%     6%
smart money 5+           373   373     1.56x    35%     8%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
