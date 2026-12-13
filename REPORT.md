# TrenchLab report

Updated: 2026-12-13 19:02 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           14939
passed SCOUT         37
  killed by SCORE    1
  killed by AUDIT    16
FINAL PASS           20

top kill reasons at first sighting (a pool can have several):
  too_young                    14586
  liquidity_low                14036
  few_unique_buyers            13921
  volume_below_liquidity       10916
  sells_dominate                4328
  wash_churn                    3656
  overheated                    1568
  missing                        260
  too_old                        240
  coresight_call                  32

OUTCOMES (median price change from first sighting / first pass; 762 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   20    +1.6%   -17.7%   -62.3%   -49.6%    50%
SCOUT PASS, killed later     17    +9.0%    +0.6%   -19.5%      -      65%
KILLED (tracked)           1694    +1.4%    -2.6%   -62.7%    +1.5%    29%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      68    -59.3%       -      22%
coresight_call                 31    -40.9%       -      19%
wash_churn                     14    +17.0%   +111.3%    21%
overheated                      8    -90.3%       -     100%
volume_below_liquidity          7    +11.1%       -      14%
too_old                         6     -0.6%    -36.3%    17%
liquidity_low                   4    +10.6%    +27.1%     0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         9    -99.3%       -      56%
70-79      20    -40.6%    -34.9%    65%
60-69       8    -47.8%    -64.2%    38%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      189     +0.9%    -30.1%     -0.1%    33%
<15%      109    +19.7%     +3.4%     +1.7%    18%
15-30%      2     +1.4%     +9.4%       -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      180     +0.4%    -11.3%     +1.3%    33%
<20%      106    +22.3%     +6.5%   +130.1%    20%
20%+       14     +1.0%    +14.5%       -      14%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      300     +6.0%     -4.6%     +1.5%    27%
tokens analysed: 276 | helius credits today: 7181/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   20    30%     -2.4%   -13.4%   -99.8%
   -6%     20%   20    30%     -4.0%   -17.0%   -99.8%
   -6%     30%   20    30%     -3.6%   -17.0%   -99.8%
  -10%     12%   20    35%     -1.5%   -17.0%   -99.8%
  -10%     20%   20    35%     -3.1%   -18.4%   -99.8%
  -10%     30%   20    35%     -2.7%   -18.4%   -99.8%
  -15%     12%   20    35%     -5.6%   -17.8%   -99.8%
  -15%     20%   20    35%     -7.2%   -18.8%   -99.8%
  -15%     30%   20    35%     -6.8%   -18.8%   -99.8%
  -25%     12%   20    35%     -7.9%   -12.3%   -99.8%
  -25%     20%   20    40%     -8.0%   -22.8%   -99.8%
  -25%     30%   20    40%     -7.7%   -22.8%   -99.8%
  best so far: stop -10%, trail from +12% -> avg -1.5% per trade over n=20
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E
started                  12-11 17:30   12-11 17:30   12-11 17:30   12-11 17:30   12-11 17:30
equity                       $451.58       $469.43       $500.00       $534.81       $500.04
return                         -9.7%         -6.1%         +0.0%         +7.0%         +0.0%
closed trades                     12            10             0            21             5
win rate                         33%           40%             -           24%           40%
avg net / trade               -16.7%        -12.4%             -        +14.2%         +1.6%
expectancy $/trade            $-4.03        $-3.06             -        $+1.66        $+0.01
max drawdown                  -10.3%         -8.3%          0.0%        -18.5%         -9.5%
open now                           1             0             0             0             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-11 17:30 UTC
================================================================
equity $451.58 (-9.7%) | cash $429.01 | open 1 | max drawdown -10.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 12 | win 4/12 (33%) | avg net -16.7% | realized $-48.41 | expectancy $-4.03/trade
exits: stop 8, trail 3, time 1
  (n=12 < 100: noise, not evidence)
open:
  ORDILINK     cost $22.58  now $22.57 (-0.0%)  held 0.2h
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
signals skipped by the sizer/risk rules: setup_rejected:sellers_dominate_now 8, setup_rejected:lp_not_locked 7, setup_rejected:dumping_now 3, setup_rejected:unknown:rugcheck_no_report 1, cooldown_after_loss 1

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
equity $534.81 (+7.0%) | cash $534.81 | open 0 | max drawdown -18.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 21 | win 5/21 (24%) | avg net +14.2% | realized $+34.81 | expectancy $+1.66/trade
exits: stop 15, trail 6
  (n=21 < 100: noise, not evidence)
last trades:
  COUNCIL      $21.21 -> $16.50 (-22.2%)  stop  0.5h
  CONCENTRIC   $20.97 -> $198.61 (+847.1%)  trail  1.0h
  throwing     $29.85 -> $24.58 (-17.7%)  stop  0.3h
  Anticipate   $29.59 -> $32.45 (+9.7%)  trail  0.7h
  Uni          $29.73 -> $0.63 (-97.9%)  stop  0.3h
  FUCKOFF      $28.28 -> $26.84 (-5.1%)  trail  0.5h
  JEMO         $28.21 -> $4.35 (-84.6%)  stop  0.2h
  deFLOP       $28.21 -> $22.77 (-19.3%)  stop  0.3h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 24, daily_loss_limit 1

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: model | start $500.00 on 2026-12-11 17:30 UTC
================================================================
equity $500.04 (+0.0%) | cash $500.04 | open 0 | max drawdown -9.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 5 | win 2/5 (40%) | avg net +1.6% | realized $+0.04 | expectancy $+0.01/trade
exits: stop 3, trail 2
  (n=5 < 100: noise, not evidence)
last trades:
  BEAT         $25.00 -> $61.07 (+144.3%)  trail  1.2h
  briefed      $26.80 -> $19.05 (-28.9%)  stop  0.2h
  Anticipate   $26.42 -> $28.98 (+9.7%)  trail  0.7h
  Uni          $26.54 -> $0.56 (-97.9%)  stop  0.3h
  deFLOP       $25.24 -> $20.38 (-19.3%)  stop  0.3h
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 32, cs_e:bundler_high 8, cs_e:top10_high 1

CORESIGHT ARCHIVE (812 calls archived, 812 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             812   812     1.50x    34%     7%
tier 1                   130   130     1.71x    42%     8%
tier 2                   444   444     1.47x    31%     6%
tier 3                   189   189     1.41x    33%     9%
tier 5                    49    49     1.67x    39%    10%
bundler 0%               140   140     1.66x    40%     8%
bundler >0-20%           164   164     1.43x    30%     5%
bundler >20%             508   508     1.49x    33%     8%
smart money 0            182   182     1.57x    38%     9%
smart money 1-4          257   257     1.43x    29%     5%
smart money 5+           373   373     1.56x    35%     8%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
