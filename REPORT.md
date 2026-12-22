# TrenchLab report

Updated: 2026-12-22 15:00 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           48994
passed SCOUT         100
  killed by SCORE    11
  killed by AUDIT    47
FINAL PASS           42

top kill reasons at first sighting (a pool can have several):
  too_young                    48154
  few_unique_buyers            46417
  liquidity_low                45576
  volume_below_liquidity       36162
  sells_dominate               14578
  wash_churn                   13475
  overheated                    5312
  missing                       1566
  too_old                        528
  coresight_call                  60

OUTCOMES (median price change from first sighting / first pass; 3199 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   42    +1.5%    -7.4%   -39.9%   -81.2%    48%
SCOUT PASS, killed later     58   +12.4%   +28.8%   -21.6%   -53.6%    53%
KILLED (tracked)           5565    +3.0%    -0.8%   -63.9%    -0.0%    25%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     176    -18.8%       -      11%
coresight_call                 59    -11.6%   +478.4%     7%
wash_churn                     23    -51.0%       -      17%
overheated                     18    -77.3%       -      22%
too_old                        11     -1.8%    +44.8%     0%
liquidity_low                  10     +0.0%    -69.7%     0%
volume_below_liquidity          7     +7.6%    -99.8%    57%
sells_dominate                  2    -48.6%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        45    -54.2%    -99.5%    62%
70-79      38    -39.5%    -75.8%    53%
60-69      10    -13.0%    -55.8%    10%
<60         7    -18.8%    -53.6%    29%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      458    +10.2%    -39.9%    -67.2%    33%
<15%      268    +11.5%     +0.6%     +6.5%    16%
15-30%      3     -0.6%    +37.7%    -44.7%     0%
30%+        8     +1.1%     -3.7%       -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      422     +2.3%    -10.8%    -24.9%    32%
<20%      280    +21.8%     -1.6%    +24.1%    20%
20%+       35    +20.2%     -3.7%       -       3%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      733    +10.4%     -7.8%    -23.0%    26%
20-40%      2   +257.5%   +257.5%       -       0%
40%+        2     +0.0%     +0.0%       -       0%
tokens analysed: 643 | helius credits today: 5377/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   42    29%     -1.6%   -12.3%   -99.2%
   -6%     20%   42    29%     -2.0%   -12.8%   -99.2%
   -6%     30%   42    24%     -3.2%   -14.3%   -99.2%
  -10%     12%   42    31%     -1.7%   -14.6%   -99.2%
  -10%     20%   42    31%     -2.8%   -17.0%   -99.2%
  -10%     30%   42    24%     -4.9%   -18.5%   -99.2%
  -15%     12%   42    33%     -1.7%   -14.8%   -99.2%
  -15%     20%   42    33%     -3.1%   -20.3%   -99.2%
  -15%     30%   42    26%     -6.2%   -21.2%   -99.2%
  -25%     12%   42    36%     -5.7%    -8.5%   -99.3%
  -25%     20%   42    36%     -9.9%   -28.5%   -99.8%
  -25%     30%   42    29%    -15.9%   -29.7%   -99.8%
  best so far: stop -6%, trail from +12% -> avg -1.6% per trade over n=42
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J             K             L
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-18 14:50   12-18 14:50   12-20 09:30   12-20 09:30   12-20 09:40   12-22 13:00   12-22 13:00
equity                       $504.45       $417.88       $500.00       $351.84       $432.16       $478.63       $490.80       $485.77       $464.63       $462.73       $500.00       $506.83
return                         +0.9%        -16.4%         +0.0%        -29.6%        -13.6%         -4.3%         -1.8%         -2.8%         -7.1%         -7.5%         +0.0%         +1.4%
closed trades                     31            23             0            44             9            45             2            12            11             9             0             1
win rate                         26%           22%             -           16%            0%           31%            0%           17%           27%           11%             -            0%
avg net / trade                +1.5%        -15.3%             -        -15.5%        -32.0%         -2.4%        -46.2%         -6.7%        -13.0%        -16.5%             -        -16.2%
expectancy $/trade            $+0.14        $-3.57             -        $-3.34        $-7.54        $-0.43        $-4.60        $-1.65        $-3.23        $-4.07             -        $-4.06
max drawdown                  -24.1%        -20.9%          0.0%        -32.1%        -14.7%        -19.1%         -2.6%         -4.9%         -8.8%         -7.5%          0.0%         -0.5%
open now                           0             0             0             1             0             1             0             2             4             2             0             1
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $504.45 (+0.9%) | cash $504.45 | open 0 | max drawdown -24.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 31 | win 8/31 (26%) | avg net +1.5% | realized $+4.45 | expectancy $+0.14/trade
exits: stop 21, trail 10
  (n=31 < 100: noise, not evidence)
last trades:
  MYSANTA      $24.47 -> $28.80 (+17.7%)  trail  0.8h
  CC           $24.69 -> $17.93 (-27.4%)  stop  0.2h
  Cheesemas    $24.35 -> $9.48 (-61.1%)  stop  0.2h
  CLANKER      $23.61 -> $22.83 (-3.3%)  trail  3.0h
  Pilly        $23.79 -> $39.72 (+67.0%)  trail  1.8h
  OBLIT        $24.37 -> $19.43 (-20.3%)  stop  0.2h
  SPILLY       $24.12 -> $51.89 (+115.1%)  trail  0.8h
  RYOSHI       $25.51 -> $19.79 (-22.4%)  stop  1.2h
signals skipped by the sizer/risk rules: already_traded_token 160, daily_loss_limit 50, cooldown_after_loss 6, max_open_positions 2

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $417.88 (-16.4%) | cash $417.88 | open 0 | max drawdown -20.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 23 | win 5/23 (22%) | avg net -15.3% | realized $-82.12 | expectancy $-3.57/trade
exits: stop 18, trail 5
  (n=23 < 100: noise, not evidence)
last trades:
  SCLAUDE      $22.10 -> $23.61 (+6.9%)  trail  1.2h
  DAUGHTER     $22.18 -> $19.46 (-12.3%)  stop  0.3h
  SPEPE        $22.04 -> $19.72 (-10.5%)  stop  0.7h
  BANTHROPIC   $21.92 -> $17.80 (-18.8%)  stop  0.7h
  Cheesemas    $21.72 -> $17.06 (-21.4%)  stop  0.2h
  CC           $21.48 -> $18.36 (-14.5%)  stop  0.2h
  SOLC         $21.33 -> $16.34 (-23.4%)  stop  0.5h
  SPILLY       $21.08 -> $17.38 (-17.5%)  stop  0.2h
signals skipped by the sizer/risk rules: setup_rejected:few_buyers_now 60, setup_rejected:lp_not_locked 50, setup_rejected:sellers_dominate_now 29, daily_loss_limit 24, setup_rejected:dumping_now 19, setup_rejected:b_fresh 10, setup_rejected:top10_concentrated 9, setup_rejected:volume_dried_up 8, setup_rejected:b_bundled 4, cooldown_after_loss 3, setup_rejected:unknown:lp_lock 1, already_traded_token 1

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
equity $351.84 (-29.6%) | cash $335.26 | open 1 | max drawdown -32.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 44 | win 7/44 (16%) | avg net -15.5% | realized $-147.09 | expectancy $-3.34/trade
exits: stop 34, trail 9, time 1
  (n=44 < 100: noise, not evidence)
open:
  Popcat       cost $17.65  now $16.58 (-6.1%)  held 0.3h
last trades:
  Pickles      $19.53 -> $15.09 (-22.8%)  stop  1.2h
  DEDZO        $19.30 -> $14.99 (-22.3%)  stop  0.3h
  Xeet         $19.09 -> $14.68 (-23.1%)  stop  0.3h
  CEPE         $18.87 -> $12.20 (-35.3%)  stop  0.3h
  MIMIC        $18.53 -> $13.14 (-29.1%)  stop  0.2h
  FIESTA       $18.27 -> $12.00 (-34.3%)  stop  0.2h
  RYOSHI       $18.27 -> $14.97 (-18.1%)  stop  0.3h
  LunCoSim     $17.79 -> $14.96 (-15.9%)  stop  0.7h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 53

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
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 77, cs_e:bundler_high 8, cs_e:unknown:lp_lock 1, cs_e:top10_high 1, cs_e:top10_concentrated 1, cs_e:lp_not_locked 1

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $478.63 (-4.3%) | cash $468.74 | open 1 | max drawdown -19.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 45 | win 14/45 (31%) | avg net -2.4% | realized $-19.24 | expectancy $-0.43/trade
exits: stop 30, trail 14, time 1
  (n=45 < 100: noise, not evidence)
open:
  Cheese       cost $12.02  now $9.89 (-17.7%)  held 3.5h
last trades:
  CC           $11.33 -> $12.34 (+8.9%)  trail  1.0h
  Cheesemas    $11.33 -> $19.46 (+71.7%)  trail  1.3h
  BTCC         $11.56 -> $8.75 (-24.3%)  stop  0.5h
  CLANKER      $11.49 -> $15.88 (+38.2%)  trail  0.5h
  Pilly        $11.60 -> $21.00 (+81.1%)  trail  2.5h
  SPILLY       $11.83 -> $25.40 (+114.7%)  trail  0.8h
  RYOSHI       $12.17 -> $9.45 (-22.3%)  stop  0.5h
  SANTADOGE    $12.18 -> $8.76 (-28.1%)  stop  0.7h
signals skipped by the sizer/risk rules: already_traded_token 492, cooldown_after_loss 13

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
signals skipped by the sizer/risk rules: cs_g:tier_2_excluded 30, cs_g:liquidity_too_low 22, cs_g:tier_3_excluded 4

================================================================
PAPER BOOK H: Mature survivor rotation (age >= 24h, liq >= $100k, fixed TP +35%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $485.77 (-2.8%) | cash $431.08 | open 2 | max drawdown -4.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 12 | win 2/12 (17%) | avg net -6.7% | realized $-19.85 | expectancy $-1.65/trade
exits: stop 8, tp 2, time 2
  (n=12 < 100: noise, not evidence)
open:
  mihao        cost $24.50  now $28.06 (+14.5%)  held 26.7h
  WhiteWhale   cost $24.57  now $26.62 (+8.3%)  held 16.7h
last trades:
  AgenC        $25.00 -> $21.13 (-15.5%)  stop  24.3h
  Rings        $24.54 -> $33.37 (+36.0%)  tp  11.3h
  neet         $24.74 -> $20.97 (-15.2%)  stop  17.2h
  CLAUDIA      $24.84 -> $22.19 (-10.7%)  time  36.0h
  SOLC         $24.47 -> $19.39 (-20.8%)  stop  0.2h
  STONK        $24.93 -> $22.03 (-11.6%)  time  36.0h
  BANTHROPIC   $24.19 -> $19.58 (-19.1%)  stop  0.2h
  testicle     $24.63 -> $20.85 (-15.3%)  stop  8.7h
signals skipped by the sizer/risk rules: already_traded_token 498, max_open_positions 9

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $464.63 (-7.1%) | cash $370.02 | open 4 | max drawdown -8.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 11 | win 3/11 (27%) | avg net -13.0% | realized $-35.53 | expectancy $-3.23/trade
exits: stop 5, time 5, tp 1
  (n=11 < 100: noise, not evidence)
open:
  STONK        cost $23.36  now $21.94 (-6.1%)  held 24.0h
  baton        cost $24.08  now $22.62 (-6.0%)  held 14.2h
  DOF          cost $23.58  now $25.99 (+10.2%)  held 9.7h
  mihao        cost $23.43  now $24.06 (+2.7%)  held 5.8h
last trades:
  TWO          $24.88 -> $29.00 (+16.6%)  time  24.0h
  GTFS         $24.88 -> $28.24 (+13.5%)  time  24.0h
  CLAUDIA      $24.84 -> $22.58 (-9.1%)  time  24.2h
  BANTHROPIC   $23.66 -> $16.48 (-30.4%)  stop  2.2h
  testicle     $23.42 -> $38.03 (+62.4%)  tp  6.8h
  WhiteWhale   $24.07 -> $19.21 (-20.2%)  stop  6.8h
  SOLC         $24.00 -> $15.21 (-36.6%)  stop  3.2h
  Rings        $23.26 -> $21.18 (-8.9%)  time  24.2h
signals skipped by the sizer/risk rules: already_traded_token 380, max_open_positions 43

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-20 09:40 UTC
================================================================
equity $462.73 (-7.5%) | cash $416.01 | open 2 | max drawdown -7.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 9 | win 1/9 (11%) | avg net -16.5% | realized $-36.61 | expectancy $-4.07/trade
exits: stop 6, time 3
  (n=9 < 100: noise, not evidence)
open:
  Rings        cost $23.98  now $22.77 (-5.1%)  held 24.7h
  mihao        cost $23.40  now $23.95 (+2.4%)  held 6.7h
last trades:
  JOB          $25.00 -> $19.96 (-20.2%)  stop  11.2h
  LAURA        $24.68 -> $19.20 (-22.2%)  stop  17.0h
  AgenC        $25.00 -> $19.65 (-21.4%)  stop  30.3h
  TWO          $24.80 -> $26.31 (+6.1%)  time  36.0h
  CLAUDIA      $24.87 -> $22.21 (-10.7%)  time  36.0h
  SOLC         $24.10 -> $19.09 (-20.8%)  stop  0.2h
  BANTHROPIC   $23.80 -> $18.62 (-21.8%)  stop  0.3h
  CATE         $24.27 -> $21.57 (-11.1%)  time  36.2h
signals skipped by the sizer/risk rules: already_traded_token 505, max_open_positions 9

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: - | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)

================================================================
PAPER BOOK L: EU/US velocity breakout (08-22 UTC, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $506.83 (+1.4%) | cash $470.94 | open 1 | max drawdown -0.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 0/1 (0%) | avg net -16.2% | realized $-4.06 | expectancy $-4.06/trade
exits: stop 1
  (n=1 < 100: noise, not evidence)
open:
  BANTHROPIC   cost $25.00  now $35.89 (+43.6%)  held 0.8h
last trades:
  SOLC         $25.00 -> $20.94 (-16.2%)  stop  0.6h
signals skipped by the sizer/risk rules: already_traded_token 7

CORESIGHT ARCHIVE (855 calls archived, 854 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             855   854     1.46x    32%     7%
tier 1                   175   175     1.50x    36%     8%
tier 2                   463   462     1.46x    29%     6%
tier 3                   161   161     1.34x    34%     9%
tier 5                    56    56     1.64x    39%     9%
bundler 0%               181   181     1.49x    35%     8%
bundler >0-20%           165   164     1.46x    30%     4%
bundler >20%             509   509     1.45x    32%     7%
smart money 0            270   270     1.49x    33%     9%
smart money 1-4          278   277     1.41x    29%     5%
smart money 5+           307   307     1.52x    34%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
