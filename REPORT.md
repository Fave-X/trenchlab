# TrenchLab report

Updated: 2026-12-14 18:13 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           6318
passed SCOUT         9
  killed by SCORE    1
  killed by AUDIT    2
FINAL PASS           6

top kill reasons at first sighting (a pool can have several):
  too_young                     6095
  few_unique_buyers             5923
  liquidity_low                 5913
  volume_below_liquidity        4669
  sells_dominate                1907
  wash_churn                    1563
  overheated                     650
  too_old                        170
  missing                         97
  coresight_call                  17

OUTCOMES (median price change from first sighting / first pass; 328 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    6    -9.4%    -3.8%    -7.6%      -      33%
SCOUT PASS, killed later      3   +30.2%   +61.8%   +97.5%      -       0%
KILLED (tracked)            744    +0.9%    -0.6%    -8.4%      -      25%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      21  +4158.4%       -      10%
coresight_call                 16     -5.1%       -       0%
wash_churn                      5    +20.1%       -       0%
volume_below_liquidity          4    +11.6%       -       0%
too_old                         3     -9.2%       -       0%
overheated                      1       -         -       0%
liquidity_low                   1   +106.5%       -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         2    +97.5%       -       0%
70-79       5     -8.0%       -      40%
60-69       1    +37.2%       -       0%
<60         1       -         -       0%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none       54     +1.9%     -3.1%       -      22%
<15%       36    +20.5%    +14.2%       -       6%
30%+        3+457559.3%    -66.2%       -     100%
bundled     n   +1h med   +4h med  +24h med   rug%
none       54     +2.8%     -1.1%       -      19%
<20%       34    +21.3%    +10.4%       -      18%
20%+        5  +4164.5%  +4164.5%       -      20%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%       92     +3.9%     -0.8%       -      17%
20-40%      1+915184.8%+915184.8%       -     100%
tokens analysed: 86 | helius credits today: 5344/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%    6    33%     -4.1%   -13.0%   -29.5%
   -6%     20%    6    33%     -4.1%   -13.0%   -29.5%
   -6%     30%    6    17%     -8.4%   -16.1%   -29.5%
  -10%     12%    6    33%     -3.0%    -9.4%   -29.5%
  -10%     20%    6    50%     +1.1%    -3.4%   -29.5%
  -10%     30%    6    33%     -3.1%   -16.1%   -29.5%
  -15%     12%    6    50%     +3.9%    +2.2%   -29.5%
  -15%     20%    6    67%     +8.0%   +14.5%   -29.5%
  -15%     30%    6    67%     +9.5%   +18.7%   -29.5%
  -25%     12%    6    50%     -0.2%    +2.2%   -45.5%
  -25%     20%    6    67%     +3.9%   +14.5%   -45.5%
  -25%     30%    6    67%     +5.4%   +18.7%   -45.5%
  best so far: stop -15%, trail from +30% -> avg +9.5% per trade over n=6
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E
started                  12-13 22:00   12-13 22:00   12-13 22:00   12-13 22:00   12-13 22:00
equity                       $503.55       $524.20       $500.00       $440.47       $489.68
return                         +0.7%         +4.8%         +0.0%        -11.9%         -2.1%
closed trades                      6             3             0            14             2
win rate                         50%           33%             -           21%            0%
avg net / trade                +2.5%        +34.9%             -        -17.9%        -20.7%
expectancy $/trade            $+0.59        $+8.64             -        $-4.25        $-5.16
max drawdown                   -2.7%         -2.9%          0.0%        -24.0%        -20.5%
open now                           0             1             0             0             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-13 22:00 UTC
================================================================
equity $503.55 (+0.7%) | cash $503.55 | open 0 | max drawdown -2.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 6 | win 3/6 (50%) | avg net +2.5% | realized $+3.55 | expectancy $+0.59/trade
exits: trail 3, stop 3
  (n=6 < 100: noise, not evidence)
last trades:
  ORDILINK     $25.00 -> $27.45 (+9.8%)  trail  1.3h
  BitDog       $25.12 -> $17.92 (-28.7%)  stop  0.2h
  Dogeball     $24.76 -> $35.96 (+45.2%)  trail  0.5h
  WEIGHTS      $25.32 -> $30.97 (+22.3%)  trail  2.0h
  SI-01        $25.60 -> $20.56 (-19.7%)  stop  0.2h
  BDOG         $25.35 -> $21.84 (-13.8%)  stop  0.3h
signals skipped by the sizer/risk rules: already_traded_token 44

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-13 22:00 UTC
================================================================
equity $524.20 (+4.8%) | cash $499.63 | open 1 | max drawdown -2.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 3 | win 1/3 (33%) | avg net +34.9% | realized $+25.93 | expectancy $+8.64/trade
exits: trail 2, stop 1
  (n=3 < 100: noise, not evidence)
open:
  BDOG         cost $26.30  now $24.57 (-6.6%)  held 0.5h
last trades:
  SI-01        $25.00 -> $55.38 (+121.5%)  trail  0.8h
  Dogeball     $26.54 -> $25.70 (-3.2%)  trail  0.7h
  ORDILINK     $26.52 -> $22.90 (-13.6%)  stop  2.0h
signals skipped by the sizer/risk rules: setup_rejected:lp_not_locked 11, setup_rejected:sellers_dominate_now 6, setup_rejected:dumping_now 3, max_open_positions 3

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
signals skipped by the sizer/risk rules: cs:liquidity_too_low 12, daily_loss_limit 1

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
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 19, cs_e:bundler_high 4, cs_e:top10_high 2

CORESIGHT ARCHIVE (777 calls archived, 777 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             777   777     1.48x    33%     7%
tier 1                   137   137     1.65x    40%     9%
tier 2                   428   428     1.44x    29%     5%
tier 3                   166   166     1.36x    34%     9%
tier 5                    46    46     1.87x    43%    13%
bundler 0%               146   146     1.58x    38%     8%
bundler >0-20%           153   153     1.42x    31%     5%
bundler >20%             478   478     1.45x    32%     8%
smart money 0            202   202     1.50x    36%     9%
smart money 1-4          241   241     1.41x    28%     5%
smart money 5+           334   334     1.56x    35%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
