# TrenchLab report

Updated: 2026-12-21 15:22 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           41670
passed SCOUT         85
  killed by SCORE    9
  killed by AUDIT    41
FINAL PASS           35

top kill reasons at first sighting (a pool can have several):
  too_young                    40926
  few_unique_buyers            39483
  liquidity_low                38713
  volume_below_liquidity       30679
  sells_dominate               12417
  wash_churn                   11563
  overheated                    4495
  missing                       1376
  too_old                        481
  coresight_call                  53

OUTCOMES (median price change from first sighting / first pass; 2697 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   35    +1.8%    -9.4%   -44.0%   -75.8%    49%
SCOUT PASS, killed later     50   +12.2%   +27.5%   -21.6%   -20.6%    58%
KILLED (tracked)           4689    +3.3%    -0.7%   -58.4%    -0.0%    25%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     153     -2.7%       -      10%
coresight_call                 52     -3.0%   +478.4%     6%
wash_churn                     19    -90.6%       -      21%
overheated                     15    -67.5%       -      20%
too_old                        11     -1.8%    +44.8%     0%
liquidity_low                   9     +0.0%    -69.7%     0%
volume_below_liquidity          7     +7.6%    -99.8%    57%
sells_dominate                  2    -48.6%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        41    -50.7%    -99.6%    61%
70-79      30    -64.6%    -75.9%    60%
60-69       9     -3.9%    -29.4%    11%
<60         5    -18.8%     +5.1%    40%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      402     +7.7%    -35.3%    -34.4%    33%
<15%      226    +17.3%     +0.9%     +4.0%    15%
15-30%      2    -15.9%    +37.7%    -44.7%     0%
30%+        7    +12.8%     +1.1%       -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      362     +1.4%     -9.7%    -17.2%    33%
<20%      245    +22.8%     -0.4%    -24.4%    19%
20%+       30    +20.2%     +1.1%       -       3%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      633    +10.6%     -7.4%    -17.7%    26%
20-40%      2   +257.5%   +257.5%       -       0%
40%+        2     +0.0%     +0.0%       -       0%
tokens analysed: 560 | helius credits today: 6179/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   35    29%     -3.4%   -12.4%   -99.2%
   -6%     20%   35    29%     -3.4%   -12.4%   -99.2%
   -6%     30%   35    23%     -4.8%   -14.3%   -99.2%
  -10%     12%   35    31%     -3.6%   -14.8%   -99.2%
  -10%     20%   35    31%     -4.4%   -16.4%   -99.2%
  -10%     30%   35    23%     -6.6%   -18.0%   -99.2%
  -15%     12%   35    34%     -3.6%   -19.0%   -99.2%
  -15%     20%   35    34%     -4.8%   -20.3%   -99.2%
  -15%     30%   35    26%     -8.0%   -20.5%   -99.2%
  -25%     12%   35    37%     -8.2%   -10.5%   -99.3%
  -25%     20%   35    37%    -12.5%   -28.7%   -99.8%
  -25%     30%   35    29%    -19.0%   -30.3%   -99.8%
  best so far: stop -6%, trail from +12% -> avg -3.4% per trade over n=35
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-18 14:50   12-18 14:50   12-20 09:30   12-20 09:30   12-20 09:40
equity                       $493.83       $438.47       $500.00       $385.68       $446.18       $458.86       $494.22       $494.01       $471.63       $484.92
return                         -1.2%        -12.3%         +0.0%        -22.9%        -10.8%         -8.2%         -1.2%         -1.2%         -5.7%         -3.0%
closed trades                     24            18             0            37             7            36             1             5             7             3
win rate                         25%           28%             -           19%            0%           25%            0%           20%           29%            0%
avg net / trade                -0.0%        -14.3%             -        -13.6%        -32.1%         -8.3%        -57.8%         -4.7%        -19.9%        -23.1%
expectancy $/trade            $-0.26        $-3.42             -        $-3.08        $-7.69        $-1.14        $-5.78        $-1.18        $-4.91        $-5.74
max drawdown                  -24.1%        -17.0%          0.0%        -27.0%        -12.0%        -19.1%         -1.9%         -3.0%         -8.7%         -4.5%
open now                           0             0             0             1             0             0             0             5             3             5
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $493.83 (-1.2%) | cash $493.83 | open 0 | max drawdown -24.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 24 | win 6/24 (25%) | avg net -0.0% | realized $-6.17 | expectancy $-0.26/trade
exits: stop 17, trail 7
  (n=24 < 100: noise, not evidence)
last trades:
  DOGEMAS      $23.42 -> $0.84 (-96.4%)  stop  0.5h
  Dariowa      $22.29 -> $19.32 (-13.3%)  stop  0.2h
  SCLAUDE      $22.14 -> $16.11 (-27.2%)  stop  0.3h
  Cheese       $21.84 -> $36.57 (+67.5%)  trail  0.7h
  SOLC         $22.58 -> $39.12 (+73.2%)  trail  0.7h
  SPEPE        $23.41 -> $47.96 (+104.9%)  trail  1.0h
  BANTHROPIC   $24.64 -> $21.44 (-13.0%)  stop  1.0h
  MYSANTA      $24.47 -> $28.80 (+17.7%)  trail  0.8h
signals skipped by the sizer/risk rules: already_traded_token 113, daily_loss_limit 50, cooldown_after_loss 6, max_open_positions 2

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $438.47 (-12.3%) | cash $438.47 | open 0 | max drawdown -17.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 18 | win 5/18 (28%) | avg net -14.3% | realized $-61.53 | expectancy $-3.42/trade
exits: stop 13, trail 5
  (n=18 < 100: noise, not evidence)
last trades:
  Santa        $23.13 -> $18.98 (-18.0%)  stop  0.3h
  CLAV         $22.92 -> $8.98 (-60.8%)  stop  0.2h
  SixM         $22.22 -> $19.45 (-12.5%)  stop  0.3h
  INUTILITY    $22.21 -> $24.91 (+12.2%)  trail  3.7h
  SANTABALLS   $22.08 -> $19.72 (-10.7%)  stop  1.0h
  SCLAUDE      $22.10 -> $23.61 (+6.9%)  trail  1.2h
  DAUGHTER     $22.18 -> $19.46 (-12.3%)  stop  0.3h
  SPEPE        $22.04 -> $19.72 (-10.5%)  stop  0.7h
signals skipped by the sizer/risk rules: setup_rejected:lp_not_locked 43, setup_rejected:few_buyers_now 34, daily_loss_limit 24, setup_rejected:sellers_dominate_now 21, setup_rejected:dumping_now 18, setup_rejected:b_fresh 10, setup_rejected:top10_concentrated 9, setup_rejected:volume_dried_up 8, cooldown_after_loss 3, setup_rejected:unknown:lp_lock 1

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
equity $385.68 (-22.9%) | cash $366.77 | open 1 | max drawdown -27.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 37 | win 7/37 (19%) | avg net -13.6% | realized $-113.93 | expectancy $-3.08/trade
exits: stop 27, trail 9, time 1
  (n=37 < 100: noise, not evidence)
open:
  DEDZO        cost $19.30  now $18.90 (-2.1%)  held 0.2h
last trades:
  NIKUMARU     $20.13 -> $19.33 (-4.0%)  time  12.0h
  ROOTBIT      $20.09 -> $16.83 (-16.2%)  stop  0.2h
  REINAI       $19.93 -> $0.74 (-96.3%)  stop  0.2h
  Hoppy        $18.97 -> $45.19 (+138.2%)  trail  1.2h
  SLOP         $20.14 -> $14.79 (-26.5%)  stop  0.2h
  Pablito      $20.28 -> $14.06 (-30.7%)  stop  0.8h
  MIRIN        $19.70 -> $16.23 (-17.6%)  stop  0.3h
  Pickles      $19.53 -> $15.09 (-22.8%)  stop  1.2h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 49

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $446.18 (-10.8%) | cash $446.18 | open 0 | max drawdown -12.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 7 | win 0/7 (0%) | avg net -32.1% | realized $-53.82 | expectancy $-7.69/trade
exits: stop 6, trail 1
  (n=7 < 100: noise, not evidence)
last trades:
  PUSHUP98     $25.00 -> $23.92 (-4.3%)  trail  0.3h
  REVV         $24.95 -> $20.38 (-18.3%)  stop  0.2h
  PQC          $24.72 -> $20.91 (-15.4%)  stop  0.3h
  KING         $24.53 -> $14.25 (-41.9%)  stop  0.8h
  REINAI       $24.01 -> $0.90 (-96.3%)  stop  0.2h
  Pablito      $22.86 -> $15.85 (-30.7%)  stop  0.8h
  MIRIN        $22.51 -> $18.55 (-17.6%)  stop  0.3h
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 70, cs_e:bundler_high 7, cs_e:unknown:lp_lock 1, cs_e:top10_high 1, cs_e:top10_concentrated 1

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $458.86 (-8.2%) | cash $458.86 | open 0 | max drawdown -19.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 36 | win 9/36 (25%) | avg net -8.3% | realized $-41.14 | expectancy $-1.14/trade
exits: stop 26, trail 9, time 1
  (n=36 < 100: noise, not evidence)
last trades:
  SCLAUDE      $11.08 -> $8.37 (-24.5%)  stop  0.6h
  Dariowa      $11.08 -> $3.90 (-64.8%)  stop  3.1h
  SOLC         $10.54 -> $7.95 (-24.6%)  stop  0.5h
  SAKURA       $11.28 -> $10.46 (-7.3%)  time  12.2h
  PEARL        $10.53 -> $8.39 (-20.3%)  stop  3.7h
  SPEPE        $10.42 -> $21.30 (+104.4%)  trail  1.0h
  BANTHROPIC   $10.66 -> $41.00 (+284.6%)  trail  2.5h
  MYSANTA      $11.42 -> $13.41 (+17.4%)  trail  0.8h
signals skipped by the sizer/risk rules: already_traded_token 327, cooldown_after_loss 13

================================================================
PAPER BOOK G: CoreSight Tier 1/5 clean (wide -25% stop, +50% trail)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $494.22 (-1.2%) | cash $494.22 | open 0 | max drawdown -1.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 0/1 (0%) | avg net -57.8% | realized $-5.78 | expectancy $-5.78/trade
exits: stop 1
  (n=1 < 100: noise, not evidence)
last trades:
  MIRIN        $10.00 -> $4.22 (-57.8%)  stop  2.3h
signals skipped by the sizer/risk rules: cs_g:tier_2_excluded 25, cs_g:liquidity_too_low 18, cs_g:tier_3_excluded 3

================================================================
PAPER BOOK H: Mature survivor rotation (age >= 24h, liq >= $100k, fixed TP +35%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $494.01 (-1.2%) | cash $370.56 | open 5 | max drawdown -3.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 5 | win 1/5 (20%) | avg net -4.7% | realized $-5.89 | expectancy $-1.18/trade
exits: stop 4, tp 1
  (n=5 < 100: noise, not evidence)
open:
  CLAUDIA      cost $24.84  now $23.04 (-7.3%)  held 28.4h
  STONK        cost $24.93  now $22.75 (-8.7%)  held 25.9h
  neet         cost $24.74  now $22.99 (-7.1%)  held 11.9h
  Rings        cost $24.54  now $30.23 (+23.2%)  held 7.7h
  mihao        cost $24.50  now $24.44 (-0.2%)  held 3.0h
last trades:
  LAMPORT      $25.00 -> $21.24 (-15.0%)  stop  1.5h
  JOB          $24.83 -> $21.10 (-15.0%)  stop  9.2h
  LAURA        $24.75 -> $20.93 (-15.4%)  stop  3.3h
  TWO          $24.78 -> $34.08 (+37.5%)  tp  12.3h
  AgenC        $25.00 -> $21.13 (-15.5%)  stop  24.3h
signals skipped by the sizer/risk rules: already_traded_token 247, max_open_positions 9

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $471.63 (-5.7%) | cash $395.56 | open 3 | max drawdown -8.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 7 | win 2/7 (29%) | avg net -19.9% | realized $-34.40 | expectancy $-4.91/trade
exits: time 4, stop 3
  (n=7 < 100: noise, not evidence)
open:
  testicle     cost $23.42  now $26.12 (+11.5%)  held 1.2h
  Rings        cost $23.26  now $26.81 (+15.3%)  held 0.7h
  STONK        cost $23.36  now $23.13 (-1.0%)  held 0.4h
last trades:
  LAMPORT      $24.96 -> $19.21 (-23.1%)  stop  2.8h
  USFF         $25.00 -> $1.96 (-92.1%)  stop  19.3h
  AgenC        $25.00 -> $21.35 (-14.6%)  time  24.2h
  TWO          $24.88 -> $29.00 (+16.6%)  time  24.0h
  GTFS         $24.88 -> $28.24 (+13.5%)  time  24.0h
  CLAUDIA      $24.84 -> $22.58 (-9.1%)  time  24.2h
  BANTHROPIC   $23.66 -> $16.48 (-30.4%)  stop  2.2h
signals skipped by the sizer/risk rules: already_traded_token 196, max_open_positions 38

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-20 09:40 UTC
================================================================
equity $484.92 (-3.0%) | cash $359.86 | open 5 | max drawdown -4.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 3 | win 0/3 (0%) | avg net -23.1% | realized $-17.22 | expectancy $-5.74/trade
exits: stop 3
  (n=3 < 100: noise, not evidence)
open:
  AgenC        cost $25.00  now $20.26 (-19.0%)  held 29.7h
  TWO          cost $24.80  now $31.08 (+25.3%)  held 28.5h
  CLAUDIA      cost $24.87  now $23.06 (-7.3%)  held 28.4h
  CATE         cost $24.27  now $21.68 (-10.7%)  held 18.4h
  Rings        cost $23.98  now $28.97 (+20.8%)  held 1.0h
last trades:
  LAMPORT      $25.00 -> $18.30 (-26.8%)  stop  3.0h
  JOB          $25.00 -> $19.96 (-20.2%)  stop  11.2h
  LAURA        $24.68 -> $19.20 (-22.2%)  stop  17.0h
signals skipped by the sizer/risk rules: already_traded_token 284, max_open_positions 9

CORESIGHT ARCHIVE (843 calls archived, 843 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             843   843     1.46x    32%     7%
tier 1                   173   173     1.49x    35%     8%
tier 2                   457   457     1.46x    29%     5%
tier 3                   160   160     1.33x    34%     9%
tier 5                    53    53     1.67x    40%     9%
bundler 0%               179   179     1.49x    35%     8%
bundler >0-20%           162   162     1.47x    31%     4%
bundler >20%             502   502     1.44x    31%     7%
smart money 0            266   266     1.49x    33%     9%
smart money 1-4          272   272     1.40x    29%     5%
smart money 5+           305   305     1.52x    34%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
