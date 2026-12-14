# TrenchLab report

Updated: 2026-12-14 07:52 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           3209
passed SCOUT         6
  killed by SCORE    1
  killed by AUDIT    1
FINAL PASS           4

top kill reasons at first sighting (a pool can have several):
  too_young                     3078
  few_unique_buyers             2970
  liquidity_low                 2963
  volume_below_liquidity        2354
  sells_dominate                1017
  wash_churn                     797
  overheated                     339
  too_old                        100
  missing                         57
  coresight_call                   8

OUTCOMES (median price change from first sighting / first pass; 132 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    4    +2.4%   +16.1%    -4.9%      -      25%
SCOUT PASS, killed later      2   +16.5%   +36.0%  +121.1%      -       0%
KILLED (tracked)            377    +0.8%    -0.3%    -1.9%      -      20%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      15       -         -       7%
coresight_call                  8     -8.7%       -       0%
too_old                         3     -9.2%       -       0%
wash_churn                      3  +3785.8%       -       0%
volume_below_liquidity          1       -         -       0%
overheated                      1       -         -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         1   +170.0%       -       0%
70-79       3    -52.1%       -      33%
60-69       1    +37.2%       -       0%
<60         1    +72.1%       -       0%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none       38     +2.7%     -1.0%       -      11%
<15%       21    +22.1%    +37.2%       -       5%
30%+        2    -66.2%       -         -      50%
bundled     n   +1h med   +4h med  +24h med   rug%
none       38     +2.9%     -1.0%       -       8%
<20%       18    +23.9%   +464.6%       -      11%
20%+        5  +4164.5%       -         -      20%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%       61     +3.2%     -0.5%       -      10%
tokens analysed: 55 | helius credits today: 2826/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%    4    50%     +2.7%    -1.4%   -29.5%
   -6%     20%    4    50%     +2.7%    -1.4%   -29.5%
   -6%     30%    4    25%     -3.6%   -14.1%   -29.5%
  -10%     12%    4    75%     +8.2%    +9.6%   -29.5%
  -10%     20%    4    75%     +8.2%    +9.6%   -29.5%
  -10%     30%    4    50%     +1.9%    -3.2%   -29.5%
  -15%     12%    4    75%     +8.2%    +9.6%   -29.5%
  -15%     20%    4    75%     +8.2%    +9.6%   -29.5%
  -15%     30%    4    75%    +10.4%   +13.9%   -29.5%
  -25%     12%    4    75%     +8.2%    +9.6%   -29.5%
  -25%     20%    4    75%     +8.2%    +9.6%   -29.5%
  -25%     30%    4    75%    +10.4%   +13.9%   -29.5%
  best so far: stop -15%, trail from +30% -> avg +10.4% per trade over n=4
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E
started                  12-13 22:00   12-13 22:00   12-13 22:00   12-13 22:00   12-13 22:00
equity                       $509.60       $525.93       $500.00       $468.20       $494.02
return                         +1.9%         +5.2%         +0.0%         -6.4%         -1.2%
closed trades                      3             3             0             7             1
win rate                         67%           33%             -           14%            0%
avg net / trade                +8.8%        +34.9%             -        -23.9%        -23.9%
expectancy $/trade            $+2.15        $+8.64             -        $-5.80        $-5.98
max drawdown                   -2.2%         -2.6%          0.0%         -8.6%         -1.2%
open now                           1             0             0             2             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-13 22:00 UTC
================================================================
equity $509.60 (+1.9%) | cash $481.12 | open 1 | max drawdown -2.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 3 | win 2/3 (67%) | avg net +8.8% | realized $+6.44 | expectancy $+2.15/trade
exits: trail 2, stop 1
  (n=3 < 100: noise, not evidence)
open:
  WEIGHTS      cost $25.32  now $28.47 (+12.5%)  held 0.9h
last trades:
  ORDILINK     $25.00 -> $27.45 (+9.8%)  trail  1.3h
  BitDog       $25.12 -> $17.92 (-28.7%)  stop  0.2h
  Dogeball     $24.76 -> $35.96 (+45.2%)  trail  0.5h
signals skipped by the sizer/risk rules: already_traded_token 14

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
signals skipped by the sizer/risk rules: setup_rejected:dumping_now 3, max_open_positions 3, setup_rejected:lp_not_locked 1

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
equity $468.20 (-6.4%) | cash $413.49 | open 2 | max drawdown -8.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 7 | win 1/7 (14%) | avg net -23.9% | realized $-40.57 | expectancy $-5.80/trade
exits: stop 6, trail 1
  (n=7 < 100: noise, not evidence)
open:
  FAUCAT       cost $22.97  now $24.76 (+7.8%)  held 0.7h
  BOB          cost $22.97  now $29.96 (+30.4%)  held 0.7h
last trades:
  DREAMOOR     $25.00 -> $19.02 (-23.9%)  stop  0.2h
  GIN          $24.70 -> $8.74 (-64.6%)  stop  0.2h
  BCAT         $23.90 -> $19.88 (-16.8%)  stop  0.2h
  vVAULT       $23.65 -> $7.64 (-67.7%)  stop  0.2h
  CHESHIRE     $23.65 -> $35.49 (+50.1%)  trail  0.5h
  BUDDY        $23.90 -> $19.71 (-17.5%)  stop  2.5h
  LOLCAT       $23.28 -> $17.03 (-26.9%)  stop  1.0h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 5

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: model | start $500.00 on 2026-12-13 22:00 UTC
================================================================
equity $494.02 (-1.2%) | cash $494.02 | open 0 | max drawdown -1.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 0/1 (0%) | avg net -23.9% | realized $-5.98 | expectancy $-5.98/trade
exits: stop 1
  (n=1 < 100: noise, not evidence)
last trades:
  DREAMOOR     $25.00 -> $19.02 (-23.9%)  stop  0.2h
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 9, cs_e:bundler_high 3, cs_e:top10_high 1

CORESIGHT ARCHIVE (763 calls archived, 763 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             763   763     1.48x    33%     7%
tier 1                   134   134     1.67x    40%     8%
tier 2                   417   417     1.44x    29%     5%
tier 3                   166   166     1.36x    34%     9%
tier 5                    46    46     1.87x    43%    13%
bundler 0%               143   143     1.58x    38%     8%
bundler >0-20%           150   150     1.41x    31%     5%
bundler >20%             470   470     1.46x    32%     8%
smart money 0            191   191     1.52x    37%     9%
smart money 1-4          238   238     1.41x    28%     5%
smart money 5+           334   334     1.54x    35%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
