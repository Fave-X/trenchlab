# TrenchLab report

Updated: 2026-12-13 01:33 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           9760
passed SCOUT         26
  killed by SCORE    0
  killed by AUDIT    11
FINAL PASS           15

top kill reasons at first sighting (a pool can have several):
  too_young                     9485
  liquidity_low                 9143
  few_unique_buyers             9103
  volume_below_liquidity        7198
  sells_dominate                2849
  wash_churn                    2413
  overheated                     999
  too_old                        188
  missing                        184
  coresight_call                  28

OUTCOMES (median price change from first sighting / first pass; 479 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   15    +0.9%   -24.7%   -41.1%   -37.8%    33%
SCOUT PASS, killed later     11    +8.5%    -1.7%   -59.1%      -      64%
KILLED (tracked)           1056    +0.2%    -3.5%   -60.8%    +1.6%    29%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      44     +0.0%       -      14%
coresight_call                 27    -65.7%       -      22%
wash_churn                     10    -31.2%       -      30%
overheated                      7    -91.3%       -      86%
too_old                         5     -0.6%    -36.3%     0%
liquidity_low                   4    +10.6%       -       0%
volume_below_liquidity          2    +41.4%       -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         5    -98.8%       -      60%
70-79      13    -23.6%    -37.8%    54%
60-69       8    -41.1%       -      25%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      123     +0.8%    -23.3%     +2.2%    28%
<15%       76    +20.1%     +0.8%     +1.6%    12%
15-30%      1     +0.4%     +1.9%       -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      122     +0.4%     -3.5%     +1.6%    26%
<20%       70    +22.2%     +6.8%       -      13%
20%+        8    -96.9%    -96.9%       -      25%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      200     +6.1%     -2.3%     +1.6%    22%
tokens analysed: 178 | helius credits today: 816/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   15    27%     -4.4%   -18.1%   -99.8%
   -6%     20%   15    27%     -6.6%   -18.7%   -99.8%
   -6%     30%   15    27%     -6.6%   -18.7%   -99.8%
  -10%     12%   15    27%     -5.7%   -18.7%   -99.8%
  -10%     20%   15    27%     -7.8%   -21.0%   -99.8%
  -10%     30%   15    27%     -7.8%   -21.0%   -99.8%
  -15%     12%   15    27%    -11.2%   -21.0%   -99.8%
  -15%     20%   15    27%    -13.3%   -24.1%   -99.8%
  -15%     30%   15    27%    -13.3%   -24.1%   -99.8%
  -25%     12%   15    27%    -12.4%   -24.1%   -99.8%
  -25%     20%   15    33%    -12.6%   -28.7%   -99.8%
  -25%     30%   15    33%    -12.6%   -28.7%   -99.8%
  best so far: stop -6%, trail from +12% -> avg -4.4% per trade over n=15
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E
started                  12-11 17:30   12-11 17:30   12-11 17:30   12-11 17:30   12-11 17:30
equity                       $456.14       $493.35       $500.00       $591.80       $528.32
return                         -8.8%         -1.3%         +0.0%        +18.4%         +5.7%
closed trades                      6             8             0            16             2
win rate                         17%           50%             -           25%           50%
avg net / trade               -30.7%         -3.3%             -        +30.9%        +57.7%
expectancy $/trade            $-7.44        $-0.83             -        $+5.74       $+14.16
max drawdown                   -9.1%         -3.6%          0.0%        -18.5%         -4.3%
open now                           2             0             0             0             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-11 17:30 UTC
================================================================
equity $456.14 (-8.8%) | cash $407.89 | open 2 | max drawdown -9.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 6 | win 1/6 (17%) | avg net -30.7% | realized $-44.65 | expectancy $-7.44/trade
exits: stop 5, trail 1
  (n=6 < 100: noise, not evidence)
open:
  QOGE         cost $24.65  now $25.43 (+3.2%)  held 22.2h
  BEPE         cost $22.81  now $22.81 (+0.0%)  held 0.1h
last trades:
  PUNCH        $25.00 -> $15.46 (-38.2%)  stop  0.3h
  CALYPSO      $24.52 -> $19.65 (-19.9%)  stop  0.2h
  TA           $24.28 -> $27.87 (+14.8%)  trail  0.5h
  Calypsius    $24.46 -> $16.14 (-34.0%)  stop  0.4h
  MoonPepe     $24.08 -> $4.33 (-82.0%)  stop  0.8h
  CONCENTRIC   $23.09 -> $17.34 (-24.9%)  stop  0.2h
signals skipped by the sizer/risk rules: daily_loss_limit 29, already_traded_token 29, cooldown_after_loss 3, max_open_positions 1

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
equity $591.80 (+18.4%) | cash $591.80 | open 0 | max drawdown -18.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 16 | win 4/16 (25%) | avg net +30.9% | realized $+91.80 | expectancy $+5.74/trade
exits: stop 12, trail 4
  (n=16 < 100: noise, not evidence)
last trades:
  WIPEOUT      $22.53 -> $8.00 (-64.5%)  stop  0.3h
  briefed      $21.81 -> $15.49 (-29.0%)  stop  0.2h
  MOPWHEEL     $21.49 -> $12.05 (-43.9%)  stop  0.3h
  QSD          $21.02 -> $30.06 (+43.0%)  trail  0.5h
  WDOG         $21.47 -> $16.18 (-24.6%)  stop  0.7h
  COUNCIL      $21.21 -> $16.50 (-22.2%)  stop  0.5h
  CONCENTRIC   $20.97 -> $198.61 (+847.1%)  trail  1.0h
  throwing     $29.85 -> $24.58 (-17.7%)  stop  0.3h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 18, daily_loss_limit 1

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
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 26, cs_e:bundler_high 6, cs_e:top10_high 1

CORESIGHT ARCHIVE (797 calls archived, 797 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             797   797     1.50x    34%     8%
tier 1                   127   127     1.71x    42%     9%
tier 2                   435   435     1.46x    31%     6%
tier 3                   188   188     1.41x    33%     9%
tier 5                    47    47     1.67x    38%    11%
bundler 0%               137   137     1.65x    40%     8%
bundler >0-20%           161   161     1.42x    30%     5%
bundler >20%             499   499     1.50x    33%     8%
smart money 0            171   171     1.58x    39%     9%
smart money 1-4          253   253     1.43x    29%     6%
smart money 5+           373   373     1.56x    35%     8%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
