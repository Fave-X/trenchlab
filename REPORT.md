# TrenchLab report

Updated: 2026-12-24 17:12 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           64328
passed SCOUT         131
  killed by SCORE    15
  killed by AUDIT    57
FINAL PASS           59

top kill reasons at first sighting (a pool can have several):
  too_young                    63262
  few_unique_buyers            61199
  liquidity_low                59617
  volume_below_liquidity       47774
  sells_dominate               19345
  wash_churn                   17736
  overheated                    6866
  missing                       2291
  too_old                        669
  coresight_call                  73

OUTCOMES (median price change from first sighting / first pass; 4165 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   59    -3.3%   -13.3%   -44.0%   -81.2%    56%
SCOUT PASS, killed later     72   +10.5%   +25.5%    -1.7%   -20.6%    56%
KILLED (tracked)           7164    +1.9%    -0.9%   -65.3%    -0.9%    26%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     201    -26.6%       -      13%
coresight_call                 72    -11.6%   +478.4%     6%
wash_churn                     33    -51.0%       -      27%
overheated                     20    -72.4%       -      30%
too_old                        18     -1.8%     +2.8%     6%
liquidity_low                  15     +5.1%    -84.5%    27%
volume_below_liquidity          7     +7.6%    -99.8%    57%
sells_dominate                  2    -48.6%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        61    -43.7%    -99.5%    62%
70-79      50    -38.3%    -75.9%    56%
60-69      13    -22.1%    -55.6%    31%
<60         7    -18.8%    -53.6%    43%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      573     +6.6%    -21.7%    -73.9%    35%
<15%      345     +5.1%     +0.2%     +3.9%    16%
15-30%      4    +13.5%     -9.7%    -44.7%    50%
30%+       12     +1.0%     -4.4%     -0.2%     0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      569     +1.1%     -3.9%    -24.9%    32%
<20%      326    +20.0%     -7.2%    -50.2%    22%
20%+       39    +19.4%     +1.1%       -       3%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      928     +5.1%     -4.0%    -24.9%    27%
20-40%      3   +149.9%   +201.9%       -      33%
40%+        3     +0.0%     +0.0%       -       0%
tokens analysed: 775 | helius credits today: 5741/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   59    24%     -7.8%   -13.3%   -99.4%
   -6%     20%   59    24%     -8.1%   -14.3%   -99.4%
   -6%     30%   59    20%     -9.2%   -14.5%   -99.4%
  -10%     12%   59    27%     -7.9%   -15.8%   -99.4%
  -10%     20%   59    27%     -8.6%   -17.7%   -99.4%
  -10%     30%   59    22%    -10.5%   -18.5%   -99.4%
  -15%     12%   59    29%     -8.2%   -19.0%   -99.4%
  -15%     20%   59    29%     -9.2%   -20.3%   -99.4%
  -15%     30%   59    24%    -11.9%   -21.3%   -99.4%
  -25%     12%   59    31%    -11.7%   -15.6%   -99.4%
  -25%     20%   59    32%    -14.8%   -28.4%   -99.8%
  -25%     30%   59    27%    -20.3%   -30.1%   -99.8%
  best so far: stop -6%, trail from +12% -> avg -7.8% per trade over n=59
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J             K             L
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-18 14:50   12-18 14:50   12-20 09:30   12-20 09:30   12-20 09:40   12-22 13:00   12-22 13:00
equity                       $463.40       $394.75       $500.00       $354.89       $432.16       $433.00       $490.80       $489.51       $433.44       $486.22       $481.25       $401.48
return                         -7.3%        -21.0%         +0.0%        -29.0%        -13.6%        -13.4%         -1.8%         -2.1%        -13.3%         -2.8%         -3.7%        -19.7%
closed trades                     38            29             0            50             9            70             2            18            22            16             8            20
win rate                         26%           21%             -           22%            0%           27%            0%           28%           27%           25%           38%           20%
avg net / trade                -3.1%        -16.1%             -        -13.3%        -32.0%         -7.4%        -46.2%         -2.3%        -14.1%         -3.1%         -8.0%        -21.3%
expectancy $/trade            $-0.96        $-3.63             -        $-2.90        $-7.54        $-0.96        $-4.60        $-0.58        $-3.33        $-0.83        $-1.96        $-4.93
max drawdown                  -24.1%        -25.2%          0.0%        -34.2%        -14.7%        -19.1%         -2.6%         -5.1%        -15.6%         -7.9%         -4.3%        -21.2%
open now                           0             0             0             0             0             1             0             5             4             3             3             1
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $463.40 (-7.3%) | cash $463.40 | open 0 | max drawdown -24.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 38 | win 10/38 (26%) | avg net -3.1% | realized $-36.60 | expectancy $-0.96/trade
exits: stop 26, trail 12
  (n=38 < 100: noise, not evidence)
last trades:
  RYOSHI       $25.51 -> $19.79 (-22.4%)  stop  1.2h
  Grinch       $25.22 -> $21.55 (-14.6%)  stop  0.2h
  GRINCH       $25.04 -> $29.38 (+17.3%)  trail  0.5h
  ZSHIB        $25.26 -> $21.05 (-16.6%)  stop  0.2h
  ZEPE         $25.05 -> $7.01 (-72.0%)  stop  0.2h
  SOLG         $25.05 -> $22.47 (-10.3%)  stop  0.2h
  GPRO         $24.01 -> $31.41 (+30.8%)  trail  1.0h
  ZOLC         $24.38 -> $0.09 (-99.6%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 227, daily_loss_limit 109, cooldown_after_loss 6, max_open_positions 2

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $394.75 (-21.0%) | cash $394.75 | open 0 | max drawdown -25.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 29 | win 6/29 (21%) | avg net -16.1% | realized $-105.25 | expectancy $-3.63/trade
exits: stop 22, trail 7
  (n=29 < 100: noise, not evidence)
last trades:
  SOLC         $21.33 -> $16.34 (-23.4%)  stop  0.5h
  SPILLY       $21.08 -> $17.38 (-17.5%)  stop  0.2h
  Grinch       $20.89 -> $17.77 (-14.9%)  stop  0.7h
  SWEENY       $20.74 -> $21.20 (+2.2%)  trail  0.8h
  zSDOGE       $20.76 -> $18.81 (-9.4%)  trail  0.3h
  NOCLAUDE     $20.66 -> $18.37 (-11.1%)  stop  1.7h
  GPRO         $20.55 -> $16.78 (-18.4%)  stop  1.0h
  XMAS         $20.36 -> $7.89 (-61.2%)  stop  0.2h
signals skipped by the sizer/risk rules: setup_rejected:lp_not_locked 96, setup_rejected:few_buyers_now 67, setup_rejected:sellers_dominate_now 41, setup_rejected:dumping_now 36, daily_loss_limit 36, setup_rejected:b_fresh 10, setup_rejected:volume_dried_up 9, setup_rejected:top10_concentrated 9, setup_rejected:rc_danger:Symbol Mismatch 5, setup_rejected:b_bundled 4, cooldown_after_loss 3, setup_rejected:unknown:lp_lock 1, already_traded_token 1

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
equity $354.89 (-29.0%) | cash $354.89 | open 0 | max drawdown -34.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 50 | win 11/50 (22%) | avg net -13.3% | realized $-145.11 | expectancy $-2.90/trade
exits: stop 36, trail 13, time 1
  (n=50 < 100: noise, not evidence)
last trades:
  RYOSHI       $18.27 -> $14.97 (-18.1%)  stop  0.3h
  LunCoSim     $17.79 -> $14.96 (-15.9%)  stop  0.7h
  Popcat       $17.65 -> $5.46 (-69.0%)  stop  0.7h
  MUNARA       $17.04 -> $20.33 (+19.3%)  trail  0.7h
  MERS         $17.20 -> $21.34 (+24.1%)  trail  1.8h
  Qora         $17.41 -> $14.21 (-18.4%)  stop  0.3h
  RUDOLPH      $17.25 -> $23.84 (+38.2%)  trail  0.7h
  S0NDER       $17.58 -> $20.91 (+19.0%)  trail  0.5h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 63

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
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 91, cs_e:bundler_high 9, cs_e:unknown:lp_lock 1, cs_e:top10_high 1, cs_e:top10_concentrated 1, cs_e:lp_not_locked 1

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $433.00 (-13.4%) | cash $422.18 | open 1 | max drawdown -19.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 70 | win 19/70 (27%) | avg net -7.4% | realized $-67.00 | expectancy $-0.96/trade
exits: stop 49, trail 20, time 1
  (n=70 < 100: noise, not evidence)
open:
  SantaHat     cost $10.82  now $10.82 (+0.0%)  held 0.0h
last trades:
  QBTC         $10.81 -> $7.36 (-31.9%)  stop  0.2h
  XMAS         $10.72 -> $10.35 (-3.5%)  trail  1.0h
  GPRO         $10.89 -> $8.63 (-20.7%)  stop  0.8h
  ZOLC         $10.65 -> $6.17 (-42.0%)  stop  0.7h
  LEAR         $10.54 -> $8.10 (-23.2%)  stop  0.7h
  KolMas       $10.55 -> $6.36 (-39.7%)  stop  0.5h
  JUNE         $10.54 -> $13.57 (+28.7%)  trail  2.3h
  QSOLC        $10.45 -> $25.41 (+143.1%)  trail  3.8h
signals skipped by the sizer/risk rules: already_traded_token 680, cooldown_after_loss 22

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
signals skipped by the sizer/risk rules: cs_g:tier_2_excluded 40, cs_g:liquidity_too_low 25, cs_g:tier_3_excluded 6

================================================================
PAPER BOOK H: Mature survivor rotation (age >= 24h, liq >= $100k, fixed TP +35%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $489.51 (-2.1%) | cash $368.26 | open 5 | max drawdown -5.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 18 | win 5/18 (28%) | avg net -2.3% | realized $-10.40 | expectancy $-0.58/trade
exits: stop 9, time 6, tp 3
  (n=18 < 100: noise, not evidence)
open:
  crypto       cost $23.90  now $23.96 (+0.3%)  held 32.5h
  CATE         cost $24.32  now $23.59 (-3.0%)  held 26.9h
  PINO         cost $24.24  now $25.35 (+4.6%)  held 19.2h
  baton        cost $24.39  now $23.79 (-2.5%)  held 5.9h
  three        cost $24.49  now $24.55 (+0.3%)  held 1.7h
last trades:
  BANTHROPIC   $24.19 -> $19.58 (-19.1%)  stop  0.2h
  testicle     $24.63 -> $20.85 (-15.3%)  stop  8.7h
  SAPLING      $24.34 -> $20.36 (-16.3%)  stop  0.2h
  mihao        $24.50 -> $29.04 (+18.5%)  time  36.2h
  67           $23.82 -> $33.78 (+41.8%)  tp  0.8h
  WhiteWhale   $24.57 -> $24.71 (+0.6%)  time  36.0h
  PsyopAnime   $24.35 -> $23.43 (-3.8%)  time  36.2h
  TROLL        $24.11 -> $23.81 (-1.2%)  time  36.2h
signals skipped by the sizer/risk rules: already_traded_token 1178, max_open_positions 13

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $433.44 (-13.3%) | cash $336.31 | open 4 | max drawdown -15.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 22 | win 6/22 (27%) | avg net -14.1% | realized $-73.36 | expectancy $-3.33/trade
exits: stop 10, time 10, tp 2
  (n=22 < 100: noise, not evidence)
open:
  CATE         cost $22.92  now $22.67 (-1.1%)  held 18.9h
  DREGG        cost $22.89  now $21.12 (-7.7%)  held 9.2h
  Imagine      cost $22.85  now $29.66 (+29.8%)  held 5.5h
  Pilly        cost $21.67  now $23.68 (+9.3%)  held 0.2h
last trades:
  DOF          $23.58 -> $31.43 (+33.3%)  time  24.0h
  mihao        $23.43 -> $21.07 (-10.1%)  time  24.0h
  67           $23.24 -> $34.27 (+47.5%)  tp  1.0h
  PRECIOUS     $23.24 -> $14.06 (-39.5%)  stop  5.7h
  PINO         $23.21 -> $19.37 (-16.5%)  time  24.0h
  JOB          $23.77 -> $18.98 (-20.2%)  stop  8.7h
  GTFS         $22.76 -> $0.00 (-100.0%)  stop  1.8h
  JUNE         $21.76 -> $12.71 (-41.6%)  stop  0.3h
signals skipped by the sizer/risk rules: already_traded_token 764, max_open_positions 48

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-20 09:40 UTC
================================================================
equity $486.22 (-2.8%) | cash $414.86 | open 3 | max drawdown -7.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 16 | win 4/16 (25%) | avg net -3.1% | realized $-13.24 | expectancy $-0.83/trade
exits: stop 10, time 3, tp 3
  (n=16 < 100: noise, not evidence)
open:
  crypto       cost $23.29  now $23.35 (+0.3%)  held 32.5h
  baton        cost $24.27  now $23.67 (-2.5%)  held 5.9h
  Imagine      cost $24.34  now $24.34 (+0.0%)  held 0.0h
last trades:
  CATE         $24.27 -> $21.57 (-11.1%)  time  36.2h
  Rings        $23.98 -> $35.65 (+48.6%)  tp  33.2h
  SAPLING      $23.32 -> $18.32 (-21.5%)  stop  1.0h
  67           $23.29 -> $36.13 (+55.1%)  tp  1.5h
  mihao        $23.40 -> $18.64 (-20.3%)  stop  30.3h
  PINO         $23.17 -> $18.46 (-20.3%)  stop  22.0h
  SI           $23.45 -> $18.73 (-20.1%)  stop  15.3h
  popferret    $23.36 -> $41.41 (+77.3%)  tp  4.3h
signals skipped by the sizer/risk rules: already_traded_token 1078, max_open_positions 9

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $481.25 (-3.7%) | cash $411.57 | open 3 | max drawdown -4.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 8 | win 3/8 (38%) | avg net -8.0% | realized $-15.69 | expectancy $-1.96/trade
exits: stop 5, time 2, breakeven 1
  (n=8 < 100: noise, not evidence)
open:
  PsyopAnime   cost $24.48  now $23.09 (-5.7%)  held 21.7h
  JOB          cost $24.23  now $21.12 (-12.8%)  held 13.7h
  Imagine      cost $24.03  now $25.46 (+6.0%)  held 1.0h
last trades:
  mihao        $25.00 -> $19.78 (-20.9%)  stop  13.7h
  TWO          $24.93 -> $25.46 (+2.1%)  breakeven  13.3h
  SAPLING      $24.79 -> $18.62 (-24.9%)  stop  1.5h
  SOLC         $24.82 -> $19.72 (-20.5%)  stop  4.5h
  CLAUDIA      $24.94 -> $19.86 (-20.4%)  stop  28.7h
  STONK        $24.94 -> $27.22 (+9.1%)  time  36.2h
  DOF          $24.94 -> $36.66 (+47.0%)  time  36.0h
  SLUSH        $24.33 -> $15.67 (-35.6%)  stop  13.5h
signals skipped by the sizer/risk rules: max_open_positions 5

================================================================
PAPER BOOK L: EU/US velocity breakout (08-22 UTC, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $401.48 (-19.7%) | cash $381.41 | open 1 | max drawdown -21.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 20 | win 4/20 (20%) | avg net -21.3% | realized $-98.52 | expectancy $-4.93/trade
exits: stop 16, trail 4
  (n=20 < 100: noise, not evidence)
open:
  SantaHat     cost $20.07  now $20.07 (+0.0%)  held 0.0h
last trades:
  PRECIOUS     $23.56 -> $18.76 (-20.4%)  stop  6.5h
  GRINCH       $22.22 -> $17.17 (-22.7%)  stop  0.2h
  NOCLAUDE     $21.96 -> $27.15 (+23.6%)  trail  0.7h
  ZOLC         $22.22 -> $12.97 (-41.6%)  stop  0.2h
  humanso      $21.76 -> $17.21 (-20.9%)  stop  0.2h
  7            $21.53 -> $0.05 (-99.7%)  stop  0.2h
  KolMas       $20.46 -> $15.91 (-22.2%)  stop  0.3h
  JUNE         $20.46 -> $17.31 (-15.4%)  stop  0.8h
signals skipped by the sizer/risk rules: already_traded_token 108

CORESIGHT ARCHIVE (873 calls archived, 873 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             873   873     1.48x    33%     7%
tier 1                   177   177     1.49x    36%     8%
tier 2                   476   476     1.47x    30%     6%
tier 3                   163   163     1.34x    34%     9%
tier 5                    57    57     1.68x    40%     9%
bundler 0%               183   183     1.49x    36%     8%
bundler >0-20%           168   168     1.47x    32%     4%
bundler >20%             522   522     1.47x    32%     8%
smart money 0            277   277     1.50x    34%     9%
smart money 1-4          289   289     1.42x    30%     6%
smart money 5+           307   307     1.52x    34%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
