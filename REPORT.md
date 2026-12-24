# TrenchLab report

Updated: 2026-12-24 07:02 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           61257
passed SCOUT         126
  killed by SCORE    15
  killed by AUDIT    55
FINAL PASS           56

top kill reasons at first sighting (a pool can have several):
  too_young                    60224
  few_unique_buyers            58227
  liquidity_low                56906
  volume_below_liquidity       45489
  sells_dominate               18329
  wash_churn                   16784
  overheated                    6593
  missing                       2101
  too_old                        651
  coresight_call                  70

OUTCOMES (median price change from first sighting / first pass; 3993 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   56    -2.2%   -12.0%   -44.0%   -80.9%    57%
SCOUT PASS, killed later     70   +10.1%   +24.1%    -1.7%   -53.6%    54%
KILLED (tracked)           6823    +1.9%    -1.0%   -65.1%    -0.6%    26%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     195    -26.6%       -      13%
coresight_call                 69     -7.6%   +478.4%     6%
wash_churn                     32     +0.0%       -      25%
overheated                     20    -72.4%       -      30%
too_old                        17     -1.8%    +23.8%     6%
liquidity_low                  14     +5.1%    -69.7%    29%
volume_below_liquidity          7     +7.6%    -99.8%    57%
sells_dominate                  2    -48.6%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        59    -50.3%    -99.5%    63%
70-79      47    -20.5%    -75.8%    57%
60-69      13    -13.0%    -55.8%    23%
<60         7    -18.8%    -53.6%    43%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      551     +6.8%    -22.9%    -75.7%    34%
<15%      324     +5.6%     +0.4%     +3.9%    15%
15-30%      4    +13.5%     -9.7%    -44.7%    50%
30%+       11     +1.0%     -0.4%     -0.2%     0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      548     +1.1%     -3.9%    -24.9%    32%
<20%      305    +20.7%     -6.5%    -50.2%    21%
20%+       37    +20.2%     -3.7%       -       3%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      884     +5.8%     -4.0%    -24.9%    27%
20-40%      3   +149.9%   +201.9%       -      33%
40%+        3     +0.0%     +0.0%       -       0%
tokens analysed: 747 | helius credits today: 2221/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   56    25%     -7.2%   -13.2%   -99.4%
   -6%     20%   56    25%     -7.5%   -13.8%   -99.4%
   -6%     30%   56    21%     -8.6%   -14.4%   -99.4%
  -10%     12%   56    29%     -7.0%   -15.8%   -99.4%
  -10%     20%   56    29%     -7.8%   -17.7%   -99.4%
  -10%     30%   56    23%     -9.7%   -18.2%   -99.4%
  -15%     12%   56    30%     -7.3%   -18.8%   -99.4%
  -15%     20%   56    30%     -8.4%   -20.1%   -99.4%
  -15%     30%   56    25%    -11.3%   -21.2%   -99.4%
  -25%     12%   56    34%    -10.0%   -13.5%   -99.4%
  -25%     20%   56    36%    -12.7%   -28.4%   -99.8%
  -25%     30%   56    30%    -18.5%   -30.1%   -99.8%
  best so far: stop -10%, trail from +12% -> avg -7.0% per trade over n=56
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J             K             L
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-18 14:50   12-18 14:50   12-20 09:30   12-20 09:30   12-20 09:40   12-22 13:00   12-22 13:00
equity                       $463.40       $394.75       $500.00       $344.96       $432.16       $420.95       $490.80       $482.94       $457.88       $468.63       $486.55       $409.17
return                         -7.3%        -21.0%         +0.0%        -31.0%        -13.6%        -15.8%         -1.8%         -3.4%         -8.4%         -6.3%         -2.7%        -18.2%
closed trades                     38            29             0            48             9            69             2            16            20            15             5            18
win rate                         26%           21%             -           19%            0%           26%            0%           31%           30%           20%           20%           22%
avg net / trade                -3.1%        -16.1%             -        -15.1%        -32.0%         -9.6%        -46.2%         -2.2%         -8.4%         -8.5%        -16.9%        -21.6%
expectancy $/trade            $-0.96        $-3.63             -        $-3.23        $-7.54        $-1.19        $-4.60        $-0.57        $-2.08        $-2.09        $-4.21        $-5.05
max drawdown                  -24.1%        -25.2%          0.0%        -34.2%        -14.7%        -19.1%         -2.6%         -5.1%        -10.2%         -7.9%         -3.7%        -19.7%
open now                           0             0             0             0             0             1             0             5             1             2             5             0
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
signals skipped by the sizer/risk rules: already_traded_token 225, daily_loss_limit 85, cooldown_after_loss 6, max_open_positions 2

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
signals skipped by the sizer/risk rules: setup_rejected:lp_not_locked 82, setup_rejected:few_buyers_now 65, setup_rejected:sellers_dominate_now 40, setup_rejected:dumping_now 34, daily_loss_limit 29, setup_rejected:b_fresh 10, setup_rejected:volume_dried_up 9, setup_rejected:top10_concentrated 9, setup_rejected:b_bundled 4, cooldown_after_loss 3, setup_rejected:unknown:lp_lock 1, setup_rejected:rc_danger:Symbol Mismatch 1, already_traded_token 1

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
equity $420.95 (-15.8%) | cash $407.59 | open 1 | max drawdown -19.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 69 | win 18/69 (26%) | avg net -9.6% | realized $-81.96 | expectancy $-1.19/trade
exits: stop 49, trail 19, time 1
  (n=69 < 100: noise, not evidence)
open:
  QSOLC        cost $10.45  now $13.36 (+27.8%)  held 0.9h
last trades:
  7            $11.08 -> $0.00 (-100.0%)  stop  0.2h
  QBTC         $10.81 -> $7.36 (-31.9%)  stop  0.2h
  XMAS         $10.72 -> $10.35 (-3.5%)  trail  1.0h
  GPRO         $10.89 -> $8.63 (-20.7%)  stop  0.8h
  ZOLC         $10.65 -> $6.17 (-42.0%)  stop  0.7h
  LEAR         $10.54 -> $8.10 (-23.2%)  stop  0.7h
  KolMas       $10.55 -> $6.36 (-39.7%)  stop  0.5h
  JUNE         $10.54 -> $13.57 (+28.7%)  trail  2.3h
signals skipped by the sizer/risk rules: already_traded_token 656, cooldown_after_loss 22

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
equity $482.94 (-3.4%) | cash $369.89 | open 5 | max drawdown -5.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 16 | win 5/16 (31%) | avg net -2.2% | realized $-9.19 | expectancy $-0.57/trade
exits: stop 9, time 4, tp 3
  (n=16 < 100: noise, not evidence)
open:
  PsyopAnime   cost $24.35  now $23.03 (-5.4%)  held 35.5h
  TROLL        cost $24.11  now $23.26 (-3.5%)  held 32.2h
  crypto       cost $23.90  now $22.74 (-4.9%)  held 22.4h
  CATE         cost $24.32  now $23.26 (-4.4%)  held 16.7h
  PINO         cost $24.24  now $20.76 (-14.4%)  held 9.0h
last trades:
  SOLC         $24.47 -> $19.39 (-20.8%)  stop  0.2h
  STONK        $24.93 -> $22.03 (-11.6%)  time  36.0h
  BANTHROPIC   $24.19 -> $19.58 (-19.1%)  stop  0.2h
  testicle     $24.63 -> $20.85 (-15.3%)  stop  8.7h
  SAPLING      $24.34 -> $20.36 (-16.3%)  stop  0.2h
  mihao        $24.50 -> $29.04 (+18.5%)  time  36.2h
  67           $23.82 -> $33.78 (+41.8%)  tp  0.8h
  WhiteWhale   $24.57 -> $24.71 (+0.6%)  time  36.0h
signals skipped by the sizer/risk rules: already_traded_token 1050, max_open_positions 12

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
  CATE         cost $22.92  now $22.35 (-2.5%)  held 8.7h
last trades:
  baton        $24.08 -> $25.56 (+6.1%)  time  24.0h
  PsyopAnime   $23.39 -> $18.69 (-20.1%)  stop  8.3h
  DOF          $23.58 -> $31.43 (+33.3%)  time  24.0h
  mihao        $23.43 -> $21.07 (-10.1%)  time  24.0h
  67           $23.24 -> $34.27 (+47.5%)  tp  1.0h
  PRECIOUS     $23.24 -> $14.06 (-39.5%)  stop  5.7h
  PINO         $23.21 -> $19.37 (-16.5%)  time  24.0h
  JOB          $23.77 -> $18.98 (-20.2%)  stop  8.7h
signals skipped by the sizer/risk rules: already_traded_token 685, max_open_positions 48

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-20 09:40 UTC
================================================================
equity $468.63 (-6.3%) | cash $422.06 | open 2 | max drawdown -7.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 15 | win 3/15 (20%) | avg net -8.5% | realized $-31.29 | expectancy $-2.09/trade
exits: stop 10, time 3, tp 2
  (n=15 < 100: noise, not evidence)
open:
  crypto       cost $23.29  now $22.16 (-4.9%)  held 22.4h
  popferret    cost $23.36  now $24.42 (+4.5%)  held 3.9h
last trades:
  BANTHROPIC   $23.80 -> $18.62 (-21.8%)  stop  0.3h
  CATE         $24.27 -> $21.57 (-11.1%)  time  36.2h
  Rings        $23.98 -> $35.65 (+48.6%)  tp  33.2h
  SAPLING      $23.32 -> $18.32 (-21.5%)  stop  1.0h
  67           $23.29 -> $36.13 (+55.1%)  tp  1.5h
  mihao        $23.40 -> $18.64 (-20.3%)  stop  30.3h
  PINO         $23.17 -> $18.46 (-20.3%)  stop  22.0h
  SI           $23.45 -> $18.73 (-20.1%)  stop  15.3h
signals skipped by the sizer/risk rules: already_traded_token 986, max_open_positions 9

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $486.55 (-2.7%) | cash $356.05 | open 5 | max drawdown -3.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 5 | win 1/5 (20%) | avg net -16.9% | realized $-21.03 | expectancy $-4.21/trade
exits: stop 4, breakeven 1
  (n=5 < 100: noise, not evidence)
open:
  STONK        cost $24.94  now $26.31 (+5.5%)  held 34.2h
  DOF          cost $24.94  now $35.38 (+41.9%)  held 34.0h
  PsyopAnime   cost $24.48  now $22.86 (-6.6%)  held 11.5h
  SLUSH        cost $24.33  now $23.00 (-5.5%)  held 5.7h
  JOB          cost $24.23  now $22.95 (-5.3%)  held 3.5h
last trades:
  mihao        $25.00 -> $19.78 (-20.9%)  stop  13.7h
  TWO          $24.93 -> $25.46 (+2.1%)  breakeven  13.3h
  SAPLING      $24.79 -> $18.62 (-24.9%)  stop  1.5h
  SOLC         $24.82 -> $19.72 (-20.5%)  stop  4.5h
  CLAUDIA      $24.94 -> $19.86 (-20.4%)  stop  28.7h
signals skipped by the sizer/risk rules: max_open_positions 4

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

CORESIGHT ARCHIVE (868 calls archived, 868 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             868   868     1.47x    33%     7%
tier 1                   176   176     1.49x    36%     8%
tier 2                   473   473     1.46x    30%     6%
tier 3                   162   162     1.33x    34%     9%
tier 5                    57    57     1.68x    40%     9%
bundler 0%               182   182     1.49x    36%     8%
bundler >0-20%           167   167     1.46x    31%     4%
bundler >20%             519   519     1.45x    32%     8%
smart money 0            274   274     1.49x    34%     9%
smart money 1-4          287   287     1.42x    30%     6%
smart money 5+           307   307     1.52x    34%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
