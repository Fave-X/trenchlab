# TrenchLab report

Updated: 2026-12-24 00:42 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           59234
passed SCOUT         120
  killed by SCORE    13
  killed by AUDIT    55
FINAL PASS           52

top kill reasons at first sighting (a pool can have several):
  too_young                    58239
  few_unique_buyers            56251
  liquidity_low                55029
  volume_below_liquidity       43871
  sells_dominate               17692
  wash_churn                   16134
  overheated                    6400
  missing                       2052
  too_old                        629
  coresight_call                  69

OUTCOMES (median price change from first sighting / first pass; 3874 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   52    -1.7%   -10.8%   -47.1%   -79.7%    60%
SCOUT PASS, killed later     68   +10.5%   +24.1%    -2.6%   -53.6%    53%
KILLED (tracked)           6611    +2.0%    -1.2%   -67.3%    -0.8%    26%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     191    -26.6%       -      13%
coresight_call                 68     -3.3%   +478.4%     6%
wash_churn                     30     +0.0%       -      23%
overheated                     20    -72.4%       -      30%
too_old                        16     -1.8%    +23.8%     6%
liquidity_low                  14     +5.1%    -69.7%    29%
volume_below_liquidity          7     +7.6%    -99.8%    57%
sells_dominate                  2    -48.6%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        57    -53.8%    -99.5%    61%
70-79      45    -39.5%    -75.8%    58%
60-69      12    -13.0%    -55.6%    25%
<60         6    -12.0%    -53.6%    50%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      530     +7.2%    -26.6%    -76.4%    35%
<15%      318     +5.2%     +0.4%     +4.4%    15%
15-30%      4    +13.5%     -9.7%    -44.7%    50%
30%+       10     +1.1%     -4.4%     -0.2%     0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      532     +1.0%     -4.0%    -24.9%    32%
<20%      293    +20.9%     -6.5%    -50.2%    21%
20%+       37    +20.2%     -3.7%       -       3%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      856     +6.1%     -4.7%    -24.9%    27%
20-40%      3   +149.9%   +201.9%       -      33%
40%+        3     +0.0%     +0.0%       -       0%
tokens analysed: 728 | helius credits today: 266/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   52    25%     -5.5%   -12.8%   -99.2%
   -6%     20%   52    25%     -5.8%   -13.8%   -99.2%
   -6%     30%   52    21%     -7.1%   -14.4%   -99.2%
  -10%     12%   52    27%     -6.0%   -15.8%   -99.2%
  -10%     20%   52    27%     -6.9%   -17.7%   -99.2%
  -10%     30%   52    21%     -9.0%   -18.5%   -99.2%
  -15%     12%   52    29%     -6.4%   -19.3%   -99.2%
  -15%     20%   52    29%     -7.6%   -20.3%   -99.2%
  -15%     30%   52    23%    -10.7%   -21.4%   -99.2%
  -25%     12%   52    31%     -9.8%   -21.8%   -99.3%
  -25%     20%   52    33%    -12.0%   -28.5%   -99.8%
  -25%     30%   52    27%    -18.3%   -30.2%   -99.8%
  best so far: stop -6%, trail from +12% -> avg -5.5% per trade over n=52
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J             K             L
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-18 14:50   12-18 14:50   12-20 09:30   12-20 09:30   12-20 09:40   12-22 13:00   12-22 13:00
equity                       $496.38       $407.22       $500.00       $344.96       $432.16       $434.51       $490.80       $484.04       $457.73       $467.33       $487.31       $409.17
return                         -0.7%        -18.6%         +0.0%        -31.0%        -13.6%        -13.1%         -1.8%         -3.2%         -8.5%         -6.5%         -2.5%        -18.2%
closed trades                     36            28             0            48             9            63             2            16            20            14             4            18
win rate                         25%           21%             -           19%            0%           27%            0%           31%           30%           21%           25%           22%
avg net / trade                -1.4%        -14.4%             -        -15.1%        -32.0%         -8.9%        -46.2%         -2.2%         -8.4%         -7.7%        -16.0%        -21.6%
expectancy $/trade            $-0.55        $-3.31             -        $-3.23        $-7.54        $-1.13        $-4.60        $-0.57        $-2.08        $-1.90        $-3.99        $-5.05
max drawdown                  -24.1%        -22.9%          0.0%        -34.2%        -14.7%        -19.1%         -2.6%         -5.1%        -10.2%         -7.9%         -3.1%        -19.7%
open now                           1             0             0             0             0             2             0             5             1             2             4             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $496.38 (-0.7%) | cash $456.28 | open 1 | max drawdown -24.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 36 | win 9/36 (25%) | avg net -1.4% | realized $-19.71 | expectancy $-0.55/trade
exits: stop 25, trail 11
  (n=36 < 100: noise, not evidence)
open:
  GPRO         cost $24.01  now $40.10 (+67.0%)  held 0.7h
last trades:
  OBLIT        $24.37 -> $19.43 (-20.3%)  stop  0.2h
  SPILLY       $24.12 -> $51.89 (+115.1%)  trail  0.8h
  RYOSHI       $25.51 -> $19.79 (-22.4%)  stop  1.2h
  Grinch       $25.22 -> $21.55 (-14.6%)  stop  0.2h
  GRINCH       $25.04 -> $29.38 (+17.3%)  trail  0.5h
  ZSHIB        $25.26 -> $21.05 (-16.6%)  stop  0.2h
  ZEPE         $25.05 -> $7.01 (-72.0%)  stop  0.2h
  SOLG         $25.05 -> $22.47 (-10.3%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 201, daily_loss_limit 65, cooldown_after_loss 6, max_open_positions 2

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $407.22 (-18.6%) | cash $407.22 | open 0 | max drawdown -22.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 28 | win 6/28 (21%) | avg net -14.4% | realized $-92.78 | expectancy $-3.31/trade
exits: stop 21, trail 7
  (n=28 < 100: noise, not evidence)
last trades:
  CC           $21.48 -> $18.36 (-14.5%)  stop  0.2h
  SOLC         $21.33 -> $16.34 (-23.4%)  stop  0.5h
  SPILLY       $21.08 -> $17.38 (-17.5%)  stop  0.2h
  Grinch       $20.89 -> $17.77 (-14.9%)  stop  0.7h
  SWEENY       $20.74 -> $21.20 (+2.2%)  trail  0.8h
  zSDOGE       $20.76 -> $18.81 (-9.4%)  trail  0.3h
  NOCLAUDE     $20.66 -> $18.37 (-11.1%)  stop  1.7h
  GPRO         $20.55 -> $16.78 (-18.4%)  stop  1.0h
signals skipped by the sizer/risk rules: setup_rejected:lp_not_locked 72, setup_rejected:few_buyers_now 61, setup_rejected:sellers_dominate_now 35, setup_rejected:dumping_now 24, daily_loss_limit 24, setup_rejected:b_fresh 10, setup_rejected:top10_concentrated 9, setup_rejected:volume_dried_up 8, setup_rejected:b_bundled 4, cooldown_after_loss 3, setup_rejected:unknown:lp_lock 1, already_traded_token 1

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
signals skipped by the sizer/risk rules: cs:liquidity_too_low 61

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
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 87, cs_e:bundler_high 9, cs_e:unknown:lp_lock 1, cs_e:top10_high 1, cs_e:top10_concentrated 1, cs_e:lp_not_locked 1

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $434.51 (-13.1%) | cash $407.14 | open 2 | max drawdown -19.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 63 | win 17/63 (27%) | avg net -8.9% | realized $-71.25 | expectancy $-1.13/trade
exits: stop 45, trail 17, time 1
  (n=63 < 100: noise, not evidence)
open:
  XMAS         cost $10.72  now $15.28 (+42.5%)  held 0.5h
  GPRO         cost $10.89  now $12.09 (+11.0%)  held 0.2h
last trades:
  20267        $11.48 -> $9.11 (-20.7%)  stop  0.7h
  BTCC         $11.43 -> $8.44 (-26.1%)  stop  0.7h
  PRECIOUS     $11.51 -> $9.12 (-20.7%)  stop  6.5h
  NOCLAUDE     $11.19 -> $13.80 (+23.3%)  trail  0.7h
  ZOLC         $11.26 -> $6.54 (-41.9%)  stop  0.2h
  humanso      $11.14 -> $8.78 (-21.2%)  stop  0.2h
  7            $11.08 -> $0.00 (-100.0%)  stop  0.2h
  QBTC         $10.81 -> $7.36 (-31.9%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 605, cooldown_after_loss 16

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
signals skipped by the sizer/risk rules: cs_g:tier_2_excluded 39, cs_g:liquidity_too_low 23, cs_g:tier_3_excluded 5

================================================================
PAPER BOOK H: Mature survivor rotation (age >= 24h, liq >= $100k, fixed TP +35%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $484.04 (-3.2%) | cash $369.89 | open 5 | max drawdown -5.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 16 | win 5/16 (31%) | avg net -2.2% | realized $-9.19 | expectancy $-0.57/trade
exits: stop 9, time 4, tp 3
  (n=16 < 100: noise, not evidence)
open:
  PsyopAnime   cost $24.35  now $22.84 (-6.2%)  held 29.2h
  TROLL        cost $24.11  now $23.39 (-3.0%)  held 25.9h
  crypto       cost $23.90  now $22.26 (-6.9%)  held 16.0h
  CATE         cost $24.32  now $23.10 (-5.0%)  held 10.4h
  PINO         cost $24.24  now $22.56 (-6.9%)  held 2.7h
last trades:
  SOLC         $24.47 -> $19.39 (-20.8%)  stop  0.2h
  STONK        $24.93 -> $22.03 (-11.6%)  time  36.0h
  BANTHROPIC   $24.19 -> $19.58 (-19.1%)  stop  0.2h
  testicle     $24.63 -> $20.85 (-15.3%)  stop  8.7h
  SAPLING      $24.34 -> $20.36 (-16.3%)  stop  0.2h
  mihao        $24.50 -> $29.04 (+18.5%)  time  36.2h
  67           $23.82 -> $33.78 (+41.8%)  tp  0.8h
  WhiteWhale   $24.57 -> $24.71 (+0.6%)  time  36.0h
signals skipped by the sizer/risk rules: already_traded_token 944, max_open_positions 11

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $457.73 (-8.5%) | cash $435.53 | open 1 | max drawdown -10.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 20 | win 6/20 (30%) | avg net -8.4% | realized $-41.55 | expectancy $-2.08/trade
exits: time 10, stop 8, tp 2
  (n=20 < 100: noise, not evidence)
open:
  CATE         cost $22.92  now $22.20 (-3.1%)  held 2.4h
last trades:
  baton        $24.08 -> $25.56 (+6.1%)  time  24.0h
  PsyopAnime   $23.39 -> $18.69 (-20.1%)  stop  8.3h
  DOF          $23.58 -> $31.43 (+33.3%)  time  24.0h
  mihao        $23.43 -> $21.07 (-10.1%)  time  24.0h
  67           $23.24 -> $34.27 (+47.5%)  tp  1.0h
  PRECIOUS     $23.24 -> $14.06 (-39.5%)  stop  5.7h
  PINO         $23.21 -> $19.37 (-16.5%)  time  24.0h
  JOB          $23.77 -> $18.98 (-20.2%)  stop  8.7h
signals skipped by the sizer/risk rules: already_traded_token 636, max_open_positions 48

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-20 09:40 UTC
================================================================
equity $467.33 (-6.5%) | cash $426.69 | open 2 | max drawdown -7.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 14 | win 3/14 (21%) | avg net -7.7% | realized $-26.57 | expectancy $-1.90/trade
exits: stop 9, time 3, tp 2
  (n=14 < 100: noise, not evidence)
open:
  crypto       cost $23.29  now $21.69 (-6.9%)  held 16.0h
  SI           cost $23.45  now $18.96 (-19.2%)  held 14.7h
last trades:
  SOLC         $24.10 -> $19.09 (-20.8%)  stop  0.2h
  BANTHROPIC   $23.80 -> $18.62 (-21.8%)  stop  0.3h
  CATE         $24.27 -> $21.57 (-11.1%)  time  36.2h
  Rings        $23.98 -> $35.65 (+48.6%)  tp  33.2h
  SAPLING      $23.32 -> $18.32 (-21.5%)  stop  1.0h
  67           $23.29 -> $36.13 (+55.1%)  tp  1.5h
  mihao        $23.40 -> $18.64 (-20.3%)  stop  30.3h
  PINO         $23.17 -> $18.46 (-20.3%)  stop  22.0h
signals skipped by the sizer/risk rules: already_traded_token 901, max_open_positions 9

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $487.31 (-2.5%) | cash $384.75 | open 4 | max drawdown -3.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 4 | win 1/4 (25%) | avg net -16.0% | realized $-15.95 | expectancy $-3.99/trade
exits: stop 3, breakeven 1
  (n=4 < 100: noise, not evidence)
open:
  CLAUDIA      cost $24.94  now $21.04 (-15.6%)  held 27.9h
  STONK        cost $24.94  now $25.80 (+3.5%)  held 27.9h
  DOF          cost $24.94  now $33.04 (+32.5%)  held 27.7h
  PsyopAnime   cost $24.48  now $22.67 (-7.4%)  held 5.2h
last trades:
  mihao        $25.00 -> $19.78 (-20.9%)  stop  13.7h
  TWO          $24.93 -> $25.46 (+2.1%)  breakeven  13.3h
  SAPLING      $24.79 -> $18.62 (-24.9%)  stop  1.5h
  SOLC         $24.82 -> $19.72 (-20.5%)  stop  4.5h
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

CORESIGHT ARCHIVE (866 calls archived, 866 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             866   866     1.47x    33%     7%
tier 1                   176   176     1.49x    36%     8%
tier 2                   472   472     1.47x    30%     6%
tier 3                   162   162     1.33x    34%     9%
tier 5                    56    56     1.71x    41%     9%
bundler 0%               182   182     1.49x    36%     8%
bundler >0-20%           167   167     1.46x    31%     4%
bundler >20%             517   517     1.45x    32%     8%
smart money 0            274   274     1.49x    34%     9%
smart money 1-4          285   285     1.42x    30%     6%
smart money 5+           307   307     1.52x    34%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
