# TrenchLab report

Updated: 2026-12-13 05:02 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           10820
passed SCOUT         31
  killed by SCORE    0
  killed by AUDIT    13
FINAL PASS           18

top kill reasons at first sighting (a pool can have several):
  too_young                    10534
  liquidity_low                10147
  few_unique_buyers            10079
  volume_below_liquidity        7957
  sells_dominate                3157
  wash_churn                    2661
  overheated                    1121
  missing                        200
  too_old                        191
  coresight_call                  30

OUTCOMES (median price change from first sighting / first pass; 532 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   18    +2.4%   -20.1%   -47.8%   -34.9%    28%
SCOUT PASS, killed later     13    +8.5%    +0.6%   -59.1%      -      62%
KILLED (tracked)           1174    +0.2%    -3.8%   -62.3%    +1.8%    29%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      52     +0.0%       -      13%
coresight_call                 29    -52.0%       -      21%
wash_churn                     11    -31.2%       -      27%
overheated                      7    -91.3%       -     100%
too_old                         5     -0.6%    -36.3%     0%
volume_below_liquidity          5    +41.4%       -       0%
liquidity_low                   4    +10.6%       -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         7    -99.4%       -      57%
70-79      17    -23.6%    -34.9%    41%
60-69       7    -41.1%       -      29%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      140     +1.2%    -29.8%     +0.7%    29%
<15%       88    +19.6%     +0.8%     +1.6%    12%
15-30%      2     +0.4%     +1.9%       -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      136     +0.5%     -4.6%     +1.4%    28%
<20%       83    +22.3%     +6.5%   +148.9%    13%
20%+       11    -96.9%    -96.9%       -      18%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      230     +6.9%     -4.6%     +1.5%    22%
tokens analysed: 207 | helius credits today: 2655/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   18    33%     -1.5%   -13.4%   -99.8%
   -6%     20%   18    33%     -3.3%   -17.0%   -99.8%
   -6%     30%   18    33%     -2.9%   -17.0%   -99.8%
  -10%     12%   18    39%     -0.5%   -17.0%   -99.8%
  -10%     20%   18    39%     -2.3%   -18.4%   -99.8%
  -10%     30%   18    39%     -1.9%   -18.4%   -99.8%
  -15%     12%   18    39%     -5.1%   -17.8%   -99.8%
  -15%     20%   18    39%     -6.9%   -19.9%   -99.8%
  -15%     30%   18    39%     -6.5%   -19.9%   -99.8%
  -25%     12%   18    39%     -6.7%   -12.3%   -99.8%
  -25%     20%   18    44%     -6.9%   -22.8%   -99.8%
  -25%     30%   18    44%     -6.5%   -22.8%   -99.8%
  best so far: stop -10%, trail from +12% -> avg -0.5% per trade over n=18
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E
started                  12-11 17:30   12-11 17:30   12-11 17:30   12-11 17:30   12-11 17:30
equity                       $462.95       $494.82       $500.00       $594.65       $530.88
return                         -7.4%         -1.0%         +0.0%        +18.9%         +6.2%
closed trades                     10             9             0            17             3
win rate                         30%           44%             -           29%           67%
avg net / trade               -18.7%         -5.0%             -        +29.7%        +41.7%
expectancy $/trade            $-4.52        $-1.24             -        $+5.57       $+10.29
max drawdown                  -10.3%         -4.5%          0.0%        -18.5%         -4.3%
open now                           1             1             0             0             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-11 17:30 UTC
================================================================
equity $462.95 (-7.4%) | cash $431.91 | open 1 | max drawdown -10.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 10 | win 3/10 (30%) | avg net -18.7% | realized $-45.23 | expectancy $-4.52/trade
exits: stop 7, trail 2, time 1
  (n=10 < 100: noise, not evidence)
open:
  BITPENGU     cost $22.86  now $31.04 (+35.8%)  held 0.7h
last trades:
  TA           $24.28 -> $27.87 (+14.8%)  trail  0.5h
  Calypsius    $24.46 -> $16.14 (-34.0%)  stop  0.4h
  MoonPepe     $24.08 -> $4.33 (-82.0%)  stop  0.8h
  CONCENTRIC   $23.09 -> $17.34 (-24.9%)  stop  0.2h
  BEPE         $22.81 -> $19.12 (-16.2%)  stop  0.2h
  QOGE         $24.65 -> $25.43 (+3.2%)  time  24.0h
  TRUMPMAS     $22.62 -> $28.84 (+27.5%)  trail  1.2h
  BTC          $22.58 -> $18.68 (-17.3%)  stop  1.0h
signals skipped by the sizer/risk rules: already_traded_token 34, daily_loss_limit 29, cooldown_after_loss 5, max_open_positions 4

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-11 17:30 UTC
================================================================
equity $494.82 (-1.0%) | cash $464.37 | open 1 | max drawdown -4.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 9 | win 4/9 (44%) | avg net -5.0% | realized $-11.19 | expectancy $-1.24/trade
exits: stop 5, trail 4
  (n=9 < 100: noise, not evidence)
open:
  TRUMPMAS     cost $24.44  now $30.45 (+24.6%)  held 0.4h
last trades:
  TA           $24.80 -> $25.59 (+3.2%)  trail  0.8h
  Calypsius    $24.84 -> $30.03 (+20.9%)  trail  1.0h
  BEAT         $25.10 -> $26.22 (+4.5%)  trail  1.2h
  CALYPSO      $25.39 -> $29.76 (+17.2%)  trail  1.5h
  ASTRA        $25.37 -> $21.90 (-13.7%)  stop  0.2h
  ADAM         $25.20 -> $20.06 (-20.4%)  stop  1.2h
  RAGEPROMPT   $24.94 -> $19.46 (-22.0%)  stop  0.2h
  BEPE         $24.67 -> $20.13 (-18.4%)  stop  0.2h
signals skipped by the sizer/risk rules: setup_rejected:sellers_dominate_now 8, setup_rejected:lp_not_locked 4, cooldown_after_loss 1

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
equity $594.65 (+18.9%) | cash $594.65 | open 0 | max drawdown -18.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 17 | win 5/17 (29%) | avg net +29.7% | realized $+94.65 | expectancy $+5.57/trade
exits: stop 12, trail 5
  (n=17 < 100: noise, not evidence)
last trades:
  briefed      $21.81 -> $15.49 (-29.0%)  stop  0.2h
  MOPWHEEL     $21.49 -> $12.05 (-43.9%)  stop  0.3h
  QSD          $21.02 -> $30.06 (+43.0%)  trail  0.5h
  WDOG         $21.47 -> $16.18 (-24.6%)  stop  0.7h
  COUNCIL      $21.21 -> $16.50 (-22.2%)  stop  0.5h
  CONCENTRIC   $20.97 -> $198.61 (+847.1%)  trail  1.0h
  throwing     $29.85 -> $24.58 (-17.7%)  stop  0.3h
  Anticipate   $29.59 -> $32.45 (+9.7%)  trail  0.7h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 20, daily_loss_limit 1

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: model | start $500.00 on 2026-12-11 17:30 UTC
================================================================
equity $530.88 (+6.2%) | cash $530.88 | open 0 | max drawdown -4.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 3 | win 2/3 (67%) | avg net +41.7% | realized $+30.88 | expectancy $+10.29/trade
exits: trail 2, stop 1
  (n=3 < 100: noise, not evidence)
last trades:
  BEAT         $25.00 -> $61.07 (+144.3%)  trail  1.2h
  briefed      $26.80 -> $19.05 (-28.9%)  stop  0.2h
  Anticipate   $26.42 -> $28.98 (+9.7%)  trail  0.7h
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 28, cs_e:bundler_high 6, cs_e:top10_high 1

CORESIGHT ARCHIVE (800 calls archived, 800 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             800   800     1.50x    34%     8%
tier 1                   128   128     1.70x    41%     9%
tier 2                   437   437     1.46x    32%     6%
tier 3                   188   188     1.41x    33%     9%
tier 5                    47    47     1.67x    38%    11%
bundler 0%               138   138     1.62x    40%     8%
bundler >0-20%           163   163     1.42x    31%     5%
bundler >20%             499   499     1.50x    33%     8%
smart money 0            173   173     1.58x    39%     9%
smart money 1-4          254   254     1.43x    29%     6%
smart money 5+           373   373     1.56x    35%     8%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
