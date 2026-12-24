# TrenchLab report

Updated: 2026-12-24 22:12 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           65776
passed SCOUT         133
  killed by SCORE    16
  killed by AUDIT    58
FINAL PASS           59

top kill reasons at first sighting (a pool can have several):
  too_young                    64667
  few_unique_buyers            62585
  liquidity_low                60907
  volume_below_liquidity       48868
  sells_dominate               19760
  wash_churn                   18121
  overheated                    7033
  missing                       2416
  too_old                        699
  coresight_call                  73

OUTCOMES (median price change from first sighting / first pass; 4232 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   59    -3.3%   -12.0%   -40.8%   -81.2%    58%
SCOUT PASS, killed later     74   +10.3%   +25.5%    -0.4%   -20.6%    55%
KILLED (tracked)           7279    +1.8%    -0.9%   -64.8%    -0.9%    26%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     201    -22.7%       -      13%
coresight_call                 72    -14.3%   +478.4%     6%
wash_churn                     34    -51.0%       -      26%
overheated                     20    -72.4%       -      30%
too_old                        18     -2.6%     +2.8%     6%
liquidity_low                  17     +0.0%    -84.5%    29%
volume_below_liquidity          7     +7.6%    -99.8%    57%
sells_dominate                  2    -48.6%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        63    -43.7%    -99.5%    62%
70-79      50    -28.8%    -75.9%    56%
60-69      13    -22.1%    -55.6%    31%
<60         7    -18.8%    -53.6%    57%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      588     +6.1%    -19.6%    -67.2%    35%
<15%      347     +4.4%     +0.2%     +3.9%    16%
15-30%      4    +13.5%     -9.7%     -3.5%    50%
30%+       13     +0.5%     -0.4%     -0.2%     0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      582     +1.2%     -3.9%    -22.4%    32%
<20%      330    +17.4%     -6.5%    -50.2%    22%
20%+       40    +19.4%     +1.1%       -       2%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      946     +4.4%     -3.9%    -24.4%    27%
20-40%      3   +149.9%   +201.9%       -      33%
40%+        3     +0.0%     +0.0%       -       0%
tokens analysed: 785 | helius credits today: 7314/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   59    24%     -7.8%   -13.3%   -99.4%
   -6%     20%   59    24%     -8.1%   -14.3%   -99.4%
   -6%     30%   59    20%     -9.2%   -14.5%   -99.4%
  -10%     12%   59    27%     -6.1%   -15.8%   -99.4%
  -10%     20%   59    27%     -6.8%   -17.7%   -99.4%
  -10%     30%   59    22%     -8.7%   -18.5%   -99.4%
  -15%     12%   59    29%     -6.4%   -19.0%   -99.4%
  -15%     20%   59    29%     -7.4%   -20.3%   -99.4%
  -15%     30%   59    24%    -10.1%   -21.3%   -99.4%
  -25%     12%   59    31%     -9.9%   -15.6%   -99.4%
  -25%     20%   59    32%    -13.0%   -28.4%   -99.8%
  -25%     30%   59    27%    -18.5%   -30.1%   -99.8%
  best so far: stop -10%, trail from +12% -> avg -6.1% per trade over n=59
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J             K             L
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-18 14:50   12-18 14:50   12-20 09:30   12-20 09:30   12-20 09:40   12-22 13:00   12-22 13:00
equity                       $463.40       $394.75       $500.00       $354.89       $432.16       $446.84       $490.80       $485.92       $427.77       $494.04       $488.13       $428.55
return                         -7.3%        -21.0%         +0.0%        -29.0%        -13.6%        -10.6%         -1.8%         -2.8%        -14.4%         -1.2%         -2.4%        -14.3%
closed trades                     38            29             0            50             9            72             2            19            24            17             9            22
win rate                         26%           21%             -           22%            0%           26%            0%           26%           29%           24%           33%           18%
avg net / trade                -3.1%        -16.1%             -        -13.3%        -32.0%         -8.1%        -46.2%         -2.2%        -12.1%         -3.0%         -9.4%        -22.0%
expectancy $/trade            $-0.96        $-3.63             -        $-2.90        $-7.54        $-1.03        $-4.60        $-0.55        $-2.87        $-0.79        $-2.31        $-4.99
max drawdown                  -24.1%        -25.2%          0.0%        -34.2%        -14.7%        -19.1%         -2.6%         -5.1%        -16.0%         -7.9%         -4.6%        -23.4%
open now                           0             0             0             0             0             2             0             5             2             3             2             2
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
signals skipped by the sizer/risk rules: already_traded_token 227, daily_loss_limit 115, cooldown_after_loss 6, max_open_positions 2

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
signals skipped by the sizer/risk rules: setup_rejected:lp_not_locked 109, setup_rejected:few_buyers_now 67, setup_rejected:dumping_now 43, setup_rejected:sellers_dominate_now 41, daily_loss_limit 36, setup_rejected:b_fresh 10, setup_rejected:volume_dried_up 9, setup_rejected:top10_concentrated 9, setup_rejected:rc_danger:Symbol Mismatch 5, setup_rejected:b_bundled 4, cooldown_after_loss 3, setup_rejected:unknown:lp_lock 1, already_traded_token 1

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
signals skipped by the sizer/risk rules: cs:liquidity_too_low 64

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
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 92, cs_e:bundler_high 9, cs_e:unknown:lp_lock 1, cs_e:top10_high 1, cs_e:top10_concentrated 1, cs_e:lp_not_locked 1

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $446.84 (-10.6%) | cash $404.68 | open 2 | max drawdown -19.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 72 | win 19/72 (26%) | avg net -8.1% | realized $-74.02 | expectancy $-1.03/trade
exits: stop 51, trail 20, time 1
  (n=72 < 100: noise, not evidence)
open:
  SI           cost $10.65  now $27.73 (+160.4%)  held 0.7h
  ONLYPUMP     cost $10.65  now $14.43 (+35.5%)  held 0.5h
last trades:
  GPRO         $10.89 -> $8.63 (-20.7%)  stop  0.8h
  ZOLC         $10.65 -> $6.17 (-42.0%)  stop  0.7h
  LEAR         $10.54 -> $8.10 (-23.2%)  stop  0.7h
  KolMas       $10.55 -> $6.36 (-39.7%)  stop  0.5h
  JUNE         $10.54 -> $13.57 (+28.7%)  trail  2.3h
  QSOLC        $10.45 -> $25.41 (+143.1%)  trail  3.8h
  SantaHat     $10.82 -> $6.45 (-40.4%)  stop  0.2h
  ANTC         $10.72 -> $8.07 (-24.7%)  stop  1.0h
signals skipped by the sizer/risk rules: already_traded_token 700, cooldown_after_loss 22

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
signals skipped by the sizer/risk rules: cs_g:tier_2_excluded 41, cs_g:liquidity_too_low 25, cs_g:tier_3_excluded 6

================================================================
PAPER BOOK H: Mature survivor rotation (age >= 24h, liq >= $100k, fixed TP +35%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $485.92 (-2.8%) | cash $367.74 | open 5 | max drawdown -5.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 19 | win 5/19 (26%) | avg net -2.2% | realized $-10.52 | expectancy $-0.55/trade
exits: stop 9, time 7, tp 3
  (n=19 < 100: noise, not evidence)
open:
  CATE         cost $24.32  now $23.09 (-5.1%)  held 31.9h
  PINO         cost $24.24  now $24.07 (-0.7%)  held 24.2h
  baton        cost $24.39  now $24.02 (-1.5%)  held 10.9h
  three        cost $24.49  now $22.39 (-8.6%)  held 6.7h
  Imagine      cost $24.30  now $24.61 (+1.3%)  held 0.5h
last trades:
  testicle     $24.63 -> $20.85 (-15.3%)  stop  8.7h
  SAPLING      $24.34 -> $20.36 (-16.3%)  stop  0.2h
  mihao        $24.50 -> $29.04 (+18.5%)  time  36.2h
  67           $23.82 -> $33.78 (+41.8%)  tp  0.8h
  WhiteWhale   $24.57 -> $24.71 (+0.6%)  time  36.0h
  PsyopAnime   $24.35 -> $23.43 (-3.8%)  time  36.2h
  TROLL        $24.11 -> $23.81 (-1.2%)  time  36.2h
  crypto       $23.90 -> $23.78 (-0.5%)  time  36.0h
signals skipped by the sizer/risk rules: already_traded_token 1223, max_open_positions 19

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $427.77 (-14.4%) | cash $385.42 | open 2 | max drawdown -16.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 24 | win 7/24 (29%) | avg net -12.1% | realized $-68.77 | expectancy $-2.87/trade
exits: stop 11, time 10, tp 3
  (n=24 < 100: noise, not evidence)
open:
  CATE         cost $22.92  now $22.19 (-3.2%)  held 23.9h
  DREGG        cost $22.89  now $20.16 (-11.9%)  held 14.2h
last trades:
  67           $23.24 -> $34.27 (+47.5%)  tp  1.0h
  PRECIOUS     $23.24 -> $14.06 (-39.5%)  stop  5.7h
  PINO         $23.21 -> $19.37 (-16.5%)  time  24.0h
  JOB          $23.77 -> $18.98 (-20.2%)  stop  8.7h
  GTFS         $22.76 -> $0.00 (-100.0%)  stop  1.8h
  JUNE         $21.76 -> $12.71 (-41.6%)  stop  0.3h
  Imagine      $22.85 -> $32.68 (+43.0%)  tp  5.8h
  Pilly        $21.67 -> $16.43 (-24.2%)  stop  3.2h
signals skipped by the sizer/risk rules: already_traded_token 795, max_open_positions 48

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-20 09:40 UTC
================================================================
equity $494.04 (-1.2%) | cash $413.78 | open 3 | max drawdown -7.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 17 | win 4/17 (24%) | avg net -3.0% | realized $-13.36 | expectancy $-0.79/trade
exits: stop 10, time 4, tp 3
  (n=17 < 100: noise, not evidence)
open:
  baton        cost $24.27  now $23.90 (-1.5%)  held 10.9h
  Imagine      cost $24.34  now $32.48 (+33.4%)  held 5.0h
  Buttcoin     cost $24.25  now $23.88 (-1.5%)  held 3.4h
last trades:
  Rings        $23.98 -> $35.65 (+48.6%)  tp  33.2h
  SAPLING      $23.32 -> $18.32 (-21.5%)  stop  1.0h
  67           $23.29 -> $36.13 (+55.1%)  tp  1.5h
  mihao        $23.40 -> $18.64 (-20.3%)  stop  30.3h
  PINO         $23.17 -> $18.46 (-20.3%)  stop  22.0h
  SI           $23.45 -> $18.73 (-20.1%)  stop  15.3h
  popferret    $23.36 -> $41.41 (+77.3%)  tp  4.3h
  crypto       $23.29 -> $23.17 (-0.5%)  time  36.0h
signals skipped by the sizer/risk rules: already_traded_token 1128, max_open_positions 9

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $488.13 (-2.4%) | cash $430.74 | open 2 | max drawdown -4.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 9 | win 3/9 (33%) | avg net -9.4% | realized $-20.75 | expectancy $-2.31/trade
exits: stop 6, time 2, breakeven 1
  (n=9 < 100: noise, not evidence)
open:
  PsyopAnime   cost $24.48  now $22.54 (-7.9%)  held 26.7h
  Imagine      cost $24.03  now $34.85 (+45.0%)  held 6.0h
last trades:
  TWO          $24.93 -> $25.46 (+2.1%)  breakeven  13.3h
  SAPLING      $24.79 -> $18.62 (-24.9%)  stop  1.5h
  SOLC         $24.82 -> $19.72 (-20.5%)  stop  4.5h
  CLAUDIA      $24.94 -> $19.86 (-20.4%)  stop  28.7h
  STONK        $24.94 -> $27.22 (+9.1%)  time  36.2h
  DOF          $24.94 -> $36.66 (+47.0%)  time  36.0h
  SLUSH        $24.33 -> $15.67 (-35.6%)  stop  13.5h
  JOB          $24.23 -> $19.17 (-20.9%)  stop  16.5h
signals skipped by the sizer/risk rules: max_open_positions 5

================================================================
PAPER BOOK L: EU/US velocity breakout (08-22 UTC, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $428.55 (-14.3%) | cash $351.16 | open 2 | max drawdown -23.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 22 | win 4/22 (18%) | avg net -22.0% | realized $-109.82 | expectancy $-4.99/trade
exits: stop 18, trail 4
  (n=22 < 100: noise, not evidence)
open:
  SI           cost $19.51  now $50.89 (+160.8%)  held 0.7h
  ONLYPUMP     cost $19.51  now $26.50 (+35.8%)  held 0.5h
last trades:
  NOCLAUDE     $21.96 -> $27.15 (+23.6%)  trail  0.7h
  ZOLC         $22.22 -> $12.97 (-41.6%)  stop  0.2h
  humanso      $21.76 -> $17.21 (-20.9%)  stop  0.2h
  7            $21.53 -> $0.05 (-99.7%)  stop  0.2h
  KolMas       $20.46 -> $15.91 (-22.2%)  stop  0.3h
  JUNE         $20.46 -> $17.31 (-15.4%)  stop  0.8h
  SantaHat     $20.07 -> $12.02 (-40.1%)  stop  0.2h
  ANTC         $19.67 -> $16.42 (-16.5%)  stop  0.7h
signals skipped by the sizer/risk rules: already_traded_token 123

CORESIGHT ARCHIVE (874 calls archived, 874 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             874   874     1.47x    33%     7%
tier 1                   177   177     1.49x    36%     8%
tier 2                   477   477     1.47x    30%     6%
tier 3                   163   163     1.34x    34%     9%
tier 5                    57    57     1.68x    40%     9%
bundler 0%               183   183     1.49x    36%     8%
bundler >0-20%           168   168     1.47x    32%     4%
bundler >20%             523   523     1.46x    32%     8%
smart money 0            278   278     1.49x    34%     9%
smart money 1-4          289   289     1.42x    30%     6%
smart money 5+           307   307     1.52x    34%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
