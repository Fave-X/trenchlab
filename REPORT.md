# TrenchLab report

Updated: 2026-12-13 02:32 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           10058
passed SCOUT         27
  killed by SCORE    0
  killed by AUDIT    11
FINAL PASS           16

top kill reasons at first sighting (a pool can have several):
  too_young                     9776
  liquidity_low                 9422
  few_unique_buyers             9375
  volume_below_liquidity        7409
  sells_dominate                2924
  wash_churn                    2491
  overheated                    1036
  too_old                        190
  missing                        186
  coresight_call                  30

OUTCOMES (median price change from first sighting / first pass; 499 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   16    +0.9%   -25.8%   -41.1%   -34.9%    31%
SCOUT PASS, killed later     11    +8.5%    -1.7%   -59.1%      -      64%
KILLED (tracked)           1095    +0.2%    -3.4%   -62.3%    +1.8%    29%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      47     +0.0%       -      15%
coresight_call                 29    -65.7%       -      21%
wash_churn                     10    -31.2%       -      30%
overheated                      7    -91.3%       -     100%
too_old                         5     -0.6%    -36.3%     0%
liquidity_low                   4    +10.6%       -       0%
volume_below_liquidity          4    +41.4%       -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         5    -98.8%       -      60%
70-79      15    -23.6%    -34.9%    47%
60-69       7    -41.1%       -      29%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      128     +0.7%    -23.3%     +1.4%    28%
<15%       81    +20.1%     +0.8%     +1.6%    14%
15-30%      1     +0.4%     +1.9%       -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      126     +0.4%     -3.5%     +1.5%    27%
<20%       75    +22.3%     +6.8%   +148.9%    15%
20%+        9    -96.9%    -96.9%       -      22%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      210     +6.0%     -2.3%     +1.6%    22%
tokens analysed: 188 | helius credits today: 1465/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   16    31%     -3.2%   -17.0%   -99.8%
   -6%     20%   16    31%     -5.2%   -18.4%   -99.8%
   -6%     30%   16    31%     -5.2%   -18.4%   -99.8%
  -10%     12%   16    31%     -4.3%   -18.4%   -99.8%
  -10%     20%   16    31%     -6.3%   -19.9%   -99.8%
  -10%     30%   16    31%     -6.3%   -19.9%   -99.8%
  -15%     12%   16    31%     -9.5%   -19.9%   -99.8%
  -15%     20%   16    31%    -11.5%   -22.6%   -99.8%
  -15%     30%   16    31%    -11.5%   -22.6%   -99.8%
  -25%     12%   16    31%    -11.3%   -22.8%   -99.8%
  -25%     20%   16    38%    -11.5%   -31.7%   -99.8%
  -25%     30%   16    38%    -11.5%   -31.7%   -99.8%
  best so far: stop -6%, trail from +12% -> avg -3.2% per trade over n=16
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E
started                  12-11 17:30   12-11 17:30   12-11 17:30   12-11 17:30   12-11 17:30
equity                       $452.45       $493.35       $500.00       $618.04       $551.78
return                         -9.5%         -1.3%         +0.0%        +23.6%        +10.4%
closed trades                      7             8             0            16             2
win rate                         14%           50%             -           25%           50%
avg net / trade               -28.6%         -3.3%             -        +30.9%        +57.7%
expectancy $/trade            $-6.90        $-0.83             -        $+5.74       $+14.16
max drawdown                   -9.8%         -3.6%          0.0%        -18.5%         -4.3%
open now                           1             0             0             1             1
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-11 17:30 UTC
================================================================
equity $452.45 (-9.5%) | cash $427.02 | open 1 | max drawdown -9.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 7 | win 1/7 (14%) | avg net -28.6% | realized $-48.33 | expectancy $-6.90/trade
exits: stop 6, trail 1
  (n=7 < 100: noise, not evidence)
open:
  QOGE         cost $24.65  now $25.43 (+3.2%)  held 23.2h
last trades:
  PUNCH        $25.00 -> $15.46 (-38.2%)  stop  0.3h
  CALYPSO      $24.52 -> $19.65 (-19.9%)  stop  0.2h
  TA           $24.28 -> $27.87 (+14.8%)  trail  0.5h
  Calypsius    $24.46 -> $16.14 (-34.0%)  stop  0.4h
  MoonPepe     $24.08 -> $4.33 (-82.0%)  stop  0.8h
  CONCENTRIC   $23.09 -> $17.34 (-24.9%)  stop  0.2h
  BEPE         $22.81 -> $19.12 (-16.2%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 31, daily_loss_limit 29, cooldown_after_loss 5, max_open_positions 2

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
signals skipped by the sizer/risk rules: setup_rejected:sellers_dominate_now 8, setup_rejected:lp_not_locked 4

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
equity $618.04 (+23.6%) | cash $562.21 | open 1 | max drawdown -18.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 16 | win 4/16 (25%) | avg net +30.9% | realized $+91.80 | expectancy $+5.74/trade
exits: stop 12, trail 4
  (n=16 < 100: noise, not evidence)
open:
  Anticipate   cost $29.59  now $55.83 (+88.7%)  held 0.5h
last trades:
  WIPEOUT      $22.53 -> $8.00 (-64.5%)  stop  0.3h
  briefed      $21.81 -> $15.49 (-29.0%)  stop  0.2h
  MOPWHEEL     $21.49 -> $12.05 (-43.9%)  stop  0.3h
  QSD          $21.02 -> $30.06 (+43.0%)  trail  0.5h
  WDOG         $21.47 -> $16.18 (-24.6%)  stop  0.7h
  COUNCIL      $21.21 -> $16.50 (-22.2%)  stop  0.5h
  CONCENTRIC   $20.97 -> $198.61 (+847.1%)  trail  1.0h
  throwing     $29.85 -> $24.58 (-17.7%)  stop  0.3h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 20, daily_loss_limit 1

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: model | start $500.00 on 2026-12-11 17:30 UTC
================================================================
equity $551.78 (+10.4%) | cash $501.90 | open 1 | max drawdown -4.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 2 | win 1/2 (50%) | avg net +57.7% | realized $+28.32 | expectancy $+14.16/trade
exits: trail 1, stop 1
  (n=2 < 100: noise, not evidence)
open:
  Anticipate   cost $26.42  now $49.88 (+88.8%)  held 0.5h
last trades:
  BEAT         $25.00 -> $61.07 (+144.3%)  trail  1.2h
  briefed      $26.80 -> $19.05 (-28.9%)  stop  0.2h
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 28, cs_e:bundler_high 6, cs_e:top10_high 1

CORESIGHT ARCHIVE (800 calls archived, 797 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             800   797     1.50x    34%     8%
tier 1                   128   127     1.71x    42%     9%
tier 2                   437   435     1.46x    31%     6%
tier 3                   188   188     1.41x    33%     9%
tier 5                    47    47     1.67x    38%    11%
bundler 0%               138   137     1.65x    40%     8%
bundler >0-20%           163   161     1.42x    30%     5%
bundler >20%             499   499     1.50x    33%     8%
smart money 0            173   171     1.58x    39%     9%
smart money 1-4          254   253     1.43x    29%     6%
smart money 5+           373   373     1.56x    35%     8%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
