# TrenchLab report

Updated: 2026-12-22 10:22 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           47590
passed SCOUT         94
  killed by SCORE    9
  killed by AUDIT    43
FINAL PASS           42

top kill reasons at first sighting (a pool can have several):
  too_young                    46767
  few_unique_buyers            45100
  liquidity_low                44243
  volume_below_liquidity       35136
  sells_dominate               14174
  wash_churn                   13119
  overheated                    5149
  missing                       1548
  too_old                        521
  coresight_call                  58

OUTCOMES (median price change from first sighting / first pass; 3113 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   42    +1.1%    -7.9%   -40.8%   -79.0%    48%
SCOUT PASS, killed later     52   +12.2%   +27.5%   -21.6%   -53.6%    60%
KILLED (tracked)           5366    +3.1%    -0.8%   -63.5%    -0.0%    25%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     171    -18.8%       -      11%
coresight_call                 57     -7.6%   +478.4%     7%
wash_churn                     23    -51.0%       -      17%
overheated                     17    -77.3%       -      24%
too_old                        11     -1.8%    +44.8%     0%
liquidity_low                  10     +0.0%    -69.7%     0%
volume_below_liquidity          7     +7.6%    -99.8%    57%
sells_dominate                  2    -48.6%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        43    -61.2%    -99.6%    65%
70-79      35    -39.9%    -75.8%    57%
60-69      11     -3.9%    -55.6%     9%
<60         5    -18.8%    -53.6%    40%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      447     +9.1%    -40.4%    -58.3%    33%
<15%      258    +14.8%     +0.7%     +6.5%    15%
15-30%      2    -15.9%    +37.7%    -44.7%     0%
30%+        8     +1.1%     -3.7%       -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      411     +1.9%    -10.8%    -21.7%    33%
<20%      270    +21.5%     -0.9%    +24.1%    19%
20%+       34    +19.4%     -3.7%       -       3%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      711     +9.9%     -7.8%    -21.0%    26%
20-40%      2   +257.5%   +257.5%       -       0%
40%+        2     +0.0%     +0.0%       -       0%
tokens analysed: 627 | helius credits today: 3719/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   42    29%     -1.6%   -12.3%   -99.2%
   -6%     20%   42    29%     -1.6%   -12.3%   -99.2%
   -6%     30%   42    24%     -2.8%   -13.8%   -99.2%
  -10%     12%   42    31%     -1.7%   -14.6%   -99.2%
  -10%     20%   42    31%     -2.4%   -16.1%   -99.2%
  -10%     30%   42    24%     -4.5%   -17.8%   -99.2%
  -15%     12%   42    33%     -1.7%   -14.8%   -99.2%
  -15%     20%   42    33%     -2.7%   -20.1%   -99.2%
  -15%     30%   42    26%     -5.8%   -20.8%   -99.2%
  -25%     12%   42    36%     -5.7%    -8.8%   -99.3%
  -25%     20%   42    36%     -9.3%   -28.2%   -99.8%
  -25%     30%   42    29%    -15.3%   -29.3%   -99.8%
  best so far: stop -6%, trail from +12% -> avg -1.6% per trade over n=42
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-18 14:50   12-18 14:50   12-20 09:30   12-20 09:30   12-20 09:40
equity                       $508.69       $421.58       $500.00       $352.91       $432.16       $485.52       $490.80       $483.30       $470.02       $469.14
return                         +1.7%        -15.7%         +0.0%        -29.4%        -13.6%         -2.9%         -1.8%         -3.3%         -6.0%         -6.2%
closed trades                     30            22             0            44             9            44             2            12            10             9
win rate                         27%           23%             -           16%            0%           32%            0%           17%           30%           11%
avg net / trade                +2.3%        -15.2%             -        -15.5%        -32.0%         -1.9%        -46.2%         -6.7%        -13.4%        -16.5%
expectancy $/trade            $+0.34        $-3.56             -        $-3.34        $-7.54        $-0.36        $-4.60        $-1.65        $-3.35        $-4.07
max drawdown                  -24.1%        -20.2%          0.0%        -31.9%        -14.7%        -19.1%         -2.6%         -4.9%         -8.7%         -6.4%
open now                           1             0             0             0             0             1             0             2             5             2
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $508.69 (+1.7%) | cash $484.66 | open 1 | max drawdown -24.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 30 | win 8/30 (27%) | avg net +2.3% | realized $+10.17 | expectancy $+0.34/trade
exits: stop 20, trail 10
  (n=30 < 100: noise, not evidence)
open:
  RYOSHI       cost $25.51  now $24.03 (-5.8%)  held 0.2h
last trades:
  BANTHROPIC   $24.64 -> $21.44 (-13.0%)  stop  1.0h
  MYSANTA      $24.47 -> $28.80 (+17.7%)  trail  0.8h
  CC           $24.69 -> $17.93 (-27.4%)  stop  0.2h
  Cheesemas    $24.35 -> $9.48 (-61.1%)  stop  0.2h
  CLANKER      $23.61 -> $22.83 (-3.3%)  trail  3.0h
  Pilly        $23.79 -> $39.72 (+67.0%)  trail  1.8h
  OBLIT        $24.37 -> $19.43 (-20.3%)  stop  0.2h
  SPILLY       $24.12 -> $51.89 (+115.1%)  trail  0.8h
signals skipped by the sizer/risk rules: already_traded_token 155, daily_loss_limit 50, cooldown_after_loss 6, max_open_positions 2

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $421.58 (-15.7%) | cash $421.58 | open 0 | max drawdown -20.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 22 | win 5/22 (23%) | avg net -15.2% | realized $-78.42 | expectancy $-3.56/trade
exits: stop 17, trail 5
  (n=22 < 100: noise, not evidence)
last trades:
  SANTABALLS   $22.08 -> $19.72 (-10.7%)  stop  1.0h
  SCLAUDE      $22.10 -> $23.61 (+6.9%)  trail  1.2h
  DAUGHTER     $22.18 -> $19.46 (-12.3%)  stop  0.3h
  SPEPE        $22.04 -> $19.72 (-10.5%)  stop  0.7h
  BANTHROPIC   $21.92 -> $17.80 (-18.8%)  stop  0.7h
  Cheesemas    $21.72 -> $17.06 (-21.4%)  stop  0.2h
  CC           $21.48 -> $18.36 (-14.5%)  stop  0.2h
  SOLC         $21.33 -> $16.34 (-23.4%)  stop  0.5h
signals skipped by the sizer/risk rules: setup_rejected:few_buyers_now 52, setup_rejected:lp_not_locked 50, setup_rejected:sellers_dominate_now 28, daily_loss_limit 24, setup_rejected:dumping_now 19, setup_rejected:b_fresh 10, setup_rejected:top10_concentrated 9, setup_rejected:volume_dried_up 8, setup_rejected:b_bundled 4, cooldown_after_loss 3, setup_rejected:unknown:lp_lock 1, already_traded_token 1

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
equity $352.91 (-29.4%) | cash $352.91 | open 0 | max drawdown -31.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 44 | win 7/44 (16%) | avg net -15.5% | realized $-147.09 | expectancy $-3.34/trade
exits: stop 34, trail 9, time 1
  (n=44 < 100: noise, not evidence)
last trades:
  Pickles      $19.53 -> $15.09 (-22.8%)  stop  1.2h
  DEDZO        $19.30 -> $14.99 (-22.3%)  stop  0.3h
  Xeet         $19.09 -> $14.68 (-23.1%)  stop  0.3h
  CEPE         $18.87 -> $12.20 (-35.3%)  stop  0.3h
  MIMIC        $18.53 -> $13.14 (-29.1%)  stop  0.2h
  FIESTA       $18.27 -> $12.00 (-34.3%)  stop  0.2h
  RYOSHI       $18.27 -> $14.97 (-18.1%)  stop  0.3h
  LunCoSim     $17.79 -> $14.96 (-15.9%)  stop  0.7h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 52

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
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 75, cs_e:bundler_high 8, cs_e:unknown:lp_lock 1, cs_e:top10_high 1, cs_e:top10_concentrated 1, cs_e:lp_not_locked 1

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $485.52 (-2.9%) | cash $472.00 | open 1 | max drawdown -19.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 44 | win 14/44 (32%) | avg net -1.9% | realized $-15.82 | expectancy $-0.36/trade
exits: stop 29, trail 14, time 1
  (n=44 < 100: noise, not evidence)
open:
  SANTADOGE    cost $12.18  now $13.52 (+11.0%)  held 0.2h
last trades:
  CTOLY        $11.47 -> $5.82 (-49.2%)  stop  0.2h
  CC           $11.33 -> $12.34 (+8.9%)  trail  1.0h
  Cheesemas    $11.33 -> $19.46 (+71.7%)  trail  1.3h
  BTCC         $11.56 -> $8.75 (-24.3%)  stop  0.5h
  CLANKER      $11.49 -> $15.88 (+38.2%)  trail  0.5h
  Pilly        $11.60 -> $21.00 (+81.1%)  trail  2.5h
  SPILLY       $11.83 -> $25.40 (+114.7%)  trail  0.8h
  RYOSHI       $12.17 -> $9.45 (-22.3%)  stop  0.5h
signals skipped by the sizer/risk rules: already_traded_token 478, cooldown_after_loss 13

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
signals skipped by the sizer/risk rules: cs_g:tier_2_excluded 28, cs_g:liquidity_too_low 22, cs_g:tier_3_excluded 4

================================================================
PAPER BOOK H: Mature survivor rotation (age >= 24h, liq >= $100k, fixed TP +35%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $483.30 (-3.3%) | cash $431.08 | open 2 | max drawdown -4.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 12 | win 2/12 (17%) | avg net -6.7% | realized $-19.85 | expectancy $-1.65/trade
exits: stop 8, tp 2, time 2
  (n=12 < 100: noise, not evidence)
open:
  mihao        cost $24.50  now $29.00 (+18.4%)  held 22.0h
  WhiteWhale   cost $24.57  now $23.21 (-5.5%)  held 12.0h
last trades:
  AgenC        $25.00 -> $21.13 (-15.5%)  stop  24.3h
  Rings        $24.54 -> $33.37 (+36.0%)  tp  11.3h
  neet         $24.74 -> $20.97 (-15.2%)  stop  17.2h
  CLAUDIA      $24.84 -> $22.19 (-10.7%)  time  36.0h
  SOLC         $24.47 -> $19.39 (-20.8%)  stop  0.2h
  STONK        $24.93 -> $22.03 (-11.6%)  time  36.0h
  BANTHROPIC   $24.19 -> $19.58 (-19.1%)  stop  0.2h
  testicle     $24.63 -> $20.85 (-15.3%)  stop  8.7h
signals skipped by the sizer/risk rules: already_traded_token 473, max_open_positions 9

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $470.02 (-6.0%) | cash $348.84 | open 5 | max drawdown -8.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 10 | win 3/10 (30%) | avg net -13.4% | realized $-33.45 | expectancy $-3.35/trade
exits: stop 5, time 4, tp 1
  (n=10 < 100: noise, not evidence)
open:
  Rings        cost $23.26  now $26.26 (+12.9%)  held 19.7h
  STONK        cost $23.36  now $22.14 (-5.2%)  held 19.4h
  baton        cost $24.08  now $23.53 (-2.3%)  held 9.5h
  DOF          cost $23.58  now $24.39 (+3.4%)  held 5.0h
  mihao        cost $23.43  now $24.87 (+6.1%)  held 1.2h
last trades:
  AgenC        $25.00 -> $21.35 (-14.6%)  time  24.2h
  TWO          $24.88 -> $29.00 (+16.6%)  time  24.0h
  GTFS         $24.88 -> $28.24 (+13.5%)  time  24.0h
  CLAUDIA      $24.84 -> $22.58 (-9.1%)  time  24.2h
  BANTHROPIC   $23.66 -> $16.48 (-30.4%)  stop  2.2h
  testicle     $23.42 -> $38.03 (+62.4%)  tp  6.8h
  WhiteWhale   $24.07 -> $19.21 (-20.2%)  stop  6.8h
  SOLC         $24.00 -> $15.21 (-36.6%)  stop  3.2h
signals skipped by the sizer/risk rules: already_traded_token 348, max_open_positions 40

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-20 09:40 UTC
================================================================
equity $469.14 (-6.2%) | cash $416.01 | open 2 | max drawdown -6.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 9 | win 1/9 (11%) | avg net -16.5% | realized $-36.61 | expectancy $-4.07/trade
exits: stop 6, time 3
  (n=9 < 100: noise, not evidence)
open:
  Rings        cost $23.98  now $28.37 (+18.3%)  held 20.0h
  mihao        cost $23.40  now $24.76 (+5.8%)  held 2.0h
last trades:
  JOB          $25.00 -> $19.96 (-20.2%)  stop  11.2h
  LAURA        $24.68 -> $19.20 (-22.2%)  stop  17.0h
  AgenC        $25.00 -> $19.65 (-21.4%)  stop  30.3h
  TWO          $24.80 -> $26.31 (+6.1%)  time  36.0h
  CLAUDIA      $24.87 -> $22.21 (-10.7%)  time  36.0h
  SOLC         $24.10 -> $19.09 (-20.8%)  stop  0.2h
  BANTHROPIC   $23.80 -> $18.62 (-21.8%)  stop  0.3h
  CATE         $24.27 -> $21.57 (-11.1%)  time  36.2h
signals skipped by the sizer/risk rules: already_traded_token 479, max_open_positions 9

CORESIGHT ARCHIVE (853 calls archived, 853 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             853   853     1.46x    32%     7%
tier 1                   175   175     1.50x    36%     8%
tier 2                   461   461     1.45x    29%     6%
tier 3                   161   161     1.34x    34%     9%
tier 5                    56    56     1.64x    39%     9%
bundler 0%               181   181     1.49x    35%     8%
bundler >0-20%           164   164     1.46x    30%     4%
bundler >20%             508   508     1.44x    31%     7%
smart money 0            269   269     1.49x    33%     9%
smart money 1-4          277   277     1.41x    29%     5%
smart money 5+           307   307     1.51x    34%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
