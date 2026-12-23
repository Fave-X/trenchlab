# TrenchLab report

Updated: 2026-12-23 14:32 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           56108
passed SCOUT         111
  killed by SCORE    11
  killed by AUDIT    51
FINAL PASS           49

top kill reasons at first sighting (a pool can have several):
  too_young                    55180
  few_unique_buyers            53229
  liquidity_low                52193
  volume_below_liquidity       41490
  sells_dominate               16722
  wash_churn                   15332
  overheated                    6100
  missing                       1886
  too_old                        582
  coresight_call                  65

OUTCOMES (median price change from first sighting / first pass; 3669 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   49    +1.1%    -9.5%   -40.8%   -83.7%    57%
SCOUT PASS, killed later     62   +11.3%   +28.8%    -5.2%   -53.6%    56%
KILLED (tracked)           6278    +2.6%    -1.2%   -68.7%    -0.2%    26%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     191    -22.7%       -      13%
coresight_call                 64     -3.3%   +478.4%     6%
wash_churn                     27     +0.0%       -      26%
overheated                     20    -77.3%       -      30%
too_old                        14     -2.6%    +44.8%     7%
liquidity_low                  13     +0.0%    -69.7%    23%
volume_below_liquidity          7     +7.6%    -99.8%    57%
sells_dominate                  2    -48.6%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        51    -50.7%    -99.5%    65%
70-79      43    -39.5%    -75.8%    58%
60-69      11    -22.1%    -55.8%    18%
<60         6    -12.0%    -53.6%    50%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      507     +9.1%    -33.3%    -77.1%    35%
<15%      310     +5.6%     +0.6%     +4.9%    15%
15-30%      3     -0.6%     -0.5%    -44.7%    67%
30%+        9     +0.3%     -0.3%     -0.2%     0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      501     +0.9%     -6.3%    -44.7%    33%
<20%      291    +21.5%     -2.0%     -0.1%    21%
20%+       37    +20.2%     -3.7%       -       3%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      823     +7.0%     -6.5%    -41.6%    27%
20-40%      3   +149.9%   +201.9%       -      33%
40%+        3     +0.0%     +0.0%       -       0%
tokens analysed: 706 | helius credits today: 4261/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   49    27%     -3.7%   -12.3%   -99.2%
   -6%     20%   49    27%     -4.0%   -12.4%   -99.2%
   -6%     30%   49    22%     -5.4%   -14.3%   -99.2%
  -10%     12%   49    29%     -4.3%   -14.8%   -99.2%
  -10%     20%   49    29%     -5.2%   -16.4%   -99.2%
  -10%     30%   49    22%     -7.4%   -17.7%   -99.2%
  -15%     12%   49    31%     -4.7%   -18.7%   -99.2%
  -15%     20%   49    31%     -5.9%   -20.3%   -99.2%
  -15%     30%   49    24%     -9.2%   -21.3%   -99.2%
  -25%     12%   49    33%     -8.3%   -11.3%   -99.3%
  -25%     20%   49    33%    -11.9%   -28.4%   -99.8%
  -25%     30%   49    27%    -18.5%   -30.1%   -99.8%
  best so far: stop -6%, trail from +12% -> avg -3.7% per trade over n=49
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J             K             L
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-18 14:50   12-18 14:50   12-20 09:30   12-20 09:30   12-20 09:40   12-22 13:00   12-22 13:00
equity                       $480.29       $413.28       $500.00       $348.16       $432.16       $454.43       $490.80       $485.02       $473.04       $470.90       $492.76       $457.99
return                         -3.9%        -17.3%         +0.0%        -30.4%        -13.6%         -9.1%         -1.8%         -3.0%         -5.4%         -5.8%         -1.4%         -8.4%
closed trades                     36            26             0            47             9            57             2            16            17            12             2            12
win rate                         25%           23%             -           19%            0%           28%            0%           31%           35%           25%           50%           25%
avg net / trade                -1.4%        -14.4%             -        -15.0%        -32.0%         -6.5%        -46.2%         -2.2%         -5.4%         -5.5%         -9.4%        -17.3%
expectancy $/trade            $-0.55        $-3.34             -        $-3.23        $-7.54        $-0.87        $-4.60        $-0.57        $-1.40        $-1.43        $-2.35        $-4.24
max drawdown                  -24.1%        -21.7%          0.0%        -34.2%        -14.7%        -19.1%         -2.6%         -5.1%         -9.0%         -7.9%         -1.8%        -11.3%
open now                           0             0             0             0             0             1             0             4             3             4             5             1
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $480.29 (-3.9%) | cash $480.29 | open 0 | max drawdown -24.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 36 | win 9/36 (25%) | avg net -1.4% | realized $-19.71 | expectancy $-0.55/trade
exits: stop 25, trail 11
  (n=36 < 100: noise, not evidence)
last trades:
  OBLIT        $24.37 -> $19.43 (-20.3%)  stop  0.2h
  SPILLY       $24.12 -> $51.89 (+115.1%)  trail  0.8h
  RYOSHI       $25.51 -> $19.79 (-22.4%)  stop  1.2h
  Grinch       $25.22 -> $21.55 (-14.6%)  stop  0.2h
  GRINCH       $25.04 -> $29.38 (+17.3%)  trail  0.5h
  ZSHIB        $25.26 -> $21.05 (-16.6%)  stop  0.2h
  ZEPE         $25.05 -> $7.01 (-72.0%)  stop  0.2h
  SOLG         $25.05 -> $22.47 (-10.3%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 196, daily_loss_limit 54, cooldown_after_loss 6, max_open_positions 2

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $413.28 (-17.3%) | cash $413.28 | open 0 | max drawdown -21.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 26 | win 6/26 (23%) | avg net -14.4% | realized $-86.72 | expectancy $-3.34/trade
exits: stop 19, trail 7
  (n=26 < 100: noise, not evidence)
last trades:
  BANTHROPIC   $21.92 -> $17.80 (-18.8%)  stop  0.7h
  Cheesemas    $21.72 -> $17.06 (-21.4%)  stop  0.2h
  CC           $21.48 -> $18.36 (-14.5%)  stop  0.2h
  SOLC         $21.33 -> $16.34 (-23.4%)  stop  0.5h
  SPILLY       $21.08 -> $17.38 (-17.5%)  stop  0.2h
  Grinch       $20.89 -> $17.77 (-14.9%)  stop  0.7h
  SWEENY       $20.74 -> $21.20 (+2.2%)  trail  0.8h
  zSDOGE       $20.76 -> $18.81 (-9.4%)  trail  0.3h
signals skipped by the sizer/risk rules: setup_rejected:lp_not_locked 70, setup_rejected:few_buyers_now 60, setup_rejected:sellers_dominate_now 29, daily_loss_limit 24, setup_rejected:dumping_now 22, setup_rejected:b_fresh 10, setup_rejected:top10_concentrated 9, setup_rejected:volume_dried_up 8, setup_rejected:b_bundled 4, cooldown_after_loss 3, setup_rejected:unknown:lp_lock 1, already_traded_token 1

================================================================
PAPER BOOK C: copy-trading watched wallets (30s delay, mirror exits)
  pricing: - | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)

BOOK C per wallet  (watching 3 wallets, 0 wallet trades seen)
  no copied trades yet

================================================================
PAPER BOOK D: CoreSight alerts (raw, 15m Starter delay)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $348.16 (-30.4%) | cash $348.16 | open 0 | max drawdown -34.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 47 | win 9/47 (19%) | avg net -15.0% | realized $-151.84 | expectancy $-3.23/trade
exits: stop 35, trail 11, time 1
  (n=47 < 100: noise, not evidence)
last trades:
  CEPE         $18.87 -> $12.20 (-35.3%)  stop  0.3h
  MIMIC        $18.53 -> $13.14 (-29.1%)  stop  0.2h
  FIESTA       $18.27 -> $12.00 (-34.3%)  stop  0.2h
  RYOSHI       $18.27 -> $14.97 (-18.1%)  stop  0.3h
  LunCoSim     $17.79 -> $14.96 (-15.9%)  stop  0.7h
  Popcat       $17.65 -> $5.46 (-69.0%)  stop  0.7h
  MUNARA       $17.04 -> $20.33 (+19.3%)  trail  0.7h
  MERS         $17.20 -> $21.34 (+24.1%)  trail  1.8h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 57

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $432.16 (-13.6%) | cash $432.16 | open 0 | max drawdown -14.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 9 | win 0/9 (0%) | avg net -32.0% | realized $-67.84 | expectancy $-7.54/trade
exits: stop 8, trail 1
  (n=9 < 100: noise, not evidence)
last trades:
  REVV         $24.95 -> $20.38 (-18.3%)  stop  0.2h
  PQC          $24.72 -> $20.91 (-15.4%)  stop  0.3h
  KING         $24.53 -> $14.25 (-41.9%)  stop  0.8h
  REINAI       $24.01 -> $0.90 (-96.3%)  stop  0.2h
  Pablito      $22.86 -> $15.85 (-30.7%)  stop  0.8h
  MIRIN        $22.51 -> $18.55 (-17.6%)  stop  0.3h
  MIMIC        $22.31 -> $15.82 (-29.1%)  stop  0.2h
  FIESTA       $21.98 -> $14.45 (-34.3%)  stop  0.2h
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 82, cs_e:bundler_high 9, cs_e:unknown:lp_lock 1, cs_e:top10_high 1, cs_e:top10_concentrated 1, cs_e:lp_not_locked 1

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $454.43 (-9.1%) | cash $438.63 | open 1 | max drawdown -19.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 57 | win 16/57 (28%) | avg net -6.5% | realized $-49.86 | expectancy $-0.87/trade
exits: stop 40, trail 16, time 1
  (n=57 < 100: noise, not evidence)
open:
  PRECIOUS     cost $11.51  now $15.80 (+37.3%)  held 6.2h
last trades:
  GRINCH       $11.88 -> $9.41 (-20.8%)  stop  0.2h
  ZOLC         $11.82 -> $14.43 (+22.1%)  trail  0.8h
  ZECC         $11.89 -> $6.41 (-46.1%)  stop  0.3h
  ZEPE         $11.75 -> $5.40 (-54.1%)  stop  0.7h
  zSDOGE       $11.75 -> $8.58 (-27.0%)  stop  0.5h
  DI           $11.47 -> $6.51 (-43.2%)  stop  0.2h
  20267        $11.48 -> $9.11 (-20.7%)  stop  0.7h
  BTCC         $11.43 -> $8.44 (-26.1%)  stop  0.7h
signals skipped by the sizer/risk rules: already_traded_token 586, cooldown_after_loss 16

================================================================
PAPER BOOK G: CoreSight Tier 1/5 clean (wide -25% stop, +50% trail)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $490.80 (-1.8%) | cash $490.80 | open 0 | max drawdown -2.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 2 | win 0/2 (0%) | avg net -46.2% | realized $-9.20 | expectancy $-4.60/trade
exits: stop 2
  (n=2 < 100: noise, not evidence)
last trades:
  MIRIN        $10.00 -> $4.22 (-57.8%)  stop  2.3h
  FIESTA       $9.88 -> $6.47 (-34.6%)  stop  0.2h
signals skipped by the sizer/risk rules: cs_g:tier_2_excluded 35, cs_g:liquidity_too_low 23, cs_g:tier_3_excluded 4

================================================================
PAPER BOOK H: Mature survivor rotation (age >= 24h, liq >= $100k, fixed TP +35%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $485.02 (-3.0%) | cash $394.13 | open 4 | max drawdown -5.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 16 | win 5/16 (31%) | avg net -2.2% | realized $-9.19 | expectancy $-0.57/trade
exits: stop 9, time 4, tp 3
  (n=16 < 100: noise, not evidence)
open:
  PsyopAnime   cost $24.35  now $21.91 (-10.0%)  held 19.0h
  TROLL        cost $24.11  now $22.98 (-4.7%)  held 15.7h
  crypto       cost $23.90  now $22.45 (-6.1%)  held 5.9h
  CATE         cost $24.32  now $23.55 (-3.2%)  held 0.2h
last trades:
  SOLC         $24.47 -> $19.39 (-20.8%)  stop  0.2h
  STONK        $24.93 -> $22.03 (-11.6%)  time  36.0h
  BANTHROPIC   $24.19 -> $19.58 (-19.1%)  stop  0.2h
  testicle     $24.63 -> $20.85 (-15.3%)  stop  8.7h
  SAPLING      $24.34 -> $20.36 (-16.3%)  stop  0.2h
  mihao        $24.50 -> $29.04 (+18.5%)  time  36.2h
  67           $23.82 -> $33.78 (+41.8%)  tp  0.8h
  WhiteWhale   $24.57 -> $24.71 (+0.6%)  time  36.0h
signals skipped by the sizer/risk rules: already_traded_token 789, max_open_positions 11

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $473.04 (-5.4%) | cash $406.03 | open 3 | max drawdown -9.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 17 | win 6/17 (35%) | avg net -5.4% | realized $-23.75 | expectancy $-1.40/trade
exits: time 9, stop 6, tp 2
  (n=17 < 100: noise, not evidence)
open:
  PINO         cost $23.21  now $19.78 (-14.8%)  held 21.2h
  PRECIOUS     cost $23.24  now $24.34 (+4.7%)  held 5.4h
  JOB          cost $23.77  now $22.89 (-3.7%)  held 2.0h
last trades:
  SOLC         $24.00 -> $15.21 (-36.6%)  stop  3.2h
  Rings        $23.26 -> $21.18 (-8.9%)  time  24.2h
  STONK        $23.36 -> $21.84 (-6.5%)  time  24.0h
  baton        $24.08 -> $25.56 (+6.1%)  time  24.0h
  PsyopAnime   $23.39 -> $18.69 (-20.1%)  stop  8.3h
  DOF          $23.58 -> $31.43 (+33.3%)  time  24.0h
  mihao        $23.43 -> $21.07 (-10.1%)  time  24.0h
  67           $23.24 -> $34.27 (+47.5%)  tp  1.0h
signals skipped by the sizer/risk rules: already_traded_token 542, max_open_positions 48

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-20 09:40 UTC
================================================================
equity $470.90 (-5.8%) | cash $389.59 | open 4 | max drawdown -7.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 12 | win 3/12 (25%) | avg net -5.5% | realized $-17.10 | expectancy $-1.43/trade
exits: stop 7, time 3, tp 2
  (n=12 < 100: noise, not evidence)
open:
  mihao        cost $23.40  now $20.21 (-13.6%)  held 30.2h
  PINO         cost $23.17  now $19.16 (-17.3%)  held 20.7h
  crypto       cost $23.29  now $21.88 (-6.1%)  held 5.9h
  SI           cost $23.45  now $20.06 (-14.5%)  held 4.5h
last trades:
  TWO          $24.80 -> $26.31 (+6.1%)  time  36.0h
  CLAUDIA      $24.87 -> $22.21 (-10.7%)  time  36.0h
  SOLC         $24.10 -> $19.09 (-20.8%)  stop  0.2h
  BANTHROPIC   $23.80 -> $18.62 (-21.8%)  stop  0.3h
  CATE         $24.27 -> $21.57 (-11.1%)  time  36.2h
  Rings        $23.98 -> $35.65 (+48.6%)  tp  33.2h
  SAPLING      $23.32 -> $18.32 (-21.5%)  stop  1.0h
  67           $23.29 -> $36.13 (+55.1%)  tp  1.5h
signals skipped by the sizer/risk rules: already_traded_token 759, max_open_positions 9

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $492.76 (-1.4%) | cash $370.88 | open 5 | max drawdown -1.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 2 | win 1/2 (50%) | avg net -9.4% | realized $-4.69 | expectancy $-2.35/trade
exits: stop 1, breakeven 1
  (n=2 < 100: noise, not evidence)
open:
  CLAUDIA      cost $24.94  now $22.63 (-9.3%)  held 17.7h
  STONK        cost $24.94  now $25.59 (+2.6%)  held 17.7h
  DOF          cost $24.94  now $29.41 (+17.9%)  held 17.5h
  SOLC         cost $24.82  now $21.43 (-13.7%)  held 4.2h
  SAPLING      cost $24.79  now $22.81 (-8.0%)  held 1.4h
last trades:
  mihao        $25.00 -> $19.78 (-20.9%)  stop  13.7h
  TWO          $24.93 -> $25.46 (+2.1%)  breakeven  13.3h
signals skipped by the sizer/risk rules: max_open_positions 3

================================================================
PAPER BOOK L: EU/US velocity breakout (08-22 UTC, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $457.99 (-8.4%) | cash $425.55 | open 1 | max drawdown -11.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 12 | win 3/12 (25%) | avg net -17.3% | realized $-50.89 | expectancy $-4.24/trade
exits: stop 9, trail 3
  (n=12 < 100: noise, not evidence)
open:
  PRECIOUS     cost $23.56  now $32.45 (+37.7%)  held 6.2h
last trades:
  Grinch       $25.14 -> $20.87 (-17.0%)  stop  0.8h
  SWEENY       $23.65 -> $37.88 (+60.2%)  trail  0.7h
  Cheese       $24.55 -> $20.56 (-16.3%)  stop  3.0h
  Pilly        $23.65 -> $25.51 (+7.9%)  trail  4.0h
  BTCC         $24.26 -> $10.29 (-57.6%)  stop  0.3h
  DI           $23.40 -> $13.35 (-42.9%)  stop  0.2h
  20267        $23.44 -> $19.59 (-16.4%)  stop  0.5h
  BTCC         $23.34 -> $15.15 (-35.1%)  stop  0.8h
signals skipped by the sizer/risk rules: already_traded_token 77

CORESIGHT ARCHIVE (861 calls archived, 861 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             861   861     1.47x    33%     7%
tier 1                   176   176     1.49x    36%     8%
tier 2                   468   468     1.47x    30%     6%
tier 3                   161   161     1.34x    34%     9%
tier 5                    56    56     1.64x    39%     9%
bundler 0%               182   182     1.49x    36%     8%
bundler >0-20%           167   167     1.46x    31%     4%
bundler >20%             512   512     1.45x    32%     8%
smart money 0            273   273     1.49x    34%     9%
smart money 1-4          281   281     1.42x    30%     6%
smart money 5+           307   307     1.52x    34%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
