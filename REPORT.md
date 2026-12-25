# TrenchLab report

Updated: 2026-12-25 02:32 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           67136
passed SCOUT         137
  killed by SCORE    17
  killed by AUDIT    59
FINAL PASS           61

top kill reasons at first sighting (a pool can have several):
  too_young                    66008
  few_unique_buyers            63892
  liquidity_low                62192
  volume_below_liquidity       49960
  sells_dominate               20150
  wash_churn                   18447
  overheated                    7165
  missing                       2463
  too_old                        710
  coresight_call                  73

OUTCOMES (median price change from first sighting / first pass; 4320 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   61    -3.3%   -12.0%   -44.0%   -80.9%    57%
SCOUT PASS, killed later     76   +10.3%   +24.1%    -1.7%   -53.6%    57%
KILLED (tracked)           7393    +1.7%    -1.0%   -65.1%    -0.9%    26%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     204    -12.6%       -      13%
coresight_call                 72    -14.3%   +478.4%     6%
wash_churn                     36    -51.0%       -      25%
overheated                     20    -72.4%       -      30%
too_old                        18     -2.6%     +2.8%     6%
liquidity_low                  17     +0.0%    -84.5%    29%
volume_below_liquidity          7     +7.6%    -99.8%    57%
sells_dominate                  2    -48.6%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        65    -47.1%    -99.5%    62%
70-79      52    -37.2%    -77.2%    58%
60-69      13    -22.1%    -55.6%    31%
<60         7    -18.8%    -53.6%    57%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      599     +4.2%    -20.2%    -74.8%    35%
<15%      352     +4.4%     +0.3%     +3.4%    16%
15-30%      4    +13.5%     -9.7%     -3.5%    50%
30%+       13     +0.5%     -0.4%     -0.2%     0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      589     +1.1%     -3.9%    -26.1%    33%
<20%      339    +16.2%     -2.0%    -50.2%    21%
20%+       40    +19.4%     +1.1%       -       2%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      962     +4.1%     -3.9%    -26.1%    27%
20-40%      3   +149.9%   +201.9%       -      33%
40%+        3     +0.0%     +0.0%       -       0%
tokens analysed: 797 | helius credits today: 1038/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   61    23%     -8.2%   -14.3%   -99.4%
   -6%     20%   61    23%     -8.5%   -14.4%   -99.4%
   -6%     30%   61    20%     -9.6%   -14.8%   -99.4%
  -10%     12%   61    26%     -6.5%   -16.4%   -99.4%
  -10%     20%   61    26%     -7.3%   -17.7%   -99.4%
  -10%     30%   61    21%     -9.0%   -18.5%   -99.4%
  -15%     12%   61    28%     -7.4%   -19.6%   -99.4%
  -15%     20%   61    28%     -8.4%   -20.4%   -99.4%
  -15%     30%   61    23%    -11.1%   -21.5%   -99.4%
  -25%     12%   61    30%    -10.9%   -28.0%   -99.4%
  -25%     20%   61    31%    -13.9%   -28.5%   -99.8%
  -25%     30%   61    26%    -19.2%   -30.1%   -99.8%
  best so far: stop -10%, trail from +12% -> avg -6.5% per trade over n=61
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J             K             L
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-18 14:50   12-18 14:50   12-20 09:30   12-20 09:30   12-20 09:40   12-22 13:00   12-22 13:00
equity                       $463.40       $397.62       $500.00       $354.89       $432.16       $424.10       $490.80       $494.80       $429.78       $500.58       $486.32       $410.22
return                         -7.3%        -20.5%         +0.0%        -29.0%        -13.6%        -15.2%         -1.8%         -1.0%        -14.0%         +0.1%         -2.7%        -18.0%
closed trades                     38            31             0            50             9            76             2            20            25            18            10            24
win rate                         26%           23%             -           22%            0%           26%            0%           25%           28%           28%           40%           21%
avg net / trade                -3.1%        -14.6%             -        -13.3%        -32.0%         -7.9%        -46.2%         -2.2%        -11.7%         +0.3%         -4.6%        -15.9%
expectancy $/trade            $-0.96        $-3.30             -        $-2.90        $-7.54        $-1.00        $-4.60        $-0.56        $-2.77        $+0.00        $-1.15        $-3.74
max drawdown                  -24.1%        -25.5%          0.0%        -34.2%        -14.7%        -19.1%         -2.6%         -5.1%        -16.1%         -7.9%         -4.6%        -23.4%
open now                           0             0             0             1             1             1             1             4             2             2             5             0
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
signals skipped by the sizer/risk rules: already_traded_token 227, daily_loss_limit 119, cooldown_after_loss 6, max_open_positions 2

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $397.62 (-20.5%) | cash $397.62 | open 0 | max drawdown -25.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 31 | win 7/31 (23%) | avg net -14.6% | realized $-102.38 | expectancy $-3.30/trade
exits: stop 23, trail 8
  (n=31 < 100: noise, not evidence)
last trades:
  Grinch       $20.89 -> $17.77 (-14.9%)  stop  0.7h
  SWEENY       $20.74 -> $21.20 (+2.2%)  trail  0.8h
  zSDOGE       $20.76 -> $18.81 (-9.4%)  trail  0.3h
  NOCLAUDE     $20.66 -> $18.37 (-11.1%)  stop  1.7h
  GPRO         $20.55 -> $16.78 (-18.4%)  stop  1.0h
  XMAS         $20.36 -> $7.89 (-61.2%)  stop  0.2h
  ZECT         $19.74 -> $17.75 (-10.1%)  stop  2.2h
  SI           $19.78 -> $24.63 (+24.5%)  trail  1.7h
signals skipped by the sizer/risk rules: setup_rejected:lp_not_locked 112, setup_rejected:few_buyers_now 67, setup_rejected:dumping_now 45, daily_loss_limit 43, setup_rejected:sellers_dominate_now 42, setup_rejected:b_fresh 10, setup_rejected:volume_dried_up 9, setup_rejected:top10_concentrated 9, setup_rejected:rc_danger:Symbol Mismatch 5, setup_rejected:b_bundled 4, cooldown_after_loss 3, setup_rejected:unknown:lp_lock 1, already_traded_token 1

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
equity $354.89 (-29.0%) | cash $337.15 | open 1 | max drawdown -34.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 50 | win 11/50 (22%) | avg net -13.3% | realized $-145.11 | expectancy $-2.90/trade
exits: stop 36, trail 13, time 1
  (n=50 < 100: noise, not evidence)
open:
  call         cost $17.74  now $17.74 (+0.0%)  held 0.0h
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
equity $432.16 (-13.6%) | cash $410.55 | open 1 | max drawdown -14.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 9 | win 0/9 (0%) | avg net -32.0% | realized $-67.84 | expectancy $-7.54/trade
exits: stop 8, trail 1
  (n=9 < 100: noise, not evidence)
open:
  call         cost $21.61  now $21.61 (+0.0%)  held 0.0h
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
equity $424.10 (-15.2%) | cash $413.54 | open 1 | max drawdown -19.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 76 | win 20/76 (26%) | avg net -7.9% | realized $-75.75 | expectancy $-1.00/trade
exits: stop 54, trail 21, time 1
  (n=76 < 100: noise, not evidence)
open:
  JESUS        cost $10.71  now $10.56 (-1.4%)  held 0.4h
last trades:
  JUNE         $10.54 -> $13.57 (+28.7%)  trail  2.3h
  QSOLC        $10.45 -> $25.41 (+143.1%)  trail  3.8h
  SantaHat     $10.82 -> $6.45 (-40.4%)  stop  0.2h
  ANTC         $10.72 -> $8.07 (-24.7%)  stop  1.0h
  ONLYPUMP     $10.65 -> $8.31 (-22.0%)  stop  0.8h
  SI           $10.65 -> $22.56 (+111.8%)  trail  1.2h
  SANTAPEPE    $10.89 -> $3.91 (-64.1%)  stop  0.5h
  COOLMOON     $10.71 -> $6.38 (-40.4%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 727, cooldown_after_loss 22

================================================================
PAPER BOOK G: CoreSight Tier 1/5 clean (wide -25% stop, +50% trail)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $490.80 (-1.8%) | cash $480.98 | open 1 | max drawdown -2.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 2 | win 0/2 (0%) | avg net -46.2% | realized $-9.20 | expectancy $-4.60/trade
exits: stop 2
  (n=2 < 100: noise, not evidence)
open:
  call         cost $9.82  now $9.82 (+0.0%)  held 0.0h
last trades:
  MIRIN        $10.00 -> $4.22 (-57.8%)  stop  2.3h
  FIESTA       $9.88 -> $6.47 (-34.6%)  stop  0.2h
signals skipped by the sizer/risk rules: cs_g:tier_2_excluded 41, cs_g:liquidity_too_low 25, cs_g:tier_3_excluded 6

================================================================
PAPER BOOK H: Mature survivor rotation (age >= 24h, liq >= $100k, fixed TP +35%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $494.80 (-1.0%) | cash $391.47 | open 4 | max drawdown -5.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 20 | win 5/20 (25%) | avg net -2.2% | realized $-11.11 | expectancy $-0.56/trade
exits: stop 9, time 8, tp 3
  (n=20 < 100: noise, not evidence)
open:
  PINO         cost $24.24  now $24.34 (+0.4%)  held 28.5h
  baton        cost $24.39  now $25.51 (+4.6%)  held 15.2h
  three        cost $24.49  now $28.75 (+17.4%)  held 11.0h
  Imagine      cost $24.30  now $24.72 (+1.7%)  held 4.9h
last trades:
  SAPLING      $24.34 -> $20.36 (-16.3%)  stop  0.2h
  mihao        $24.50 -> $29.04 (+18.5%)  time  36.2h
  67           $23.82 -> $33.78 (+41.8%)  tp  0.8h
  WhiteWhale   $24.57 -> $24.71 (+0.6%)  time  36.0h
  PsyopAnime   $24.35 -> $23.43 (-3.8%)  time  36.2h
  TROLL        $24.11 -> $23.81 (-1.2%)  time  36.2h
  crypto       $23.90 -> $23.78 (-0.5%)  time  36.0h
  CATE         $24.32 -> $23.73 (-2.4%)  time  36.0h
signals skipped by the sizer/risk rules: already_traded_token 1269, max_open_positions 20

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $429.78 (-14.0%) | cash $386.49 | open 2 | max drawdown -16.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 25 | win 7/25 (28%) | avg net -11.7% | realized $-69.22 | expectancy $-2.77/trade
exits: stop 11, time 11, tp 3
  (n=25 < 100: noise, not evidence)
open:
  DREGG        cost $22.89  now $20.51 (-10.4%)  held 18.5h
  three        cost $21.40  now $22.78 (+6.4%)  held 2.7h
last trades:
  PRECIOUS     $23.24 -> $14.06 (-39.5%)  stop  5.7h
  PINO         $23.21 -> $19.37 (-16.5%)  time  24.0h
  JOB          $23.77 -> $18.98 (-20.2%)  stop  8.7h
  GTFS         $22.76 -> $0.00 (-100.0%)  stop  1.8h
  JUNE         $21.76 -> $12.71 (-41.6%)  stop  0.3h
  Imagine      $22.85 -> $32.68 (+43.0%)  tp  5.8h
  Pilly        $21.67 -> $16.43 (-24.2%)  stop  3.2h
  CATE         $22.92 -> $22.47 (-2.0%)  time  24.2h
signals skipped by the sizer/risk rules: already_traded_token 832, max_open_positions 48

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-20 09:40 UTC
================================================================
equity $500.58 (+0.1%) | cash $451.55 | open 2 | max drawdown -7.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 18 | win 5/18 (28%) | avg net +0.3% | realized $+0.07 | expectancy $+0.00/trade
exits: stop 10, time 4, tp 4
  (n=18 < 100: noise, not evidence)
open:
  baton        cost $24.27  now $25.39 (+4.6%)  held 15.2h
  Buttcoin     cost $24.25  now $23.64 (-2.5%)  held 7.7h
last trades:
  SAPLING      $23.32 -> $18.32 (-21.5%)  stop  1.0h
  67           $23.29 -> $36.13 (+55.1%)  tp  1.5h
  mihao        $23.40 -> $18.64 (-20.3%)  stop  30.3h
  PINO         $23.17 -> $18.46 (-20.3%)  stop  22.0h
  SI           $23.45 -> $18.73 (-20.1%)  stop  15.3h
  popferret    $23.36 -> $41.41 (+77.3%)  tp  4.3h
  crypto       $23.29 -> $23.17 (-0.5%)  time  36.0h
  Imagine      $24.34 -> $37.77 (+55.2%)  tp  5.2h
signals skipped by the sizer/risk rules: already_traded_token 1137, max_open_positions 9

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $486.32 (-2.7%) | cash $366.18 | open 5 | max drawdown -4.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 10 | win 4/10 (40%) | avg net -4.6% | realized $-11.47 | expectancy $-1.15/trade
exits: stop 6, time 2, breakeven 1, trail 1
  (n=10 < 100: noise, not evidence)
open:
  PsyopAnime   cost $24.48  now $23.54 (-3.8%)  held 31.0h
  three        cost $24.59  now $26.19 (+6.5%)  held 2.7h
  Pilly        cost $24.33  now $23.68 (-2.7%)  held 2.4h
  baton        cost $24.57  now $23.47 (-4.5%)  held 2.0h
  fone         cost $24.38  now $23.25 (-4.6%)  held 0.9h
last trades:
  SAPLING      $24.79 -> $18.62 (-24.9%)  stop  1.5h
  SOLC         $24.82 -> $19.72 (-20.5%)  stop  4.5h
  CLAUDIA      $24.94 -> $19.86 (-20.4%)  stop  28.7h
  STONK        $24.94 -> $27.22 (+9.1%)  time  36.2h
  DOF          $24.94 -> $36.66 (+47.0%)  time  36.0h
  SLUSH        $24.33 -> $15.67 (-35.6%)  stop  13.5h
  JOB          $24.23 -> $19.17 (-20.9%)  stop  16.5h
  Imagine      $24.03 -> $33.31 (+38.6%)  trail  7.8h
signals skipped by the sizer/risk rules: max_open_positions 5

================================================================
PAPER BOOK L: EU/US velocity breakout (08-22 UTC, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $410.22 (-18.0%) | cash $410.22 | open 0 | max drawdown -23.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 24 | win 5/24 (21%) | avg net -15.9% | realized $-89.78 | expectancy $-3.74/trade
exits: stop 18, trail 6
  (n=24 < 100: noise, not evidence)
last trades:
  humanso      $21.76 -> $17.21 (-20.9%)  stop  0.2h
  7            $21.53 -> $0.05 (-99.7%)  stop  0.2h
  KolMas       $20.46 -> $15.91 (-22.2%)  stop  0.3h
  JUNE         $20.46 -> $17.31 (-15.4%)  stop  0.8h
  SantaHat     $20.07 -> $12.02 (-40.1%)  stop  0.2h
  ANTC         $19.67 -> $16.42 (-16.5%)  stop  0.7h
  ONLYPUMP     $19.51 -> $17.65 (-9.5%)  trail  0.7h
  SI           $19.51 -> $41.41 (+112.3%)  trail  1.2h
signals skipped by the sizer/risk rules: already_traded_token 123

CORESIGHT ARCHIVE (875 calls archived, 874 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             875   874     1.47x    33%     7%
tier 1                   178   177     1.49x    36%     8%
tier 2                   477   477     1.47x    30%     6%
tier 3                   163   163     1.34x    34%     9%
tier 5                    57    57     1.68x    40%     9%
bundler 0%               184   183     1.49x    36%     8%
bundler >0-20%           168   168     1.47x    32%     4%
bundler >20%             523   523     1.46x    32%     8%
smart money 0            279   278     1.49x    34%     9%
smart money 1-4          289   289     1.42x    30%     6%
smart money 5+           307   307     1.52x    34%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
