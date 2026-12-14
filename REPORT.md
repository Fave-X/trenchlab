# TrenchLab report

Updated: 2026-12-14 16:31 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           5800
passed SCOUT         9
  killed by SCORE    1
  killed by AUDIT    2
FINAL PASS           6

top kill reasons at first sighting (a pool can have several):
  too_young                     5596
  liquidity_low                 5430
  few_unique_buyers             5426
  volume_below_liquidity        4304
  sells_dominate                1735
  wash_churn                    1445
  overheated                     611
  too_old                        156
  missing                         73
  coresight_call                  15

OUTCOMES (median price change from first sighting / first pass; 299 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    6    -7.4%    +0.0%    -7.6%      -      33%
SCOUT PASS, killed later      3   +30.2%   +61.8%   +97.5%      -       0%
KILLED (tracked)            698    +0.9%    -0.5%    -7.0%      -      25%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      21  +4158.4%       -      10%
coresight_call                 14     -5.1%       -       0%
wash_churn                      4    +20.1%       -       0%
volume_below_liquidity          4    +12.7%       -       0%
too_old                         3     -9.2%       -       0%
overheated                      1       -         -       0%
liquidity_low                   1   +106.5%       -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         2    +97.5%       -       0%
70-79       4     -8.0%       -      50%
60-69       2    +37.2%       -       0%
<60         1       -         -       0%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none       52     +2.5%     -1.2%       -      23%
<15%       34    +18.3%    +16.3%       -       6%
30%+        3+457559.3%    -66.2%       -     100%
bundled     n   +1h med   +4h med  +24h med   rug%
none       51     +2.9%     -1.0%       -      20%
<20%       33    +20.5%    +11.6%       -      18%
20%+        5  +4164.5%  +4164.5%       -      20%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%       88     +3.9%     -0.7%       -      18%
20-40%      1+915184.8%+915184.8%       -     100%
tokens analysed: 82 | helius credits today: 4955/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%    5    40%     -2.0%   -11.0%   -29.5%
   -6%     20%    5    40%     -2.0%   -11.0%   -29.5%
   -6%     30%    5    20%     -7.1%   -17.2%   -29.5%
  -10%     12%    5    40%     -0.5%    -3.9%   -29.5%
  -10%     20%    5    60%     +4.4%    +8.3%   -29.5%
  -10%     30%    5    40%     -0.7%   -17.2%   -29.5%
  -15%     12%    5    40%     -0.5%    -3.9%   -29.5%
  -15%     20%    5    60%     +4.4%    +8.3%   -29.5%
  -15%     30%    5    60%     +6.1%   +16.8%   -29.5%
  -25%     12%    5    40%     -5.5%    -3.9%   -45.5%
  -25%     20%    5    60%     -0.6%    +8.3%   -45.5%
  -25%     30%    5    60%     +1.1%   +16.8%   -45.5%
  best so far: stop -15%, trail from +30% -> avg +6.1% per trade over n=5
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E
started                  12-13 22:00   12-13 22:00   12-13 22:00   12-13 22:00   12-13 22:00
equity                       $507.06       $525.93       $500.00       $440.47       $489.68
return                         +1.4%         +5.2%         +0.0%        -11.9%         -2.1%
closed trades                      5             3             0            14             2
win rate                         60%           33%             -           21%            0%
avg net / trade                +5.8%        +34.9%             -        -17.9%        -20.7%
expectancy $/trade            $+1.41        $+8.64             -        $-4.25        $-5.16
max drawdown                   -2.2%         -2.6%          0.0%        -24.0%        -20.5%
open now                           1             0             0             0             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-13 22:00 UTC
================================================================
equity $507.06 (+1.4%) | cash $481.71 | open 1 | max drawdown -2.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 5 | win 3/5 (60%) | avg net +5.8% | realized $+7.06 | expectancy $+1.41/trade
exits: trail 3, stop 2
  (n=5 < 100: noise, not evidence)
open:
  BDOG         cost $25.35  now $25.35 (+0.0%)  held 0.0h
last trades:
  ORDILINK     $25.00 -> $27.45 (+9.8%)  trail  1.3h
  BitDog       $25.12 -> $17.92 (-28.7%)  stop  0.2h
  Dogeball     $24.76 -> $35.96 (+45.2%)  trail  0.5h
  WEIGHTS      $25.32 -> $30.97 (+22.3%)  trail  2.0h
  SI-01        $25.60 -> $20.56 (-19.7%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 36

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-13 22:00 UTC
================================================================
equity $525.93 (+5.2%) | cash $525.93 | open 0 | max drawdown -2.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 3 | win 1/3 (33%) | avg net +34.9% | realized $+25.93 | expectancy $+8.64/trade
exits: trail 2, stop 1
  (n=3 < 100: noise, not evidence)
last trades:
  SI-01        $25.00 -> $55.38 (+121.5%)  trail  0.8h
  Dogeball     $26.54 -> $25.70 (-3.2%)  trail  0.7h
  ORDILINK     $26.52 -> $22.90 (-13.6%)  stop  2.0h
signals skipped by the sizer/risk rules: setup_rejected:lp_not_locked 4, setup_rejected:sellers_dominate_now 3, setup_rejected:dumping_now 3, max_open_positions 3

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
signals skipped by the sizer/risk rules: cs:liquidity_too_low 10

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: model | start $500.00 on 2026-12-13 22:00 UTC
================================================================
equity $489.68 (-2.1%) | cash $489.68 | open 0 | max drawdown -20.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 2 | win 0/2 (0%) | avg net -20.7% | realized $-10.32 | expectancy $-5.16/trade
exits: stop 2
  (n=2 < 100: noise, not evidence)
last trades:
  DREAMOOR     $25.00 -> $19.02 (-23.9%)  stop  0.2h
  NORMALFIT    $24.70 -> $20.36 (-17.6%)  stop  0.5h
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 16, cs_e:bundler_high 4, cs_e:top10_high 2

CORESIGHT ARCHIVE (774 calls archived, 774 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             774   774     1.48x    33%     7%
tier 1                   137   137     1.65x    40%     9%
tier 2                   425   425     1.44x    29%     5%
tier 3                   166   166     1.36x    34%     9%
tier 5                    46    46     1.87x    43%    13%
bundler 0%               146   146     1.58x    38%     8%
bundler >0-20%           153   153     1.42x    31%     5%
bundler >20%             475   475     1.45x    32%     8%
smart money 0            199   199     1.51x    37%    10%
smart money 1-4          241   241     1.41x    28%     5%
smart money 5+           334   334     1.56x    35%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
