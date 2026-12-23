# TrenchLab report

Updated: 2026-12-23 02:32 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           52508
passed SCOUT         104
  killed by SCORE    10
  killed by AUDIT    49
FINAL PASS           45

top kill reasons at first sighting (a pool can have several):
  too_young                    51626
  few_unique_buyers            49794
  liquidity_low                48771
  volume_below_liquidity       38744
  sells_dominate               15675
  wash_churn                   14228
  overheated                    5678
  missing                       1819
  too_old                        553
  coresight_call                  65

OUTCOMES (median price change from first sighting / first pass; 3449 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   45    +1.8%    -7.9%   -39.6%   -85.9%    56%
SCOUT PASS, killed later     59   +11.7%   +27.5%   -12.0%   -53.6%    58%
KILLED (tracked)           5873    +2.7%    -1.1%   -65.5%    -0.2%    26%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     178    -18.8%       -      12%
coresight_call                 64     -3.6%   +478.4%     6%
wash_churn                     27    -25.5%       -      22%
overheated                     18    -72.4%       -      22%
too_old                        13     -0.9%    +44.8%     8%
liquidity_low                  12     +0.0%    -69.7%    17%
volume_below_liquidity          7     +7.6%    -99.8%    57%
sells_dominate                  2    -48.6%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        46    -50.7%    -99.5%    67%
70-79      42    -19.0%    -80.9%    55%
60-69      10    -13.0%    -55.8%    20%
<60         6    -12.0%    -53.6%    50%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      475    +10.0%    -32.1%    -73.9%    35%
<15%      300     +6.5%     +0.9%     +5.4%    15%
15-30%      3     -0.6%     -0.5%    -44.7%    67%
30%+        9     +0.3%     -0.3%     -0.2%     0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      468     +1.1%     -4.0%    -27.3%    33%
<20%      284    +22.1%     -1.6%    +24.1%    20%
20%+       35    +20.2%     -3.7%       -       3%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      782     +7.6%     -4.0%    -24.7%    27%
20-40%      3   +149.9%   +201.9%       -      33%
40%+        2     +0.0%     +0.0%       -       0%
tokens analysed: 667 | helius credits today: 910/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   45    29%     -1.9%   -12.4%   -99.2%
   -6%     20%   45    29%     -2.2%   -13.3%   -99.2%
   -6%     30%   45    24%     -3.4%   -14.4%   -99.2%
  -10%     12%   45    31%     -2.0%   -14.8%   -99.2%
  -10%     20%   45    31%     -3.0%   -16.4%   -99.2%
  -10%     30%   45    24%     -4.9%   -17.7%   -99.2%
  -15%     12%   45    33%     -2.4%   -18.7%   -99.2%
  -15%     20%   45    33%     -3.7%   -20.3%   -99.2%
  -15%     30%   45    27%     -6.6%   -21.1%   -99.2%
  -25%     12%   45    36%     -6.2%   -10.5%   -99.3%
  -25%     20%   45    36%    -10.1%   -28.3%   -99.8%
  -25%     30%   45    29%    -15.7%   -29.4%   -99.8%
  best so far: stop -6%, trail from +12% -> avg -1.9% per trade over n=45
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J             K             L
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-18 14:50   12-18 14:50   12-20 09:30   12-20 09:30   12-20 09:40   12-22 13:00   12-22 13:00
equity                       $500.91       $415.22       $500.00       $343.50       $432.16       $473.69       $490.80       $478.83       $465.85       $467.60       $492.46       $471.19
return                         +0.2%        -17.0%         +0.0%        -31.3%        -13.6%         -5.3%         -1.8%         -4.2%         -6.8%         -6.5%         -1.5%         -5.8%
closed trades                     34            25             0            46             9            51             2            14            13            11             0             9
win rate                         26%           24%             -           17%            0%           31%            0%           21%           31%           18%             -           33%
avg net / trade                +1.0%        -14.6%             -        -15.9%        -32.0%         -3.0%        -46.2%         -5.6%        -11.0%        -11.1%             -        -12.5%
expectancy $/trade            $+0.03        $-3.39             -        $-3.39        $-7.54        $-0.48        $-4.60        $-1.38        $-2.74        $-2.72             -        $-3.20
max drawdown                  -24.1%        -21.6%          0.0%        -34.2%        -14.7%        -19.1%         -2.6%         -4.9%         -9.0%         -7.9%         -1.8%         -7.5%
open now                           0             0             0             1             0             1             0             3             4             2             5             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $500.91 (+0.2%) | cash $500.91 | open 0 | max drawdown -24.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 34 | win 9/34 (26%) | avg net +1.0% | realized $+0.91 | expectancy $+0.03/trade
exits: stop 23, trail 11
  (n=34 < 100: noise, not evidence)
last trades:
  CLANKER      $23.61 -> $22.83 (-3.3%)  trail  3.0h
  Pilly        $23.79 -> $39.72 (+67.0%)  trail  1.8h
  OBLIT        $24.37 -> $19.43 (-20.3%)  stop  0.2h
  SPILLY       $24.12 -> $51.89 (+115.1%)  trail  0.8h
  RYOSHI       $25.51 -> $19.79 (-22.4%)  stop  1.2h
  Grinch       $25.22 -> $21.55 (-14.6%)  stop  0.2h
  GRINCH       $25.04 -> $29.38 (+17.3%)  trail  0.5h
  ZSHIB        $25.26 -> $21.05 (-16.6%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 192, daily_loss_limit 50, cooldown_after_loss 6, max_open_positions 2

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $415.22 (-17.0%) | cash $415.22 | open 0 | max drawdown -21.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 25 | win 6/25 (24%) | avg net -14.6% | realized $-84.78 | expectancy $-3.39/trade
exits: stop 19, trail 6
  (n=25 < 100: noise, not evidence)
last trades:
  SPEPE        $22.04 -> $19.72 (-10.5%)  stop  0.7h
  BANTHROPIC   $21.92 -> $17.80 (-18.8%)  stop  0.7h
  Cheesemas    $21.72 -> $17.06 (-21.4%)  stop  0.2h
  CC           $21.48 -> $18.36 (-14.5%)  stop  0.2h
  SOLC         $21.33 -> $16.34 (-23.4%)  stop  0.5h
  SPILLY       $21.08 -> $17.38 (-17.5%)  stop  0.2h
  Grinch       $20.89 -> $17.77 (-14.9%)  stop  0.7h
  SWEENY       $20.74 -> $21.20 (+2.2%)  trail  0.8h
signals skipped by the sizer/risk rules: setup_rejected:few_buyers_now 60, setup_rejected:lp_not_locked 58, setup_rejected:sellers_dominate_now 29, daily_loss_limit 24, setup_rejected:dumping_now 21, setup_rejected:b_fresh 10, setup_rejected:top10_concentrated 9, setup_rejected:volume_dried_up 8, setup_rejected:b_bundled 4, cooldown_after_loss 3, setup_rejected:unknown:lp_lock 1, already_traded_token 1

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
equity $343.50 (-31.3%) | cash $326.82 | open 1 | max drawdown -34.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 46 | win 8/46 (17%) | avg net -15.9% | realized $-155.98 | expectancy $-3.39/trade
exits: stop 35, trail 10, time 1
  (n=46 < 100: noise, not evidence)
open:
  MERS         cost $17.20  now $16.68 (-3.0%)  held 0.5h
last trades:
  Xeet         $19.09 -> $14.68 (-23.1%)  stop  0.3h
  CEPE         $18.87 -> $12.20 (-35.3%)  stop  0.3h
  MIMIC        $18.53 -> $13.14 (-29.1%)  stop  0.2h
  FIESTA       $18.27 -> $12.00 (-34.3%)  stop  0.2h
  RYOSHI       $18.27 -> $14.97 (-18.1%)  stop  0.3h
  LunCoSim     $17.79 -> $14.96 (-15.9%)  stop  0.7h
  Popcat       $17.65 -> $5.46 (-69.0%)  stop  0.7h
  MUNARA       $17.04 -> $20.33 (+19.3%)  trail  0.7h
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
equity $473.69 (-5.3%) | cash $463.57 | open 1 | max drawdown -19.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 51 | win 16/51 (31%) | avg net -3.0% | realized $-24.54 | expectancy $-0.48/trade
exits: stop 34, trail 16, time 1
  (n=51 < 100: noise, not evidence)
open:
  ZECC         cost $11.89  now $10.12 (-14.9%)  held 0.2h
last trades:
  RYOSHI       $12.17 -> $9.45 (-22.3%)  stop  0.5h
  SANTADOGE    $12.18 -> $8.76 (-28.1%)  stop  0.7h
  Cheese       $12.02 -> $9.59 (-20.2%)  stop  3.5h
  Grinch       $11.96 -> $8.80 (-26.4%)  stop  1.0h
  SWEENY       $11.90 -> $19.02 (+59.9%)  trail  0.7h
  BTCC         $12.06 -> $5.08 (-57.8%)  stop  0.3h
  GRINCH       $11.88 -> $9.41 (-20.8%)  stop  0.2h
  ZOLC         $11.82 -> $14.43 (+22.1%)  trail  0.8h
signals skipped by the sizer/risk rules: already_traded_token 561, cooldown_after_loss 15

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
equity $478.83 (-4.2%) | cash $407.68 | open 3 | max drawdown -4.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 14 | win 3/14 (21%) | avg net -5.6% | realized $-19.29 | expectancy $-1.38/trade
exits: stop 9, time 3, tp 2
  (n=14 < 100: noise, not evidence)
open:
  WhiteWhale   cost $24.57  now $26.86 (+9.3%)  held 28.2h
  PsyopAnime   cost $24.35  now $22.22 (-8.8%)  held 7.0h
  TROLL        cost $24.11  now $22.07 (-8.5%)  held 3.7h
last trades:
  neet         $24.74 -> $20.97 (-15.2%)  stop  17.2h
  CLAUDIA      $24.84 -> $22.19 (-10.7%)  time  36.0h
  SOLC         $24.47 -> $19.39 (-20.8%)  stop  0.2h
  STONK        $24.93 -> $22.03 (-11.6%)  time  36.0h
  BANTHROPIC   $24.19 -> $19.58 (-19.1%)  stop  0.2h
  testicle     $24.63 -> $20.85 (-15.3%)  stop  8.7h
  SAPLING      $24.34 -> $20.36 (-16.3%)  stop  0.2h
  mihao        $24.50 -> $29.04 (+18.5%)  time  36.2h
signals skipped by the sizer/risk rules: already_traded_token 659, max_open_positions 9

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $465.85 (-6.8%) | cash $370.82 | open 4 | max drawdown -9.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 13 | win 4/13 (31%) | avg net -11.0% | realized $-35.57 | expectancy $-2.74/trade
exits: time 7, stop 5, tp 1
  (n=13 < 100: noise, not evidence)
open:
  DOF          cost $23.58  now $30.36 (+28.7%)  held 21.2h
  mihao        cost $23.43  now $22.57 (-3.7%)  held 17.4h
  PINO         cost $23.21  now $22.34 (-3.7%)  held 9.2h
  PsyopAnime   cost $23.39  now $19.76 (-15.5%)  held 7.2h
last trades:
  CLAUDIA      $24.84 -> $22.58 (-9.1%)  time  24.2h
  BANTHROPIC   $23.66 -> $16.48 (-30.4%)  stop  2.2h
  testicle     $23.42 -> $38.03 (+62.4%)  tp  6.8h
  WhiteWhale   $24.07 -> $19.21 (-20.2%)  stop  6.8h
  SOLC         $24.00 -> $15.21 (-36.6%)  stop  3.2h
  Rings        $23.26 -> $21.18 (-8.9%)  time  24.2h
  STONK        $23.36 -> $21.84 (-6.5%)  time  24.0h
  baton        $24.08 -> $25.56 (+6.1%)  time  24.0h
signals skipped by the sizer/risk rules: already_traded_token 479, max_open_positions 48

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-20 09:40 UTC
================================================================
equity $467.60 (-6.5%) | cash $423.48 | open 2 | max drawdown -7.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 11 | win 2/11 (18%) | avg net -11.1% | realized $-29.95 | expectancy $-2.72/trade
exits: stop 7, time 3, tp 1
  (n=11 < 100: noise, not evidence)
open:
  mihao        cost $23.40  now $22.47 (-4.0%)  held 18.2h
  PINO         cost $23.17  now $21.65 (-6.6%)  held 8.7h
last trades:
  AgenC        $25.00 -> $19.65 (-21.4%)  stop  30.3h
  TWO          $24.80 -> $26.31 (+6.1%)  time  36.0h
  CLAUDIA      $24.87 -> $22.21 (-10.7%)  time  36.0h
  SOLC         $24.10 -> $19.09 (-20.8%)  stop  0.2h
  BANTHROPIC   $23.80 -> $18.62 (-21.8%)  stop  0.3h
  CATE         $24.27 -> $21.57 (-11.1%)  time  36.2h
  Rings        $23.98 -> $35.65 (+48.6%)  tp  33.2h
  SAPLING      $23.32 -> $18.32 (-21.5%)  stop  1.0h
signals skipped by the sizer/risk rules: already_traded_token 623, max_open_positions 9

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $492.46 (-1.5%) | cash $375.25 | open 5 | max drawdown -1.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
open:
  mihao        cost $25.00  now $21.38 (-14.5%)  held 8.0h
  TWO          cost $24.93  now $23.17 (-7.1%)  held 6.0h
  CLAUDIA      cost $24.94  now $21.91 (-12.2%)  held 5.7h
  STONK        cost $24.94  now $25.26 (+1.3%)  held 5.7h
  DOF          cost $24.94  now $25.50 (+2.3%)  held 5.5h
signals skipped by the sizer/risk rules: max_open_positions 3

================================================================
PAPER BOOK L: EU/US velocity breakout (08-22 UTC, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $471.19 (-5.8%) | cash $471.19 | open 0 | max drawdown -7.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 9 | win 3/9 (33%) | avg net -12.5% | realized $-28.81 | expectancy $-3.20/trade
exits: stop 6, trail 3
  (n=9 < 100: noise, not evidence)
last trades:
  SPILLY       $25.16 -> $12.37 (-50.8%)  stop  0.2h
  BANTHROPIC   $25.00 -> $30.03 (+20.1%)  trail  1.5h
  Trilly       $25.14 -> $14.30 (-43.1%)  stop  0.2h
  Grinch       $25.14 -> $20.87 (-17.0%)  stop  0.8h
  SWEENY       $23.65 -> $37.88 (+60.2%)  trail  0.7h
  Cheese       $24.55 -> $20.56 (-16.3%)  stop  3.0h
  Pilly        $23.65 -> $25.51 (+7.9%)  trail  4.0h
  BTCC         $24.26 -> $10.29 (-57.6%)  stop  0.3h
signals skipped by the sizer/risk rules: already_traded_token 58

CORESIGHT ARCHIVE (861 calls archived, 861 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             861   861     1.46x    32%     7%
tier 1                   176   176     1.49x    36%     8%
tier 2                   468   468     1.46x    29%     6%
tier 3                   161   161     1.34x    34%     9%
tier 5                    56    56     1.64x    39%     9%
bundler 0%               182   182     1.49x    36%     8%
bundler >0-20%           167   167     1.46x    31%     4%
bundler >20%             512   512     1.45x    32%     7%
smart money 0            273   273     1.49x    33%     9%
smart money 1-4          281   281     1.41x    30%     5%
smart money 5+           307   307     1.52x    34%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
