# TrenchLab report

Updated: 2026-12-23 17:02 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           56852
passed SCOUT         113
  killed by SCORE    11
  killed by AUDIT    52
FINAL PASS           50

top kill reasons at first sighting (a pool can have several):
  too_young                    55914
  few_unique_buyers            53948
  liquidity_low                52879
  volume_below_liquidity       42053
  sells_dominate               16946
  wash_churn                   15505
  overheated                    6164
  missing                       1925
  too_old                        587
  coresight_call                  67

OUTCOMES (median price change from first sighting / first pass; 3708 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   50    +1.1%    -9.5%   -40.8%   -81.2%    58%
SCOUT PASS, killed later     63   +10.9%   +28.2%    -5.2%   -53.6%    56%
KILLED (tracked)           6354    +2.4%    -1.2%   -67.6%    -0.4%    26%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     191    -22.7%       -      13%
coresight_call                 66     -3.3%   +478.4%     6%
wash_churn                     27     +0.0%       -      26%
overheated                     20    -72.4%       -      30%
too_old                        14     -2.6%    +23.8%     7%
liquidity_low                  14     +0.0%    -69.7%    21%
volume_below_liquidity          7     +7.6%    -99.8%    57%
sells_dominate                  2    -48.6%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        53    -50.7%    -99.5%    62%
70-79      43    -39.5%    -75.9%    58%
60-69      11    -22.1%    -55.6%    27%
<60         6    -12.0%    -53.6%    50%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      510     +9.9%    -31.7%    -77.8%    35%
<15%      314     +5.3%     +0.5%     +4.9%    15%
15-30%      3     -0.6%     -0.5%    -44.7%    67%
30%+        9     +0.3%     -0.3%     -0.2%     0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      507     +0.9%     -5.1%    -47.4%    33%
<20%      292    +21.4%     -4.2%    -24.4%    21%
20%+       37    +20.2%     -3.7%       -       3%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      830     +7.0%     -5.5%    -46.6%    27%
20-40%      3   +149.9%   +201.9%       -      33%
40%+        3     +0.0%     +0.0%       -       0%
tokens analysed: 710 | helius credits today: 5059/25000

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
equity                       $480.29       $412.40       $500.00       $348.16       $432.16       $450.36       $490.80       $483.19       $460.97       $467.69       $487.08       $444.44
return                         -3.9%        -17.5%         +0.0%        -30.4%        -13.6%         -9.9%         -1.8%         -3.4%         -7.8%         -6.5%         -2.6%        -11.1%
closed trades                     36            26             0            47             9            59             2            16            18            14             4            15
win rate                         25%           23%             -           19%            0%           29%            0%           31%           33%           21%           25%           27%
avg net / trade                -1.4%        -14.4%             -        -15.0%        -32.0%         -6.2%        -46.2%         -2.2%         -7.3%         -7.7%        -16.0%        -15.1%
expectancy $/trade            $-0.55        $-3.34             -        $-3.23        $-7.54        $-0.84        $-4.60        $-0.57        $-1.83        $-1.90        $-3.99        $-3.70
max drawdown                  -24.1%        -22.1%          0.0%        -34.2%        -14.7%        -19.1%         -2.6%         -5.1%         -9.8%         -7.9%         -3.1%        -13.7%
open now                           0             1             0             0             0             1             0             4             2             2             3             1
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
signals skipped by the sizer/risk rules: already_traded_token 196, daily_loss_limit 55, cooldown_after_loss 6, max_open_positions 2

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $412.40 (-17.5%) | cash $392.62 | open 1 | max drawdown -22.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 26 | win 6/26 (23%) | avg net -14.4% | realized $-86.72 | expectancy $-3.34/trade
exits: stop 19, trail 7
  (n=26 < 100: noise, not evidence)
open:
  NOCLAUDE     cost $20.66  now $19.78 (-4.3%)  held 0.4h
last trades:
  BANTHROPIC   $21.92 -> $17.80 (-18.8%)  stop  0.7h
  Cheesemas    $21.72 -> $17.06 (-21.4%)  stop  0.2h
  CC           $21.48 -> $18.36 (-14.5%)  stop  0.2h
  SOLC         $21.33 -> $16.34 (-23.4%)  stop  0.5h
  SPILLY       $21.08 -> $17.38 (-17.5%)  stop  0.2h
  Grinch       $20.89 -> $17.77 (-14.9%)  stop  0.7h
  SWEENY       $20.74 -> $21.20 (+2.2%)  trail  0.8h
  zSDOGE       $20.76 -> $18.81 (-9.4%)  trail  0.3h
signals skipped by the sizer/risk rules: setup_rejected:lp_not_locked 70, setup_rejected:few_buyers_now 61, setup_rejected:sellers_dominate_now 31, daily_loss_limit 24, setup_rejected:dumping_now 22, setup_rejected:b_fresh 10, setup_rejected:top10_concentrated 9, setup_rejected:volume_dried_up 8, setup_rejected:b_bundled 4, cooldown_after_loss 3, setup_rejected:unknown:lp_lock 1, already_traded_token 1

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
signals skipped by the sizer/risk rules: cs:liquidity_too_low 59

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
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 84, cs_e:bundler_high 9, cs_e:unknown:lp_lock 1, cs_e:top10_high 1, cs_e:top10_concentrated 1, cs_e:lp_not_locked 1

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $450.36 (-9.9%) | cash $439.10 | open 1 | max drawdown -19.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 59 | win 17/59 (29%) | avg net -6.2% | realized $-49.64 | expectancy $-0.84/trade
exits: stop 41, trail 17, time 1
  (n=59 < 100: noise, not evidence)
open:
  ZOLC         cost $11.26  now $11.26 (+0.0%)  held 0.0h
last trades:
  ZECC         $11.89 -> $6.41 (-46.1%)  stop  0.3h
  ZEPE         $11.75 -> $5.40 (-54.1%)  stop  0.7h
  zSDOGE       $11.75 -> $8.58 (-27.0%)  stop  0.5h
  DI           $11.47 -> $6.51 (-43.2%)  stop  0.2h
  20267        $11.48 -> $9.11 (-20.7%)  stop  0.7h
  BTCC         $11.43 -> $8.44 (-26.1%)  stop  0.7h
  PRECIOUS     $11.51 -> $9.12 (-20.7%)  stop  6.5h
  NOCLAUDE     $11.19 -> $13.80 (+23.3%)  trail  0.7h
signals skipped by the sizer/risk rules: already_traded_token 597, cooldown_after_loss 16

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
signals skipped by the sizer/risk rules: cs_g:tier_2_excluded 37, cs_g:liquidity_too_low 23, cs_g:tier_3_excluded 4

================================================================
PAPER BOOK H: Mature survivor rotation (age >= 24h, liq >= $100k, fixed TP +35%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $483.19 (-3.4%) | cash $394.13 | open 4 | max drawdown -5.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 16 | win 5/16 (31%) | avg net -2.2% | realized $-9.19 | expectancy $-0.57/trade
exits: stop 9, time 4, tp 3
  (n=16 < 100: noise, not evidence)
open:
  PsyopAnime   cost $24.35  now $21.00 (-13.8%)  held 21.5h
  TROLL        cost $24.11  now $22.90 (-5.0%)  held 18.2h
  crypto       cost $23.90  now $21.95 (-8.2%)  held 8.4h
  CATE         cost $24.32  now $23.20 (-4.6%)  held 2.7h
last trades:
  SOLC         $24.47 -> $19.39 (-20.8%)  stop  0.2h
  STONK        $24.93 -> $22.03 (-11.6%)  time  36.0h
  BANTHROPIC   $24.19 -> $19.58 (-19.1%)  stop  0.2h
  testicle     $24.63 -> $20.85 (-15.3%)  stop  8.7h
  SAPLING      $24.34 -> $20.36 (-16.3%)  stop  0.2h
  mihao        $24.50 -> $29.04 (+18.5%)  time  36.2h
  67           $23.82 -> $33.78 (+41.8%)  tp  0.8h
  WhiteWhale   $24.57 -> $24.71 (+0.6%)  time  36.0h
signals skipped by the sizer/risk rules: already_traded_token 836, max_open_positions 11

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $460.97 (-7.8%) | cash $420.10 | open 2 | max drawdown -9.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 18 | win 6/18 (33%) | avg net -7.3% | realized $-32.92 | expectancy $-1.83/trade
exits: time 9, stop 7, tp 2
  (n=18 < 100: noise, not evidence)
open:
  PINO         cost $23.21  now $19.89 (-14.3%)  held 23.7h
  JOB          cost $23.77  now $20.98 (-11.7%)  held 4.5h
last trades:
  Rings        $23.26 -> $21.18 (-8.9%)  time  24.2h
  STONK        $23.36 -> $21.84 (-6.5%)  time  24.0h
  baton        $24.08 -> $25.56 (+6.1%)  time  24.0h
  PsyopAnime   $23.39 -> $18.69 (-20.1%)  stop  8.3h
  DOF          $23.58 -> $31.43 (+33.3%)  time  24.0h
  mihao        $23.43 -> $21.07 (-10.1%)  time  24.0h
  67           $23.24 -> $34.27 (+47.5%)  tp  1.0h
  PRECIOUS     $23.24 -> $14.06 (-39.5%)  stop  5.7h
signals skipped by the sizer/risk rules: already_traded_token 560, max_open_positions 48

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-20 09:40 UTC
================================================================
equity $467.69 (-6.5%) | cash $426.69 | open 2 | max drawdown -7.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 14 | win 3/14 (21%) | avg net -7.7% | realized $-26.57 | expectancy $-1.90/trade
exits: stop 9, time 3, tp 2
  (n=14 < 100: noise, not evidence)
open:
  crypto       cost $23.29  now $21.39 (-8.2%)  held 8.4h
  SI           cost $23.45  now $19.62 (-16.3%)  held 7.0h
last trades:
  SOLC         $24.10 -> $19.09 (-20.8%)  stop  0.2h
  BANTHROPIC   $23.80 -> $18.62 (-21.8%)  stop  0.3h
  CATE         $24.27 -> $21.57 (-11.1%)  time  36.2h
  Rings        $23.98 -> $35.65 (+48.6%)  tp  33.2h
  SAPLING      $23.32 -> $18.32 (-21.5%)  stop  1.0h
  67           $23.29 -> $36.13 (+55.1%)  tp  1.5h
  mihao        $23.40 -> $18.64 (-20.3%)  stop  30.3h
  PINO         $23.17 -> $18.46 (-20.3%)  stop  22.0h
signals skipped by the sizer/risk rules: already_traded_token 803, max_open_positions 9

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $487.08 (-2.6%) | cash $409.23 | open 3 | max drawdown -3.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 4 | win 1/4 (25%) | avg net -16.0% | realized $-15.95 | expectancy $-3.99/trade
exits: stop 3, breakeven 1
  (n=4 < 100: noise, not evidence)
open:
  CLAUDIA      cost $24.94  now $22.47 (-9.9%)  held 20.2h
  STONK        cost $24.94  now $25.29 (+1.4%)  held 20.2h
  DOF          cost $24.94  now $30.09 (+20.6%)  held 20.0h
last trades:
  mihao        $25.00 -> $19.78 (-20.9%)  stop  13.7h
  TWO          $24.93 -> $25.46 (+2.1%)  breakeven  13.3h
  SAPLING      $24.79 -> $18.62 (-24.9%)  stop  1.5h
  SOLC         $24.82 -> $19.72 (-20.5%)  stop  4.5h
signals skipped by the sizer/risk rules: max_open_positions 3

================================================================
PAPER BOOK L: EU/US velocity breakout (08-22 UTC, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $444.44 (-11.1%) | cash $422.22 | open 1 | max drawdown -13.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 15 | win 4/15 (27%) | avg net -15.1% | realized $-55.56 | expectancy $-3.70/trade
exits: stop 11, trail 4
  (n=15 < 100: noise, not evidence)
open:
  ZOLC         cost $22.22  now $22.22 (+0.0%)  held 0.0h
last trades:
  Pilly        $23.65 -> $25.51 (+7.9%)  trail  4.0h
  BTCC         $24.26 -> $10.29 (-57.6%)  stop  0.3h
  DI           $23.40 -> $13.35 (-42.9%)  stop  0.2h
  20267        $23.44 -> $19.59 (-16.4%)  stop  0.5h
  BTCC         $23.34 -> $15.15 (-35.1%)  stop  0.8h
  PRECIOUS     $23.56 -> $18.76 (-20.4%)  stop  6.5h
  GRINCH       $22.22 -> $17.17 (-22.7%)  stop  0.2h
  NOCLAUDE     $21.96 -> $27.15 (+23.6%)  trail  0.7h
signals skipped by the sizer/risk rules: already_traded_token 87

CORESIGHT ARCHIVE (863 calls archived, 863 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             863   863     1.47x    33%     7%
tier 1                   176   176     1.49x    36%     8%
tier 2                   470   470     1.47x    30%     6%
tier 3                   161   161     1.34x    34%     9%
tier 5                    56    56     1.71x    41%     9%
bundler 0%               182   182     1.49x    36%     8%
bundler >0-20%           167   167     1.46x    31%     4%
bundler >20%             514   514     1.45x    32%     8%
smart money 0            274   274     1.49x    34%     9%
smart money 1-4          282   282     1.42x    30%     6%
smart money 5+           307   307     1.52x    34%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
