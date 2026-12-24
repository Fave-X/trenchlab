# TrenchLab report

Updated: 2026-12-24 05:32 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           60695
passed SCOUT         125
  killed by SCORE    15
  killed by AUDIT    55
FINAL PASS           55

top kill reasons at first sighting (a pool can have several):
  too_young                    59666
  few_unique_buyers            57678
  liquidity_low                56399
  volume_below_liquidity       45054
  sells_dominate               18158
  wash_churn                   16607
  overheated                    6550
  missing                       2083
  too_old                        649
  coresight_call                  70

OUTCOMES (median price change from first sighting / first pass; 3934 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   55    -3.1%   -12.0%   -44.0%   -80.9%    58%
SCOUT PASS, killed later     70   +10.1%   +24.1%    -1.7%   -53.6%    54%
KILLED (tracked)           6750    +1.9%    -1.1%   -65.4%    -0.8%    26%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     195    -26.6%       -      13%
coresight_call                 69     -7.6%   +478.4%     6%
wash_churn                     32     +0.0%       -      22%
overheated                     20    -72.4%       -      30%
too_old                        17     -2.6%    +23.8%     6%
liquidity_low                  14     +5.1%    -69.7%    29%
volume_below_liquidity          7     +7.6%    -99.8%    57%
sells_dominate                  2    -48.6%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        58    -50.3%    -99.5%    64%
70-79      47    -20.5%    -75.8%    57%
60-69      13    -13.0%    -55.8%    23%
<60         7    -18.8%    -53.6%    43%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      546     +6.9%    -22.9%    -77.0%    34%
<15%      324     +5.6%     +0.4%     +3.9%    15%
15-30%      4    +13.5%     -9.7%    -44.7%    50%
30%+       11     +1.0%     -4.4%     -0.2%     0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      545     +1.1%     -4.0%    -27.3%    32%
<20%      303    +20.8%     -6.5%    -50.2%    21%
20%+       37    +20.2%     -3.7%       -       3%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      879     +6.0%     -4.0%    -27.3%    27%
20-40%      3   +149.9%   +201.9%       -      33%
40%+        3     +0.0%     +0.0%       -       0%
tokens analysed: 743 | helius credits today: 1925/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   55    25%     -6.4%   -13.3%   -99.4%
   -6%     20%   55    25%     -6.7%   -14.3%   -99.4%
   -6%     30%   55    22%     -7.9%   -14.5%   -99.4%
  -10%     12%   55    27%     -7.0%   -15.8%   -99.4%
  -10%     20%   55    27%     -7.8%   -17.7%   -99.4%
  -10%     30%   55    22%     -9.7%   -18.5%   -99.4%
  -15%     12%   55    29%     -7.3%   -19.0%   -99.4%
  -15%     20%   55    29%     -8.4%   -20.3%   -99.4%
  -15%     30%   55    24%    -11.3%   -21.3%   -99.4%
  -25%     12%   55    31%    -10.1%   -15.6%   -99.4%
  -25%     20%   55    33%    -12.8%   -28.4%   -99.8%
  -25%     30%   55    27%    -18.7%   -30.1%   -99.8%
  best so far: stop -6%, trail from +12% -> avg -6.4% per trade over n=55
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J             K             L
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-18 14:50   12-18 14:50   12-20 09:30   12-20 09:30   12-20 09:40   12-22 13:00   12-22 13:00
equity                       $463.40       $394.75       $500.00       $344.96       $432.16       $425.45       $490.80       $485.20       $457.88       $468.04       $486.21       $409.17
return                         -7.3%        -21.0%         +0.0%        -31.0%        -13.6%        -14.9%         -1.8%         -3.0%         -8.4%         -6.4%         -2.8%        -18.2%
closed trades                     38            29             0            48             9            67             2            16            20            15             5            18
win rate                         26%           21%             -           19%            0%           25%            0%           31%           30%           20%           20%           22%
avg net / trade                -3.1%        -16.1%             -        -15.1%        -32.0%         -9.7%        -46.2%         -2.2%         -8.4%         -8.5%        -16.9%        -21.6%
expectancy $/trade            $-0.96        $-3.63             -        $-3.23        $-7.54        $-1.21        $-4.60        $-0.57        $-2.08        $-2.09        $-4.21        $-5.05
max drawdown                  -24.1%        -25.2%          0.0%        -34.2%        -14.7%        -19.1%         -2.6%         -5.1%        -10.2%         -7.9%         -3.7%        -19.7%
open now                           0             0             0             0             0             2             0             5             1             2             5             0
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
signals skipped by the sizer/risk rules: already_traded_token 215, daily_loss_limit 74, cooldown_after_loss 6, max_open_positions 2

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
signals skipped by the sizer/risk rules: setup_rejected:lp_not_locked 81, setup_rejected:few_buyers_now 63, setup_rejected:sellers_dominate_now 40, setup_rejected:dumping_now 31, daily_loss_limit 24, setup_rejected:b_fresh 10, setup_rejected:volume_dried_up 9, setup_rejected:top10_concentrated 9, setup_rejected:b_bundled 4, cooldown_after_loss 3, setup_rejected:unknown:lp_lock 1, setup_rejected:rc_danger:Symbol Mismatch 1, already_traded_token 1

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
equity $344.96 (-31.0%) | cash $344.96 | open 0 | max drawdown -34.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 48 | win 9/48 (19%) | avg net -15.1% | realized $-155.04 | expectancy $-3.23/trade
exits: stop 36, trail 11, time 1
  (n=48 < 100: noise, not evidence)
last trades:
  MIMIC        $18.53 -> $13.14 (-29.1%)  stop  0.2h
  FIESTA       $18.27 -> $12.00 (-34.3%)  stop  0.2h
  RYOSHI       $18.27 -> $14.97 (-18.1%)  stop  0.3h
  LunCoSim     $17.79 -> $14.96 (-15.9%)  stop  0.7h
  Popcat       $17.65 -> $5.46 (-69.0%)  stop  0.7h
  MUNARA       $17.04 -> $20.33 (+19.3%)  trail  0.7h
  MERS         $17.20 -> $21.34 (+24.1%)  trail  1.8h
  Qora         $17.41 -> $14.21 (-18.4%)  stop  0.3h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 62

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
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 88, cs_e:bundler_high 9, cs_e:unknown:lp_lock 1, cs_e:top10_high 1, cs_e:top10_concentrated 1, cs_e:lp_not_locked 1

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $425.45 (-14.9%) | cash $398.12 | open 2 | max drawdown -19.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 67 | win 17/67 (25%) | avg net -9.7% | realized $-80.79 | expectancy $-1.21/trade
exits: stop 48, trail 18, time 1
  (n=67 < 100: noise, not evidence)
open:
  JUNE         cost $10.54  now $17.84 (+69.2%)  held 1.9h
  KolMas       cost $10.55  now $9.50 (-10.0%)  held 0.4h
last trades:
  ZOLC         $11.26 -> $6.54 (-41.9%)  stop  0.2h
  humanso      $11.14 -> $8.78 (-21.2%)  stop  0.2h
  7            $11.08 -> $0.00 (-100.0%)  stop  0.2h
  QBTC         $10.81 -> $7.36 (-31.9%)  stop  0.2h
  XMAS         $10.72 -> $10.35 (-3.5%)  trail  1.0h
  GPRO         $10.89 -> $8.63 (-20.7%)  stop  0.8h
  ZOLC         $10.65 -> $6.17 (-42.0%)  stop  0.7h
  LEAR         $10.54 -> $8.10 (-23.2%)  stop  0.7h
signals skipped by the sizer/risk rules: already_traded_token 631, cooldown_after_loss 22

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
signals skipped by the sizer/risk rules: cs_g:tier_2_excluded 39, cs_g:liquidity_too_low 24, cs_g:tier_3_excluded 5

================================================================
PAPER BOOK H: Mature survivor rotation (age >= 24h, liq >= $100k, fixed TP +35%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $485.20 (-3.0%) | cash $369.89 | open 5 | max drawdown -5.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 16 | win 5/16 (31%) | avg net -2.2% | realized $-9.19 | expectancy $-0.57/trade
exits: stop 9, time 4, tp 3
  (n=16 < 100: noise, not evidence)
open:
  PsyopAnime   cost $24.35  now $22.91 (-5.9%)  held 34.0h
  TROLL        cost $24.11  now $23.18 (-3.9%)  held 30.7h
  crypto       cost $23.90  now $22.35 (-6.5%)  held 20.9h
  CATE         cost $24.32  now $23.26 (-4.4%)  held 15.2h
  PINO         cost $24.24  now $23.62 (-2.6%)  held 7.5h
last trades:
  SOLC         $24.47 -> $19.39 (-20.8%)  stop  0.2h
  STONK        $24.93 -> $22.03 (-11.6%)  time  36.0h
  BANTHROPIC   $24.19 -> $19.58 (-19.1%)  stop  0.2h
  testicle     $24.63 -> $20.85 (-15.3%)  stop  8.7h
  SAPLING      $24.34 -> $20.36 (-16.3%)  stop  0.2h
  mihao        $24.50 -> $29.04 (+18.5%)  time  36.2h
  67           $23.82 -> $33.78 (+41.8%)  tp  0.8h
  WhiteWhale   $24.57 -> $24.71 (+0.6%)  time  36.0h
signals skipped by the sizer/risk rules: already_traded_token 1024, max_open_positions 12

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $457.88 (-8.4%) | cash $435.53 | open 1 | max drawdown -10.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 20 | win 6/20 (30%) | avg net -8.4% | realized $-41.55 | expectancy $-2.08/trade
exits: time 10, stop 8, tp 2
  (n=20 < 100: noise, not evidence)
open:
  CATE         cost $22.92  now $22.35 (-2.5%)  held 7.2h
last trades:
  baton        $24.08 -> $25.56 (+6.1%)  time  24.0h
  PsyopAnime   $23.39 -> $18.69 (-20.1%)  stop  8.3h
  DOF          $23.58 -> $31.43 (+33.3%)  time  24.0h
  mihao        $23.43 -> $21.07 (-10.1%)  time  24.0h
  67           $23.24 -> $34.27 (+47.5%)  tp  1.0h
  PRECIOUS     $23.24 -> $14.06 (-39.5%)  stop  5.7h
  PINO         $23.21 -> $19.37 (-16.5%)  time  24.0h
  JOB          $23.77 -> $18.98 (-20.2%)  stop  8.7h
signals skipped by the sizer/risk rules: already_traded_token 672, max_open_positions 48

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-20 09:40 UTC
================================================================
equity $468.04 (-6.4%) | cash $422.06 | open 2 | max drawdown -7.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 15 | win 3/15 (20%) | avg net -8.5% | realized $-31.29 | expectancy $-2.09/trade
exits: stop 10, time 3, tp 2
  (n=15 < 100: noise, not evidence)
open:
  crypto       cost $23.29  now $21.78 (-6.5%)  held 20.9h
  popferret    cost $23.36  now $24.20 (+3.6%)  held 2.4h
last trades:
  BANTHROPIC   $23.80 -> $18.62 (-21.8%)  stop  0.3h
  CATE         $24.27 -> $21.57 (-11.1%)  time  36.2h
  Rings        $23.98 -> $35.65 (+48.6%)  tp  33.2h
  SAPLING      $23.32 -> $18.32 (-21.5%)  stop  1.0h
  67           $23.29 -> $36.13 (+55.1%)  tp  1.5h
  mihao        $23.40 -> $18.64 (-20.3%)  stop  30.3h
  PINO         $23.17 -> $18.46 (-20.3%)  stop  22.0h
  SI           $23.45 -> $18.73 (-20.1%)  stop  15.3h
signals skipped by the sizer/risk rules: already_traded_token 965, max_open_positions 9

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $486.21 (-2.8%) | cash $356.05 | open 5 | max drawdown -3.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 5 | win 1/5 (20%) | avg net -16.9% | realized $-21.03 | expectancy $-4.21/trade
exits: stop 4, breakeven 1
  (n=5 < 100: noise, not evidence)
open:
  STONK        cost $24.94  now $26.02 (+4.3%)  held 32.7h
  DOF          cost $24.94  now $34.94 (+40.1%)  held 32.5h
  PsyopAnime   cost $24.48  now $22.74 (-7.1%)  held 10.0h
  SLUSH        cost $24.33  now $22.91 (-5.8%)  held 4.2h
  JOB          cost $24.23  now $23.55 (-2.8%)  held 2.0h
last trades:
  mihao        $25.00 -> $19.78 (-20.9%)  stop  13.7h
  TWO          $24.93 -> $25.46 (+2.1%)  breakeven  13.3h
  SAPLING      $24.79 -> $18.62 (-24.9%)  stop  1.5h
  SOLC         $24.82 -> $19.72 (-20.5%)  stop  4.5h
  CLAUDIA      $24.94 -> $19.86 (-20.4%)  stop  28.7h
signals skipped by the sizer/risk rules: max_open_positions 3

================================================================
PAPER BOOK L: EU/US velocity breakout (08-22 UTC, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $409.17 (-18.2%) | cash $409.17 | open 0 | max drawdown -19.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 18 | win 4/18 (22%) | avg net -21.6% | realized $-90.83 | expectancy $-5.05/trade
exits: stop 14, trail 4
  (n=18 < 100: noise, not evidence)
last trades:
  20267        $23.44 -> $19.59 (-16.4%)  stop  0.5h
  BTCC         $23.34 -> $15.15 (-35.1%)  stop  0.8h
  PRECIOUS     $23.56 -> $18.76 (-20.4%)  stop  6.5h
  GRINCH       $22.22 -> $17.17 (-22.7%)  stop  0.2h
  NOCLAUDE     $21.96 -> $27.15 (+23.6%)  trail  0.7h
  ZOLC         $22.22 -> $12.97 (-41.6%)  stop  0.2h
  humanso      $21.76 -> $17.21 (-20.9%)  stop  0.2h
  7            $21.53 -> $0.05 (-99.7%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 91

CORESIGHT ARCHIVE (867 calls archived, 867 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             867   867     1.47x    33%     7%
tier 1                   176   176     1.49x    36%     8%
tier 2                   472   472     1.47x    30%     6%
tier 3                   162   162     1.33x    34%     9%
tier 5                    57    57     1.68x    40%     9%
bundler 0%               182   182     1.49x    36%     8%
bundler >0-20%           167   167     1.46x    31%     4%
bundler >20%             518   518     1.45x    32%     8%
smart money 0            274   274     1.49x    34%     9%
smart money 1-4          286   286     1.42x    30%     6%
smart money 5+           307   307     1.52x    34%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
