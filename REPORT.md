# TrenchLab report

Updated: 2026-12-23 10:02 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           54719
passed SCOUT         110
  killed by SCORE    11
  killed by AUDIT    51
FINAL PASS           48

top kill reasons at first sighting (a pool can have several):
  too_young                    53809
  few_unique_buyers            51904
  liquidity_low                50868
  volume_below_liquidity       40420
  sells_dominate               16313
  wash_churn                   14943
  overheated                    5943
  missing                       1866
  too_old                        568
  coresight_call                  65

OUTCOMES (median price change from first sighting / first pass; 3590 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   48    +0.4%    -9.5%   -40.4%   -85.9%    56%
SCOUT PASS, killed later     62   +11.3%   +28.8%   -12.0%   -53.6%    55%
KILLED (tracked)           6112    +2.6%    -1.2%   -67.1%    -0.2%    26%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     185    -22.7%       -      12%
coresight_call                 64     -3.3%   +478.4%     6%
wash_churn                     27     +0.0%       -      22%
overheated                     20    -77.3%       -      30%
too_old                        14     -1.8%    +44.8%     7%
liquidity_low                  13     +0.0%    -69.7%    15%
volume_below_liquidity          7     +7.6%    -99.8%    57%
sells_dominate                  2    -48.6%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        51    -54.2%    -99.5%    63%
70-79      42    -20.5%    -75.9%    57%
60-69      11    -22.1%    -55.8%    18%
<60         6    -12.0%    -53.6%    50%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      497     +9.7%    -33.3%    -77.1%    35%
<15%      307     +5.8%     +0.5%     +5.2%    15%
15-30%      3     -0.6%     -0.5%    -44.7%    67%
30%+        9     +0.3%     -0.3%     -0.2%     0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      493     +0.9%     -5.5%    -43.1%    32%
<20%      287    +21.8%     -2.0%     -0.1%    21%
20%+       36    +20.2%     -3.7%       -       3%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      810     +7.1%     -6.1%    -34.4%    27%
20-40%      3   +149.9%   +201.9%       -      33%
40%+        3     +0.0%     +0.0%       -       0%
tokens analysed: 696 | helius credits today: 3361/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   48    27%     -3.7%   -12.3%   -99.2%
   -6%     20%   48    27%     -4.1%   -12.8%   -99.2%
   -6%     30%   48    23%     -5.2%   -14.3%   -99.2%
  -10%     12%   48    29%     -4.4%   -15.3%   -99.2%
  -10%     20%   48    29%     -5.3%   -17.0%   -99.2%
  -10%     30%   48    23%     -7.3%   -17.8%   -99.2%
  -15%     12%   48    31%     -4.7%   -18.8%   -99.2%
  -15%     20%   48    31%     -6.0%   -20.3%   -99.2%
  -15%     30%   48    25%     -9.0%   -21.4%   -99.2%
  -25%     12%   48    33%     -8.5%   -19.6%   -99.3%
  -25%     20%   48    33%    -12.1%   -28.5%   -99.8%
  -25%     30%   48    27%    -18.0%   -30.1%   -99.8%
  best so far: stop -6%, trail from +12% -> avg -3.7% per trade over n=48
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J             K             L
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-18 14:50   12-18 14:50   12-20 09:30   12-20 09:30   12-20 09:40   12-22 13:00   12-22 13:00
equity                       $480.29       $413.28       $500.00       $348.16       $432.16       $455.64       $490.80       $478.55       $466.25       $467.04       $496.64       $459.70
return                         -3.9%        -17.3%         +0.0%        -30.4%        -13.6%         -8.9%         -1.8%         -4.3%         -6.7%         -6.6%         -0.7%         -8.1%
closed trades                     36            26             0            47             9            56             2            14            16            11             2            11
win rate                         25%           23%             -           19%            0%           29%            0%           21%           31%           18%           50%           27%
avg net / trade                -1.4%        -14.4%             -        -15.0%        -32.0%         -6.1%        -46.2%         -5.6%         -8.7%        -11.1%         -9.4%        -15.7%
expectancy $/trade            $-0.55        $-3.34             -        $-3.23        $-7.54        $-0.84        $-4.60        $-1.38        $-2.17        $-2.72        $-2.35        $-3.88
max drawdown                  -24.1%        -21.7%          0.0%        -34.2%        -14.7%        -19.1%         -2.6%         -5.1%         -9.0%         -7.9%         -1.8%        -10.1%
open now                           0             0             0             0             0             2             0             5             3             5             3             2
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
signals skipped by the sizer/risk rules: already_traded_token 196, daily_loss_limit 52, cooldown_after_loss 6, max_open_positions 2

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
signals skipped by the sizer/risk rules: setup_rejected:lp_not_locked 69, setup_rejected:few_buyers_now 60, setup_rejected:sellers_dominate_now 29, daily_loss_limit 24, setup_rejected:dumping_now 21, setup_rejected:b_fresh 10, setup_rejected:top10_concentrated 9, setup_rejected:volume_dried_up 8, setup_rejected:b_bundled 4, cooldown_after_loss 3, setup_rejected:unknown:lp_lock 1, already_traded_token 1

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
equity $455.64 (-8.9%) | cash $430.18 | open 2 | max drawdown -19.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 56 | win 16/56 (29%) | avg net -6.1% | realized $-46.88 | expectancy $-0.84/trade
exits: stop 39, trail 16, time 1
  (n=56 < 100: noise, not evidence)
open:
  PRECIOUS     cost $11.51  now $14.03 (+21.9%)  held 1.7h
  BTCC         cost $11.43  now $11.43 (+0.0%)  held 0.5h
last trades:
  BTCC         $12.06 -> $5.08 (-57.8%)  stop  0.3h
  GRINCH       $11.88 -> $9.41 (-20.8%)  stop  0.2h
  ZOLC         $11.82 -> $14.43 (+22.1%)  trail  0.8h
  ZECC         $11.89 -> $6.41 (-46.1%)  stop  0.3h
  ZEPE         $11.75 -> $5.40 (-54.1%)  stop  0.7h
  zSDOGE       $11.75 -> $8.58 (-27.0%)  stop  0.5h
  DI           $11.47 -> $6.51 (-43.2%)  stop  0.2h
  20267        $11.48 -> $9.11 (-20.7%)  stop  0.7h
signals skipped by the sizer/risk rules: already_traded_token 582, cooldown_after_loss 16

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
equity $478.55 (-4.3%) | cash $359.96 | open 5 | max drawdown -5.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 14 | win 3/14 (21%) | avg net -5.6% | realized $-19.29 | expectancy $-1.38/trade
exits: stop 9, time 3, tp 2
  (n=14 < 100: noise, not evidence)
open:
  WhiteWhale   cost $24.57  now $24.56 (-0.0%)  held 35.7h
  PsyopAnime   cost $24.35  now $22.47 (-7.7%)  held 14.5h
  TROLL        cost $24.11  now $23.13 (-4.1%)  held 11.2h
  crypto       cost $23.90  now $22.10 (-7.5%)  held 1.4h
  67           cost $23.82  now $26.32 (+10.5%)  held 0.7h
last trades:
  neet         $24.74 -> $20.97 (-15.2%)  stop  17.2h
  CLAUDIA      $24.84 -> $22.19 (-10.7%)  time  36.0h
  SOLC         $24.47 -> $19.39 (-20.8%)  stop  0.2h
  STONK        $24.93 -> $22.03 (-11.6%)  time  36.0h
  BANTHROPIC   $24.19 -> $19.58 (-19.1%)  stop  0.2h
  testicle     $24.63 -> $20.85 (-15.3%)  stop  8.7h
  SAPLING      $24.34 -> $20.36 (-16.3%)  stop  0.2h
  mihao        $24.50 -> $29.04 (+18.5%)  time  36.2h
signals skipped by the sizer/risk rules: already_traded_token 733, max_open_positions 10

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $466.25 (-6.7%) | cash $395.53 | open 3 | max drawdown -9.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 16 | win 5/16 (31%) | avg net -8.7% | realized $-34.78 | expectancy $-2.17/trade
exits: time 9, stop 6, tp 1
  (n=16 < 100: noise, not evidence)
open:
  PINO         cost $23.21  now $22.41 (-3.5%)  held 16.7h
  PRECIOUS     cost $23.24  now $21.61 (-7.0%)  held 0.9h
  67           cost $23.24  now $26.71 (+14.9%)  held 0.9h
last trades:
  WhiteWhale   $24.07 -> $19.21 (-20.2%)  stop  6.8h
  SOLC         $24.00 -> $15.21 (-36.6%)  stop  3.2h
  Rings        $23.26 -> $21.18 (-8.9%)  time  24.2h
  STONK        $23.36 -> $21.84 (-6.5%)  time  24.0h
  baton        $24.08 -> $25.56 (+6.1%)  time  24.0h
  PsyopAnime   $23.39 -> $18.69 (-20.1%)  stop  8.3h
  DOF          $23.58 -> $31.43 (+33.3%)  time  24.0h
  mihao        $23.43 -> $21.07 (-10.1%)  time  24.0h
signals skipped by the sizer/risk rules: already_traded_token 525, max_open_positions 48

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-20 09:40 UTC
================================================================
equity $467.04 (-6.6%) | cash $353.45 | open 5 | max drawdown -7.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 11 | win 2/11 (18%) | avg net -11.1% | realized $-29.95 | expectancy $-2.72/trade
exits: stop 7, time 3, tp 1
  (n=11 < 100: noise, not evidence)
open:
  mihao        cost $23.40  now $21.15 (-9.6%)  held 25.7h
  PINO         cost $23.17  now $21.71 (-6.3%)  held 16.2h
  crypto       cost $23.29  now $21.54 (-7.5%)  held 1.4h
  67           cost $23.29  now $25.74 (+10.5%)  held 0.7h
  SI           cost $23.45  now $23.45 (+0.0%)  held 0.0h
last trades:
  AgenC        $25.00 -> $19.65 (-21.4%)  stop  30.3h
  TWO          $24.80 -> $26.31 (+6.1%)  time  36.0h
  CLAUDIA      $24.87 -> $22.21 (-10.7%)  time  36.0h
  SOLC         $24.10 -> $19.09 (-20.8%)  stop  0.2h
  BANTHROPIC   $23.80 -> $18.62 (-21.8%)  stop  0.3h
  CATE         $24.27 -> $21.57 (-11.1%)  time  36.2h
  Rings        $23.98 -> $35.65 (+48.6%)  tp  33.2h
  SAPLING      $23.32 -> $18.32 (-21.5%)  stop  1.0h
signals skipped by the sizer/risk rules: already_traded_token 700, max_open_positions 9

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $496.64 (-0.7%) | cash $420.49 | open 3 | max drawdown -1.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 2 | win 1/2 (50%) | avg net -9.4% | realized $-4.69 | expectancy $-2.35/trade
exits: stop 1, breakeven 1
  (n=2 < 100: noise, not evidence)
open:
  CLAUDIA      cost $24.94  now $22.24 (-10.8%)  held 13.2h
  STONK        cost $24.94  now $25.90 (+3.9%)  held 13.2h
  DOF          cost $24.94  now $28.00 (+12.3%)  held 13.0h
last trades:
  mihao        $25.00 -> $19.78 (-20.9%)  stop  13.7h
  TWO          $24.93 -> $25.46 (+2.1%)  breakeven  13.3h
signals skipped by the sizer/risk rules: max_open_positions 3

================================================================
PAPER BOOK L: EU/US velocity breakout (08-22 UTC, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $459.70 (-8.1%) | cash $410.40 | open 2 | max drawdown -10.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 11 | win 3/11 (27%) | avg net -15.7% | realized $-42.70 | expectancy $-3.88/trade
exits: stop 8, trail 3
  (n=11 < 100: noise, not evidence)
open:
  PRECIOUS     cost $23.56  now $28.81 (+22.3%)  held 1.7h
  BTCC         cost $23.34  now $20.49 (-12.2%)  held 0.7h
last trades:
  Trilly       $25.14 -> $14.30 (-43.1%)  stop  0.2h
  Grinch       $25.14 -> $20.87 (-17.0%)  stop  0.8h
  SWEENY       $23.65 -> $37.88 (+60.2%)  trail  0.7h
  Cheese       $24.55 -> $20.56 (-16.3%)  stop  3.0h
  Pilly        $23.65 -> $25.51 (+7.9%)  trail  4.0h
  BTCC         $24.26 -> $10.29 (-57.6%)  stop  0.3h
  DI           $23.40 -> $13.35 (-42.9%)  stop  0.2h
  20267        $23.44 -> $19.59 (-16.4%)  stop  0.5h
signals skipped by the sizer/risk rules: already_traded_token 73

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
