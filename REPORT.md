# TrenchLab report

Updated: 2026-12-22 19:32 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           50294
passed SCOUT         100
  killed by SCORE    10
  killed by AUDIT    47
FINAL PASS           43

top kill reasons at first sighting (a pool can have several):
  too_young                    49439
  few_unique_buyers            47668
  liquidity_low                46818
  volume_below_liquidity       37169
  sells_dominate               14987
  wash_churn                   13752
  overheated                    5443
  missing                       1602
  too_old                        538
  coresight_call                  61

OUTCOMES (median price change from first sighting / first pass; 3252 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   43    +1.1%    -7.9%   -39.6%   -81.2%    53%
SCOUT PASS, killed later     57   +12.3%   +28.8%   -18.8%   -53.6%    56%
KILLED (tracked)           5676    +2.9%    -0.9%   -65.0%    -0.1%    25%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     178    -18.8%       -      11%
coresight_call                 60     -7.6%   +478.4%     7%
wash_churn                     25    -51.0%       -      20%
overheated                     18    -72.4%       -      22%
too_old                        12     -1.8%    +44.8%     0%
liquidity_low                  11     +0.0%    -69.7%     0%
volume_below_liquidity          7     +7.6%    -99.8%    57%
sells_dominate                  2    -48.6%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        45    -50.7%    -99.5%    67%
70-79      39    -39.5%    -75.8%    56%
60-69      10    -13.0%    -55.8%    10%
<60         6    -12.0%    -53.6%    33%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      466     +8.4%    -35.3%    -67.2%    34%
<15%      270    +13.2%     +0.6%     +5.6%    16%
15-30%      3     -0.6%     -0.5%    -44.7%    33%
30%+        8     +1.1%     -3.7%       -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      428     +1.2%     -8.8%    -26.1%    33%
<20%      284    +22.1%     -2.0%    +24.1%    20%
20%+       35    +20.2%     -3.7%       -       3%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      742     +9.4%     -7.8%    -24.4%    27%
20-40%      3   +149.9%   +201.9%       -       0%
40%+        2     +0.0%     +0.0%       -       0%
tokens analysed: 653 | helius credits today: 6811/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   43    28%     -1.9%   -12.4%   -99.2%
   -6%     20%   43    28%     -2.3%   -13.3%   -99.2%
   -6%     30%   43    23%     -3.5%   -14.4%   -99.2%
  -10%     12%   43    30%     -2.0%   -14.8%   -99.2%
  -10%     20%   43    30%     -3.1%   -16.4%   -99.2%
  -10%     30%   43    23%     -5.1%   -18.0%   -99.2%
  -15%     12%   43    33%     -2.4%   -19.0%   -99.2%
  -15%     20%   43    33%     -3.9%   -20.4%   -99.2%
  -15%     30%   43    26%     -6.8%   -21.3%   -99.2%
  -25%     12%   43    35%     -6.4%   -10.5%   -99.3%
  -25%     20%   43    35%    -10.5%   -28.7%   -99.8%
  -25%     30%   43    28%    -16.3%   -30.0%   -99.8%
  best so far: stop -6%, trail from +12% -> avg -1.9% per trade over n=43
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J             K             L
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-18 14:50   12-18 14:50   12-20 09:30   12-20 09:30   12-20 09:40   12-22 13:00   12-22 13:00
equity                       $500.78       $414.77       $500.00       $345.39       $432.16       $482.30       $490.80       $487.12       $465.83       $466.30       $499.00       $482.29
return                         +0.2%        -17.0%         +0.0%        -30.9%        -13.6%         -3.5%         -1.8%         -2.6%         -6.8%         -6.7%         -0.2%         -3.5%
closed trades                     32            24             0            45             9            48             2            12            12             9             0             6
win rate                         25%           21%             -           16%            0%           31%            0%           17%           25%           11%             -           33%
avg net / trade                +1.0%        -15.3%             -        -16.6%        -32.0%         -2.0%        -46.2%         -6.7%        -12.4%        -16.5%             -         -7.8%
expectancy $/trade            $+0.02        $-3.55             -        $-3.54        $-7.54        $-0.37        $-4.60        $-1.65        $-3.09        $-4.07             -        $-2.12
max drawdown                  -24.1%        -21.5%          0.0%        -34.2%        -14.7%        -19.1%         -2.6%         -4.9%         -9.0%         -7.9%         -0.2%         -7.1%
open now                           0             1             0             1             0             0             0             3             5             3             1             2
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $500.78 (+0.2%) | cash $500.78 | open 0 | max drawdown -24.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 32 | win 8/32 (25%) | avg net +1.0% | realized $+0.78 | expectancy $+0.02/trade
exits: stop 22, trail 10
  (n=32 < 100: noise, not evidence)
last trades:
  CC           $24.69 -> $17.93 (-27.4%)  stop  0.2h
  Cheesemas    $24.35 -> $9.48 (-61.1%)  stop  0.2h
  CLANKER      $23.61 -> $22.83 (-3.3%)  trail  3.0h
  Pilly        $23.79 -> $39.72 (+67.0%)  trail  1.8h
  OBLIT        $24.37 -> $19.43 (-20.3%)  stop  0.2h
  SPILLY       $24.12 -> $51.89 (+115.1%)  trail  0.8h
  RYOSHI       $25.51 -> $19.79 (-22.4%)  stop  1.2h
  Grinch       $25.22 -> $21.55 (-14.6%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 174, daily_loss_limit 50, cooldown_after_loss 6, max_open_positions 2

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $414.77 (-17.0%) | cash $394.03 | open 1 | max drawdown -21.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 24 | win 5/24 (21%) | avg net -15.3% | realized $-85.23 | expectancy $-3.55/trade
exits: stop 19, trail 5
  (n=24 < 100: noise, not evidence)
open:
  SWEENY       cost $20.74  now $20.74 (+0.0%)  held 0.0h
last trades:
  DAUGHTER     $22.18 -> $19.46 (-12.3%)  stop  0.3h
  SPEPE        $22.04 -> $19.72 (-10.5%)  stop  0.7h
  BANTHROPIC   $21.92 -> $17.80 (-18.8%)  stop  0.7h
  Cheesemas    $21.72 -> $17.06 (-21.4%)  stop  0.2h
  CC           $21.48 -> $18.36 (-14.5%)  stop  0.2h
  SOLC         $21.33 -> $16.34 (-23.4%)  stop  0.5h
  SPILLY       $21.08 -> $17.38 (-17.5%)  stop  0.2h
  Grinch       $20.89 -> $17.77 (-14.9%)  stop  0.7h
signals skipped by the sizer/risk rules: setup_rejected:few_buyers_now 60, setup_rejected:lp_not_locked 55, setup_rejected:sellers_dominate_now 29, daily_loss_limit 24, setup_rejected:dumping_now 20, setup_rejected:b_fresh 10, setup_rejected:top10_concentrated 9, setup_rejected:volume_dried_up 8, setup_rejected:b_bundled 4, cooldown_after_loss 3, setup_rejected:unknown:lp_lock 1, already_traded_token 1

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
equity $345.39 (-30.9%) | cash $323.68 | open 1 | max drawdown -34.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 45 | win 7/45 (16%) | avg net -16.6% | realized $-159.28 | expectancy $-3.54/trade
exits: stop 35, trail 9, time 1
  (n=45 < 100: noise, not evidence)
open:
  MUNARA       cost $17.04  now $21.71 (+27.4%)  held 0.5h
last trades:
  DEDZO        $19.30 -> $14.99 (-22.3%)  stop  0.3h
  Xeet         $19.09 -> $14.68 (-23.1%)  stop  0.3h
  CEPE         $18.87 -> $12.20 (-35.3%)  stop  0.3h
  MIMIC        $18.53 -> $13.14 (-29.1%)  stop  0.2h
  FIESTA       $18.27 -> $12.00 (-34.3%)  stop  0.2h
  RYOSHI       $18.27 -> $14.97 (-18.1%)  stop  0.3h
  LunCoSim     $17.79 -> $14.96 (-15.9%)  stop  0.7h
  Popcat       $17.65 -> $5.46 (-69.0%)  stop  0.7h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 54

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
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 78, cs_e:bundler_high 9, cs_e:unknown:lp_lock 1, cs_e:top10_high 1, cs_e:top10_concentrated 1, cs_e:lp_not_locked 1

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $482.30 (-3.5%) | cash $482.30 | open 0 | max drawdown -19.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 48 | win 15/48 (31%) | avg net -2.0% | realized $-17.70 | expectancy $-0.37/trade
exits: stop 32, trail 15, time 1
  (n=48 < 100: noise, not evidence)
last trades:
  CLANKER      $11.49 -> $15.88 (+38.2%)  trail  0.5h
  Pilly        $11.60 -> $21.00 (+81.1%)  trail  2.5h
  SPILLY       $11.83 -> $25.40 (+114.7%)  trail  0.8h
  RYOSHI       $12.17 -> $9.45 (-22.3%)  stop  0.5h
  SANTADOGE    $12.18 -> $8.76 (-28.1%)  stop  0.7h
  Cheese       $12.02 -> $9.59 (-20.2%)  stop  3.5h
  Grinch       $11.96 -> $8.80 (-26.4%)  stop  1.0h
  SWEENY       $11.90 -> $19.02 (+59.9%)  trail  0.7h
signals skipped by the sizer/risk rules: already_traded_token 533, cooldown_after_loss 15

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
signals skipped by the sizer/risk rules: cs_g:tier_2_excluded 31, cs_g:liquidity_too_low 23, cs_g:tier_3_excluded 4

================================================================
PAPER BOOK H: Mature survivor rotation (age >= 24h, liq >= $100k, fixed TP +35%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $487.12 (-2.6%) | cash $406.73 | open 3 | max drawdown -4.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 12 | win 2/12 (17%) | avg net -6.7% | realized $-19.85 | expectancy $-1.65/trade
exits: stop 8, tp 2, time 2
  (n=12 < 100: noise, not evidence)
open:
  mihao        cost $24.50  now $29.55 (+20.6%)  held 31.2h
  WhiteWhale   cost $24.57  now $26.49 (+7.8%)  held 21.2h
  PsyopAnime   cost $24.35  now $24.35 (+0.0%)  held 0.0h
last trades:
  AgenC        $25.00 -> $21.13 (-15.5%)  stop  24.3h
  Rings        $24.54 -> $33.37 (+36.0%)  tp  11.3h
  neet         $24.74 -> $20.97 (-15.2%)  stop  17.2h
  CLAUDIA      $24.84 -> $22.19 (-10.7%)  time  36.0h
  SOLC         $24.47 -> $19.39 (-20.8%)  stop  0.2h
  STONK        $24.93 -> $22.03 (-11.6%)  time  36.0h
  BANTHROPIC   $24.19 -> $19.58 (-19.1%)  stop  0.2h
  testicle     $24.63 -> $20.85 (-15.3%)  stop  8.7h
signals skipped by the sizer/risk rules: already_traded_token 545, max_open_positions 9

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $465.83 (-6.8%) | cash $345.26 | open 5 | max drawdown -9.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 12 | win 3/12 (25%) | avg net -12.4% | realized $-37.05 | expectancy $-3.09/trade
exits: time 6, stop 5, tp 1
  (n=12 < 100: noise, not evidence)
open:
  baton        cost $24.08  now $22.03 (-8.5%)  held 18.7h
  DOF          cost $23.58  now $27.38 (+16.1%)  held 14.2h
  mihao        cost $23.43  now $25.34 (+8.1%)  held 10.4h
  PINO         cost $23.21  now $24.69 (+6.4%)  held 2.2h
  PsyopAnime   cost $23.39  now $21.12 (-9.7%)  held 0.2h
last trades:
  GTFS         $24.88 -> $28.24 (+13.5%)  time  24.0h
  CLAUDIA      $24.84 -> $22.58 (-9.1%)  time  24.2h
  BANTHROPIC   $23.66 -> $16.48 (-30.4%)  stop  2.2h
  testicle     $23.42 -> $38.03 (+62.4%)  tp  6.8h
  WhiteWhale   $24.07 -> $19.21 (-20.2%)  stop  6.8h
  SOLC         $24.00 -> $15.21 (-36.6%)  stop  3.2h
  Rings        $23.26 -> $21.18 (-8.9%)  time  24.2h
  STONK        $23.36 -> $21.84 (-6.5%)  time  24.0h
signals skipped by the sizer/risk rules: already_traded_token 428, max_open_positions 43

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-20 09:40 UTC
================================================================
equity $466.30 (-6.7%) | cash $392.84 | open 3 | max drawdown -7.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 9 | win 1/9 (11%) | avg net -16.5% | realized $-36.61 | expectancy $-4.07/trade
exits: stop 6, time 3
  (n=9 < 100: noise, not evidence)
open:
  Rings        cost $23.98  now $24.30 (+1.3%)  held 29.2h
  mihao        cost $23.40  now $25.22 (+7.8%)  held 11.2h
  PINO         cost $23.17  now $23.93 (+3.3%)  held 1.7h
last trades:
  JOB          $25.00 -> $19.96 (-20.2%)  stop  11.2h
  LAURA        $24.68 -> $19.20 (-22.2%)  stop  17.0h
  AgenC        $25.00 -> $19.65 (-21.4%)  stop  30.3h
  TWO          $24.80 -> $26.31 (+6.1%)  time  36.0h
  CLAUDIA      $24.87 -> $22.21 (-10.7%)  time  36.0h
  SOLC         $24.10 -> $19.09 (-20.8%)  stop  0.2h
  BANTHROPIC   $23.80 -> $18.62 (-21.8%)  stop  0.3h
  CATE         $24.27 -> $21.57 (-11.1%)  time  36.2h
signals skipped by the sizer/risk rules: already_traded_token 556, max_open_positions 9

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $499.00 (-0.2%) | cash $475.00 | open 1 | max drawdown -0.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
open:
  mihao        cost $25.00  now $24.00 (-4.0%)  held 1.0h

================================================================
PAPER BOOK L: EU/US velocity breakout (08-22 UTC, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $482.29 (-3.5%) | cash $439.09 | open 2 | max drawdown -7.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 6 | win 2/6 (33%) | avg net -7.8% | realized $-12.71 | expectancy $-2.12/trade
exits: stop 4, trail 2
  (n=6 < 100: noise, not evidence)
open:
  Pilly        cost $23.65  now $20.62 (-12.8%)  held 3.0h
  Cheese       cost $24.55  now $22.58 (-8.0%)  held 2.4h
last trades:
  SOLC         $25.00 -> $20.94 (-16.2%)  stop  0.6h
  SPILLY       $25.16 -> $12.37 (-50.8%)  stop  0.2h
  BANTHROPIC   $25.00 -> $30.03 (+20.1%)  trail  1.5h
  Trilly       $25.14 -> $14.30 (-43.1%)  stop  0.2h
  Grinch       $25.14 -> $20.87 (-17.0%)  stop  0.8h
  SWEENY       $23.65 -> $37.88 (+60.2%)  trail  0.7h
signals skipped by the sizer/risk rules: already_traded_token 46

CORESIGHT ARCHIVE (857 calls archived, 857 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             857   857     1.46x    32%     7%
tier 1                   176   176     1.49x    36%     8%
tier 2                   464   464     1.46x    29%     6%
tier 3                   161   161     1.34x    34%     9%
tier 5                    56    56     1.64x    39%     9%
bundler 0%               182   182     1.49x    36%     8%
bundler >0-20%           165   165     1.46x    31%     4%
bundler >20%             510   510     1.44x    32%     7%
smart money 0            271   271     1.49x    33%     9%
smart money 1-4          279   279     1.41x    29%     5%
smart money 5+           307   307     1.52x    34%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
