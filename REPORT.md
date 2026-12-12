# TrenchLab report

Updated: 2026-12-12 23:52 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           9281
passed SCOUT         23
  killed by SCORE    0
  killed by AUDIT    10
FINAL PASS           13

top kill reasons at first sighting (a pool can have several):
  too_young                     9021
  liquidity_low                 8686
  few_unique_buyers             8665
  volume_below_liquidity        6856
  sells_dominate                2718
  wash_churn                    2293
  overheated                     944
  missing                        179
  too_old                        178
  coresight_call                  26

OUTCOMES (median price change from first sighting / first pass; 461 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   13    +1.6%   -20.1%   -47.8%   -37.8%    38%
SCOUT PASS, killed later     10    +8.8%   +11.6%   -59.1%      -      70%
KILLED (tracked)           1016    +0.1%    -3.4%   -58.6%    +1.7%    29%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      43     +0.0%       -      14%
coresight_call                 25    -65.7%       -      24%
wash_churn                     10    -31.2%       -      30%
overheated                      6    -92.1%       -      83%
too_old                         5     -0.6%    -36.3%     0%
liquidity_low                   4    +10.6%       -       0%
volume_below_liquidity          2    +41.4%       -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         5    -98.8%       -      60%
70-79      12    -23.6%    -37.8%    58%
60-69       6    -47.8%       -      33%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      116     +0.6%    -22.9%     +2.2%    28%
<15%       71    +20.6%     +0.8%     +1.6%    13%
15-30%      1     +0.4%     +1.9%       -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      114     +0.3%     -2.1%     +1.6%    27%
<20%       66    +22.2%     +6.8%       -      14%
20%+        8    -96.9%    -96.9%       -      25%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      188     +6.1%     -1.2%     +1.6%    22%
tokens analysed: 166 | helius credits today: 8034/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   13    31%     -1.3%   -16.0%   -99.8%
   -6%     20%   13    31%     -3.7%   -18.1%   -99.8%
   -6%     30%   13    31%     -3.7%   -18.1%   -99.8%
  -10%     12%   13    31%     -2.7%   -18.1%   -99.8%
  -10%     20%   13    31%     -5.2%   -18.7%   -99.8%
  -10%     30%   13    31%     -5.2%   -18.7%   -99.8%
  -15%     12%   13    31%     -9.1%   -18.7%   -99.8%
  -15%     20%   13    31%    -11.5%   -21.0%   -99.8%
  -15%     30%   13    31%    -11.5%   -21.0%   -99.8%
  -25%     12%   13    31%     -9.3%   -17.0%   -99.8%
  -25%     20%   13    38%     -9.5%   -28.7%   -99.8%
  -25%     30%   13    38%     -9.5%   -28.7%   -99.8%
  best so far: stop -6%, trail from +12% -> avg -1.3% per trade over n=13
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E
started                  12-11 17:30   12-11 17:30   12-11 17:30   12-11 17:30   12-11 17:30
equity                       $461.89       $493.35       $500.00       $594.53       $528.32
return                         -7.6%         -1.3%         +0.0%        +18.9%         +5.7%
closed trades                      5             8             0            15             2
win rate                         20%           50%             -           27%           50%
avg net / trade               -31.9%         -3.3%             -        +34.2%        +57.7%
expectancy $/trade            $-7.78        $-0.83             -        $+6.47       $+14.16
max drawdown                   -7.9%         -3.6%          0.0%        -18.5%         -4.3%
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
  QOGE         cost $24.65  now $25.43 (+3.2%)  held 20.5h
last trades:
  PUNCH        $25.00 -> $15.46 (-38.2%)  stop  0.3h
  CALYPSO      $24.52 -> $19.65 (-19.9%)  stop  0.2h
  TA           $24.28 -> $27.87 (+14.8%)  trail  0.5h
  Calypsius    $24.46 -> $16.14 (-34.0%)  stop  0.4h
  MoonPepe     $24.08 -> $4.33 (-82.0%)  stop  0.8h
signals skipped by the sizer/risk rules: daily_loss_limit 29, already_traded_token 29, cooldown_after_loss 2, max_open_positions 1

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-11 17:30 UTC
================================================================
equity $493.35 (-1.3%) | cash $493.35 | open 0 | max drawdown -3.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 8 | win 4/8 (50%) | avg net -3.3% | realized $-6.65 | expectancy $-0.83/trade
exits: stop 4, trail 4
  (n=8 < 100: noise, not evidence)
last trades:
  TRUMP        $25.00 -> $20.98 (-16.1%)  stop  0.2h
  TA           $24.80 -> $25.59 (+3.2%)  trail  0.8h
  Calypsius    $24.84 -> $30.03 (+20.9%)  trail  1.0h
  BEAT         $25.10 -> $26.22 (+4.5%)  trail  1.2h
  CALYPSO      $25.39 -> $29.76 (+17.2%)  trail  1.5h
  ASTRA        $25.37 -> $21.90 (-13.7%)  stop  0.2h
  ADAM         $25.20 -> $20.06 (-20.4%)  stop  1.2h
  RAGEPROMPT   $24.94 -> $19.46 (-22.0%)  stop  0.2h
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
equity $594.53 (+18.9%) | cash $567.22 | open 1 | max drawdown -18.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 15 | win 4/15 (27%) | avg net +34.2% | realized $+97.07 | expectancy $+6.47/trade
exits: stop 11, trail 4
  (n=15 < 100: noise, not evidence)
open:
  throwing     cost $29.85  now $27.31 (-8.5%)  held 0.2h
last trades:
  ignite       $22.72 -> $18.90 (-16.8%)  stop  0.7h
  WIPEOUT      $22.53 -> $8.00 (-64.5%)  stop  0.3h
  briefed      $21.81 -> $15.49 (-29.0%)  stop  0.2h
  MOPWHEEL     $21.49 -> $12.05 (-43.9%)  stop  0.3h
  QSD          $21.02 -> $30.06 (+43.0%)  trail  0.5h
  WDOG         $21.47 -> $16.18 (-24.6%)  stop  0.7h
  COUNCIL      $21.21 -> $16.50 (-22.2%)  stop  0.5h
  CONCENTRIC   $20.97 -> $198.61 (+847.1%)  trail  1.0h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 16, daily_loss_limit 1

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
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 24, cs_e:bundler_high 6, cs_e:top10_high 1

CORESIGHT ARCHIVE (794 calls archived, 793 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             794   793     1.50x    34%     8%
tier 1                   125   125     1.71x    42%     9%
tier 2                   434   433     1.47x    32%     6%
tier 3                   188   188     1.41x    33%     9%
tier 5                    47    47     1.67x    38%    11%
bundler 0%               135   135     1.65x    40%     8%
bundler >0-20%           161   161     1.42x    30%     5%
bundler >20%             498   497     1.50x    33%     8%
smart money 0            169   169     1.58x    38%     9%
smart money 1-4          252   251     1.43x    29%     6%
smart money 5+           373   373     1.56x    35%     8%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
