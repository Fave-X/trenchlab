# TrenchLab report

Updated: 2026-12-12 15:42 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           6803
passed SCOUT         19
  killed by SCORE    0
  killed by AUDIT    8
FINAL PASS           11

top kill reasons at first sighting (a pool can have several):
  too_young                     6595
  liquidity_low                 6343
  few_unique_buyers             6326
  volume_below_liquidity        4949
  sells_dominate                2030
  wash_churn                    1751
  overheated                     700
  too_old                        146
  missing                        117
  coresight_call                  21

OUTCOMES (median price change from first sighting / first pass; 333 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   11    +2.4%   -15.5%   -42.9%      -      36%
SCOUT PASS, killed later      8    +9.0%   +11.6%   -12.4%      -      50%
KILLED (tracked)            770    +0.1%    -3.5%   -30.0%      -      27%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      36     +0.0%       -      14%
coresight_call                 20    -65.7%       -      20%
wash_churn                      8    -31.2%       -      38%
too_old                         4    -15.2%       -       0%
liquidity_low                   3     -7.3%       -       0%
overheated                      3    -99.4%       -      67%
volume_below_liquidity          2    +41.4%       -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         4     -7.1%       -      50%
70-79      10    -14.5%       -      40%
60-69       5    -40.9%       -      40%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none       90     +0.4%     -5.3%       -      27%
<15%       61    +21.3%     +0.8%       -      13%
15-30%      2     +4.2%    +11.9%       -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none       91     +0.3%     -0.2%       -      24%
<20%       55    +22.4%     +6.5%       -      15%
20%+        7    -44.5%    +12.1%       -      29%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      153     +2.6%     -0.1%       -      21%
tokens analysed: 134 | helius credits today: 6016/25000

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
equity                       $461.89       $498.83       $500.00       $427.05       $528.32
return                         -7.6%         -0.2%         +0.0%        -14.6%         +5.7%
closed trades                      5             7             0            10             2
win rate                         20%           57%             -           20%           50%
avg net / trade               -31.9%         -0.6%             -        -28.7%        +57.7%
expectancy $/trade            $-7.78        $-0.17             -        $-7.02       $+14.16
max drawdown                   -7.9%         -2.6%          0.0%        -17.0%         -4.3%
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
  QOGE         cost $24.65  now $25.43 (+3.2%)  held 12.4h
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
equity $427.05 (-14.6%) | cash $408.34 | open 1 | max drawdown -17.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 10 | win 2/10 (20%) | avg net -28.7% | realized $-70.17 | expectancy $-7.02/trade
exits: stop 8, trail 2
  (n=10 < 100: noise, not evidence)
open:
  MOPWHEEL     cost $21.49  now $18.71 (-12.9%)  held 0.2h
last trades:
  KEYSTONE     $23.23 -> $10.99 (-52.7%)  stop  0.2h
  FIPUNCH      $23.23 -> $0.38 (-98.4%)  stop  1.3h
  ASTRA        $21.48 -> $22.14 (+3.1%)  trail  0.8h
  BEAT         $21.51 -> $52.54 (+144.3%)  trail  1.2h
  MM           $23.06 -> $16.29 (-29.4%)  stop  0.2h
  ignite       $22.72 -> $18.90 (-16.8%)  stop  0.7h
  WIPEOUT      $22.53 -> $8.00 (-64.5%)  stop  0.3h
  briefed      $21.81 -> $15.49 (-29.0%)  stop  0.2h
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
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 19, cs_e:bundler_high 4, cs_e:top10_high 1

CORESIGHT ARCHIVE (787 calls archived, 787 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             787   787     1.50x    34%     7%
tier 1                   124   124     1.70x    41%     9%
tier 2                   429   429     1.47x    32%     6%
tier 3                   187   187     1.41x    33%     9%
tier 5                    47    47     1.79x    38%    11%
bundler 0%               134   134     1.62x    40%     8%
bundler >0-20%           160   160     1.43x    31%     5%
bundler >20%             493   493     1.50x    33%     8%
smart money 0            165   165     1.55x    38%     9%
smart money 1-4          249   249     1.43x    29%     6%
smart money 5+           373   373     1.56x    35%     8%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
