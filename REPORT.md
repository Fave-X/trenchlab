# TrenchLab report

Updated: 2026-12-13 09:52 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           12309
passed SCOUT         34
  killed by SCORE    0
  killed by AUDIT    15
FINAL PASS           19

top kill reasons at first sighting (a pool can have several):
  too_young                    12002
  liquidity_low                11556
  few_unique_buyers            11459
  volume_below_liquidity        8979
  sells_dominate                3594
  wash_churn                    3049
  overheated                    1284
  too_old                        210
  missing                        207
  coresight_call                  31

OUTCOMES (median price change from first sighting / first pass; 629 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   19    +2.4%   -20.1%   -80.9%   -34.9%    47%
SCOUT PASS, killed later     15    +8.5%    +0.6%   -98.8%      -      67%
KILLED (tracked)           1367    +0.5%    -3.5%   -65.1%    +1.5%    30%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      61    -67.2%       -      20%
coresight_call                 30    -40.9%       -      20%
wash_churn                     11    +14.8%       -      27%
overheated                      7    -90.5%       -     100%
too_old                         5     -0.6%    -36.3%     0%
volume_below_liquidity          5    +10.4%       -       0%
liquidity_low                   4    +10.6%       -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         7    -99.7%       -      71%
70-79      20    -99.5%    -34.9%    55%
60-69       7    -47.8%       -      43%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      162     +2.6%    -34.4%     +1.4%    30%
<15%       93    +20.6%     +0.2%     +1.6%    17%
15-30%      2     +1.4%     +9.4%       -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      155     +0.6%    -14.8%     +1.5%    30%
<20%       90    +22.4%    -26.9%   +148.9%    19%
20%+       12    -47.2%    -42.4%       -      17%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      257     +7.7%    -14.8%     +1.6%    25%
tokens analysed: 234 | helius credits today: 4512/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   19    32%     -2.4%   -16.0%   -99.8%
   -6%     20%   19    32%     -4.1%   -18.1%   -99.8%
   -6%     30%   19    32%     -3.7%   -18.1%   -99.8%
  -10%     12%   19    37%     -1.5%   -18.1%   -99.8%
  -10%     20%   19    37%     -3.2%   -18.7%   -99.8%
  -10%     30%   19    37%     -2.8%   -18.7%   -99.8%
  -15%     12%   19    37%     -5.8%   -18.7%   -99.8%
  -15%     20%   19    37%     -7.5%   -19.0%   -99.8%
  -15%     30%   19    37%     -7.1%   -19.0%   -99.8%
  -25%     12%   19    37%     -7.3%   -17.0%   -99.8%
  -25%     20%   19    42%     -7.5%   -19.0%   -99.8%
  -25%     30%   19    42%     -7.1%   -19.0%   -99.8%
  best so far: stop -10%, trail from +12% -> avg -1.5% per trade over n=19
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E
started                  12-11 17:30   12-11 17:30   12-11 17:30   12-11 17:30   12-11 17:30
equity                       $451.59       $469.43       $500.00       $599.08       $534.84
return                         -9.7%         -6.1%         +0.0%        +19.8%         +7.0%
closed trades                     12            10             0            17             3
win rate                         33%           40%             -           29%           67%
avg net / trade               -16.7%        -12.4%             -        +29.7%        +41.7%
expectancy $/trade            $-4.03        $-3.06             -        $+5.57       $+10.29
max drawdown                  -10.3%         -8.3%          0.0%        -18.5%         -4.3%
open now                           0             0             0             1             1
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-11 17:30 UTC
================================================================
equity $451.59 (-9.7%) | cash $451.59 | open 0 | max drawdown -10.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 12 | win 4/12 (33%) | avg net -16.7% | realized $-48.41 | expectancy $-4.03/trade
exits: stop 8, trail 3, time 1
  (n=12 < 100: noise, not evidence)
last trades:
  MoonPepe     $24.08 -> $4.33 (-82.0%)  stop  0.8h
  CONCENTRIC   $23.09 -> $17.34 (-24.9%)  stop  0.2h
  BEPE         $22.81 -> $19.12 (-16.2%)  stop  0.2h
  QOGE         $24.65 -> $25.43 (+3.2%)  time  24.0h
  TRUMPMAS     $22.62 -> $28.84 (+27.5%)  trail  1.2h
  BTC          $22.58 -> $18.68 (-17.3%)  stop  1.0h
  BITPENGU     $22.86 -> $23.77 (+4.0%)  trail  0.8h
  PULSE        $22.78 -> $18.69 (-18.0%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 37, daily_loss_limit 29, cooldown_after_loss 5, max_open_positions 4

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-11 17:30 UTC
================================================================
equity $469.43 (-6.1%) | cash $469.43 | open 0 | max drawdown -8.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 10 | win 4/10 (40%) | avg net -12.4% | realized $-30.57 | expectancy $-3.06/trade
exits: stop 6, trail 4
  (n=10 < 100: noise, not evidence)
last trades:
  Calypsius    $24.84 -> $30.03 (+20.9%)  trail  1.0h
  BEAT         $25.10 -> $26.22 (+4.5%)  trail  1.2h
  CALYPSO      $25.39 -> $29.76 (+17.2%)  trail  1.5h
  ASTRA        $25.37 -> $21.90 (-13.7%)  stop  0.2h
  ADAM         $25.20 -> $20.06 (-20.4%)  stop  1.2h
  RAGEPROMPT   $24.94 -> $19.46 (-22.0%)  stop  0.2h
  BEPE         $24.67 -> $20.13 (-18.4%)  stop  0.2h
  TRUMPMAS     $24.44 -> $5.06 (-79.3%)  stop  0.7h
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
equity $599.08 (+19.8%) | cash $564.92 | open 1 | max drawdown -18.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 17 | win 5/17 (29%) | avg net +29.7% | realized $+94.65 | expectancy $+5.57/trade
exits: stop 12, trail 5
  (n=17 < 100: noise, not evidence)
open:
  Uni          cost $29.73  now $34.15 (+14.9%)  held 0.2h
last trades:
  briefed      $21.81 -> $15.49 (-29.0%)  stop  0.2h
  MOPWHEEL     $21.49 -> $12.05 (-43.9%)  stop  0.3h
  QSD          $21.02 -> $30.06 (+43.0%)  trail  0.5h
  WDOG         $21.47 -> $16.18 (-24.6%)  stop  0.7h
  COUNCIL      $21.21 -> $16.50 (-22.2%)  stop  0.5h
  CONCENTRIC   $20.97 -> $198.61 (+847.1%)  trail  1.0h
  throwing     $29.85 -> $24.58 (-17.7%)  stop  0.3h
  Anticipate   $29.59 -> $32.45 (+9.7%)  trail  0.7h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 21, daily_loss_limit 1

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: model | start $500.00 on 2026-12-11 17:30 UTC
================================================================
equity $534.84 (+7.0%) | cash $504.34 | open 1 | max drawdown -4.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 3 | win 2/3 (67%) | avg net +41.7% | realized $+30.88 | expectancy $+10.29/trade
exits: trail 2, stop 1
  (n=3 < 100: noise, not evidence)
open:
  Uni          cost $26.54  now $30.50 (+14.9%)  held 0.2h
last trades:
  BEAT         $25.00 -> $61.07 (+144.3%)  trail  1.2h
  briefed      $26.80 -> $19.05 (-28.9%)  stop  0.2h
  Anticipate   $26.42 -> $28.98 (+9.7%)  trail  0.7h
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 29, cs_e:bundler_high 6, cs_e:top10_high 1

CORESIGHT ARCHIVE (804 calls archived, 804 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             804   804     1.50x    34%     7%
tier 1                   129   129     1.70x    41%     9%
tier 2                   438   438     1.47x    32%     6%
tier 3                   189   189     1.41x    33%     9%
tier 5                    48    48     1.73x    40%    10%
bundler 0%               139   139     1.65x    40%     8%
bundler >0-20%           163   163     1.42x    31%     5%
bundler >20%             502   502     1.50x    33%     8%
smart money 0            174   174     1.58x    39%     9%
smart money 1-4          257   257     1.43x    29%     5%
smart money 5+           373   373     1.56x    35%     8%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
