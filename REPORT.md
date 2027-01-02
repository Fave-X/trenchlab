# TrenchLab report

Updated: 2027-01-02 06:22 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           11486
passed SCOUT         12
  killed by SCORE    1
  killed by AUDIT    7
FINAL PASS           4

top kill reasons at first sighting (a pool can have several):
  too_young                    11131
  few_unique_buyers            11035
  liquidity_low                10154
  volume_below_liquidity        8303
  sells_dominate                3508
  wash_churn                    3503
  overheated                     990
  missing                        854
  too_old                        259
  lp_not_locked                    3

OUTCOMES (median price change from first sighting / first pass; 500 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    4    -0.8%   -24.7%   +43.0%   -73.8%    25%
SCOUT PASS, killed later      8    +9.9%   +20.6%   -17.8%   +34.0%    25%
KILLED (tracked)           1143    +0.0%    -0.4%    -3.6%    -0.4%    25%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                       8    -99.0%       -      25%
wash_churn                      7    +47.2%    -24.5%    29%
too_old                         5     -0.4%    -33.7%     0%
overheated                      5+572368.2%       -      60%
volume_below_liquidity          2    -46.1%       -      50%
liquidity_low                   1       -         -       0%
coresight_call                  1       -         -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         6    -72.5%       -      33%
70-79       4    +43.0%    -73.8%    25%
60-69       1       -         -       0%
<60         1    +37.0%    +34.0%     0%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      136     +0.0%     +0.0%     -0.5%    18%
<15%       30     +2.3%     -2.9%    +31.5%    27%
15-30%      1     +0.1%     +1.3%    +10.3%     0%
30%+        2     +0.1%     -0.2%       -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none       96     +0.0%     -0.0%     +0.6%    21%
<20%       71     +0.0%     +0.0%    -73.8%    18%
20%+        2       -         -         -       0%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      169     +0.0%     +0.0%     +0.4%    20%
tokens analysed: 92 | helius credits today: 1141/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%    4     0%    -22.5%   -22.2%   -30.9%
   -6%     20%    4     0%    -22.5%   -22.2%   -30.9%
   -6%     30%    4     0%    -22.5%   -22.2%   -30.9%
  -10%     12%    4     0%    -22.5%   -22.2%   -30.9%
  -10%     20%    4     0%    -22.5%   -22.2%   -30.9%
  -10%     30%    4     0%    -22.5%   -22.2%   -30.9%
  -15%     12%    4     0%    -23.5%   -22.2%   -30.9%
  -15%     20%    4     0%    -23.5%   -22.2%   -30.9%
  -15%     30%    4     0%    -23.5%   -22.2%   -30.9%
  -25%     12%    4     0%    -34.5%   -31.0%   -46.0%
  -25%     20%    4     0%    -34.5%   -31.0%   -46.0%
  -25%     30%    4     0%    -34.5%   -31.0%   -46.0%
  best so far: stop -6%, trail from +12% -> avg -22.5% per trade over n=4
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J             K             L
started                  12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10
equity                       $478.87       $484.79       $500.00       $457.33       $493.14       $474.06       $493.91       $511.75       $510.44       $450.64       $476.77       $482.04
return                         -4.2%         -3.0%         +0.0%         -8.5%         -1.4%         -5.2%         -1.2%         +2.4%         +2.1%         -9.9%         -4.6%         -3.6%
closed trades                      4             4             0             5             2             9             1             8             7             8             7             5
win rate                          0%            0%             -           20%           50%           11%            0%           38%           43%            0%           29%            0%
avg net / trade               -21.5%        -15.4%             -        -35.0%        -13.2%        -23.8%        -60.9%         +6.9%         +0.7%        -24.6%        -11.8%        -14.6%
expectancy $/trade            $-5.28        $-3.80             -        $-8.53        $-3.43        $-2.92        $-6.09        $+1.71        $+0.14        $-6.06        $-2.92        $-3.59
max drawdown                   -5.4%         -3.0%          0.0%         -8.5%         -3.9%         -5.4%         -1.3%         -3.2%         -6.5%        -11.8%         -5.1%         -3.6%
open now                           0             0             0             0             0             1             0             3             3             1             2             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $478.87 (-4.2%) | cash $478.87 | open 0 | max drawdown -5.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 4 | win 0/4 (0%) | avg net -21.5% | realized $-21.13 | expectancy $-5.28/trade
exits: stop 4
  (n=4 < 100: noise, not evidence)
last trades:
  Optimi       $25.00 -> $17.48 (-30.1%)  stop  0.5h
  SF           $24.62 -> $21.29 (-13.5%)  stop  0.2h
  DIABLO       $24.46 -> $19.09 (-22.0%)  stop  0.2h
  CREATE       $24.19 -> $19.28 (-20.3%)  stop  0.7h
signals skipped by the sizer/risk rules: already_traded_token 32

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $484.79 (-3.0%) | cash $484.79 | open 0 | max drawdown -3.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 4 | win 0/4 (0%) | avg net -15.4% | realized $-15.21 | expectancy $-3.80/trade
exits: stop 4
  (n=4 < 100: noise, not evidence)
last trades:
  Optimi       $25.00 -> $22.43 (-10.3%)  stop  0.3h
  SAM          $24.87 -> $20.78 (-16.5%)  stop  0.8h
  $LEANBOY     $24.67 -> $20.46 (-17.0%)  stop  0.2h
  DIABLO       $24.46 -> $20.12 (-17.7%)  stop  0.3h
signals skipped by the sizer/risk rules: setup_rejected:sellers_dominate_now 39, setup_rejected:b_bundled 10, setup_rejected:b_received 9, setup_rejected:few_buyers_now 5, setup_rejected:dumping_now 2, setup_rejected:volume_dried_up 1, setup_rejected:rc_danger:Single holder ownership 1, setup_rejected:rc_danger:Low Liquidity 1

================================================================
PAPER BOOK C: copy-trading watched wallets (30s delay, mirror exits)
  pricing: - | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)

BOOK C per wallet  (watching 3 wallets, 0 wallet trades seen)
  no copied trades yet

================================================================
PAPER BOOK D: CoreSight alerts (raw, 15m Starter delay)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $457.33 (-8.5%) | cash $457.33 | open 0 | max drawdown -8.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 5 | win 1/5 (20%) | avg net -35.0% | realized $-42.67 | expectancy $-8.53/trade
exits: stop 4, trail 1
  (n=5 < 100: noise, not evidence)
last trades:
  1st          $25.00 -> $4.97 (-80.1%)  stop  0.2h
  STD          $24.00 -> $32.21 (+34.2%)  trail  1.8h
  DIABLO       $24.41 -> $14.33 (-41.3%)  stop  0.3h
  MUESLI       $23.90 -> $17.43 (-27.1%)  stop  0.2h
  Normie       $23.58 -> $9.29 (-60.6%)  stop  0.5h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 3

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $493.14 (-1.4%) | cash $493.14 | open 0 | max drawdown -3.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 2 | win 1/2 (50%) | avg net -13.2% | realized $-6.86 | expectancy $-3.43/trade
exits: trail 1, stop 1
  (n=2 < 100: noise, not evidence)
last trades:
  STD          $25.00 -> $33.55 (+34.2%)  trail  1.8h
  Normie       $25.43 -> $10.02 (-60.6%)  stop  0.5h
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 5, cs_e:bundler_high 1

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $474.06 (-5.2%) | cash $461.52 | open 1 | max drawdown -5.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 9 | win 1/9 (11%) | avg net -23.8% | realized $-26.28 | expectancy $-2.92/trade
exits: stop 8, trail 1
  (n=9 < 100: noise, not evidence)
open:
  KINS         cost $12.20  now $12.54 (+2.8%)  held 10.0h
last trades:
  2027         $12.44 -> $9.28 (-25.4%)  stop  4.5h
  $LEANBOY     $12.36 -> $9.45 (-23.5%)  stop  0.5h
  FARTYBIRD    $12.47 -> $9.87 (-20.8%)  stop  0.3h
  SAM          $12.28 -> $15.57 (+26.8%)  trail  3.5h
  DIABLO       $12.30 -> $8.11 (-34.1%)  stop  0.3h
  LP           $12.13 -> $5.10 (-57.9%)  stop  0.2h
  Max          $12.22 -> $9.53 (-22.0%)  stop  2.2h
  WI           $12.00 -> $7.59 (-36.8%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 38

================================================================
PAPER BOOK G: CoreSight Tier 1/5 clean (wide -25% stop, +50% trail)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $493.91 (-1.2%) | cash $493.91 | open 0 | max drawdown -1.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 0/1 (0%) | avg net -60.9% | realized $-6.09 | expectancy $-6.09/trade
exits: stop 1
  (n=1 < 100: noise, not evidence)
last trades:
  Normie       $10.00 -> $3.91 (-60.9%)  stop  0.5h
signals skipped by the sizer/risk rules: cs_g:tier_2_excluded 4, cs_g:tier_3_excluded 2, cs_g:liquidity_too_low 1

================================================================
PAPER BOOK H: Mature survivor rotation (age >= 24h, liq >= $100k, fixed TP +35%)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $511.75 (+2.4%) | cash $438.52 | open 3 | max drawdown -3.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 8 | win 3/8 (38%) | avg net +6.9% | realized $+13.67 | expectancy $+1.71/trade
exits: stop 4, tp 3, time 1
  (n=8 < 100: noise, not evidence)
open:
  STONK        cost $24.88  now $23.07 (-7.3%)  held 35.5h
  CLAUDIA      cost $25.23  now $24.32 (-3.6%)  held 30.2h
  Punch        cost $25.04  now $25.84 (+3.2%)  held 28.5h
last trades:
  SOLC         $25.00 -> $36.24 (+45.0%)  tp  0.8h
  Max          $25.00 -> $21.16 (-15.4%)  stop  0.9h
  AINN         $25.25 -> $21.16 (-16.2%)  stop  0.8h
  three        $25.35 -> $21.35 (-15.8%)  stop  9.2h
  KINS         $24.95 -> $34.64 (+38.8%)  tp  1.8h
  AgenC        $25.59 -> $34.83 (+36.1%)  tp  2.5h
  SIR          $25.96 -> $21.82 (-15.9%)  stop  3.3h
  TROLL        $25.00 -> $24.57 (-1.7%)  time  36.2h
signals skipped by the sizer/risk rules: already_traded_token 414, max_open_positions 15

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $510.44 (+2.1%) | cash $428.19 | open 3 | max drawdown -6.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 7 | win 3/7 (43%) | avg net +0.7% | realized $+1.00 | expectancy $+0.14/trade
exits: stop 4, time 2, tp 1
  (n=7 < 100: noise, not evidence)
open:
  FCR          cost $24.19  now $32.26 (+33.4%)  held 19.7h
  AgenC        cost $24.34  now $25.06 (+3.0%)  held 18.4h
  CLAUDIA      cost $24.28  now $24.92 (+2.6%)  held 7.0h
last trades:
  AINN         $24.93 -> $19.18 (-23.0%)  stop  9.5h
  three        $24.99 -> $19.73 (-21.1%)  stop  9.0h
  KINS         $24.43 -> $18.38 (-24.8%)  stop  1.2h
  SOLC         $25.00 -> $28.99 (+16.0%)  time  24.2h
  Max          $24.93 -> $19.65 (-21.2%)  stop  21.5h
  STONK        $25.12 -> $25.54 (+1.7%)  time  24.0h
  P27          $24.53 -> $43.46 (+77.2%)  tp  0.2h
signals skipped by the sizer/risk rules: already_traded_token 200, max_open_positions 22

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $450.64 (-9.9%) | cash $426.26 | open 1 | max drawdown -11.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 8 | win 0/8 (0%) | avg net -24.6% | realized $-48.45 | expectancy $-6.06/trade
exits: stop 8
  (n=8 < 100: noise, not evidence)
open:
  CLAUDIA      cost $25.29  now $24.38 (-3.6%)  held 30.2h
last trades:
  AINN         $25.33 -> $17.63 (-30.4%)  stop  1.2h
  Max          $25.00 -> $19.41 (-22.3%)  stop  19.3h
  three        $25.15 -> $20.05 (-20.3%)  stop  22.5h
  KINS         $23.96 -> $16.18 (-32.5%)  stop  0.5h
  PINO         $24.78 -> $19.56 (-21.1%)  stop  19.8h
  SOLC         $25.00 -> $19.53 (-21.9%)  stop  28.2h
  AgenC        $24.30 -> $18.80 (-22.7%)  stop  8.7h
  SIR          $23.41 -> $17.31 (-26.0%)  stop  3.5h
signals skipped by the sizer/risk rules: already_traded_token 369, max_open_positions 40

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $476.77 (-4.6%) | cash $430.99 | open 2 | max drawdown -5.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 7 | win 2/7 (29%) | avg net -11.8% | realized $-20.44 | expectancy $-2.92/trade
exits: stop 5, trail 1, breakeven 1
  (n=7 < 100: noise, not evidence)
open:
  Pilly        cost $24.59  now $22.42 (-8.8%)  held 16.5h
  CLAUDIA      cost $23.98  now $23.36 (-2.6%)  held 1.7h
last trades:
  AINN         $25.00 -> $19.08 (-23.7%)  stop  0.8h
  Snape        $24.70 -> $19.73 (-20.1%)  stop  1.3h
  KINS         $24.45 -> $29.94 (+22.5%)  trail  5.7h
  Max          $24.42 -> $19.49 (-20.2%)  stop  11.7h
  AgenC        $24.50 -> $25.17 (+2.8%)  breakeven  16.4h
  SOLC         $24.54 -> $18.74 (-23.6%)  stop  7.5h
  PINO         $24.54 -> $19.57 (-20.3%)  stop  24.0h

================================================================
PAPER BOOK L: EU/US velocity breakout (08-22 UTC, BE+trail)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $482.04 (-3.6%) | cash $482.04 | open 0 | max drawdown -3.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 5 | win 0/5 (0%) | avg net -14.6% | realized $-17.96 | expectancy $-3.59/trade
exits: stop 4, breakeven 1
  (n=5 < 100: noise, not evidence)
last trades:
  SOLC         $25.00 -> $20.97 (-16.1%)  stop  0.5h
  SAM          $24.80 -> $20.33 (-18.0%)  stop  0.5h
  FARTYBIRD    $24.57 -> $19.51 (-20.6%)  stop  0.3h
  DIABLO       $24.32 -> $20.07 (-17.5%)  stop  0.2h
  KINS         $24.11 -> $23.95 (-0.6%)  breakeven  0.8h
signals skipped by the sizer/risk rules: already_traded_token 27

================================================================
HYPERLIQUID PERPS BOOK M: Hyperliquid Funding Carry (5L/5S dollar-neutral, 48h rebal)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $496.35 (-0.7%) | cash $499.70 | open 10 | funding $+1.72 | max drawdown -5.9%
ledger reconciles: YES
open:
  LONG  MINA       $50.00  entry 0.041988 -> 0.037422 (-4.67, fnd +0.766)
  LONG  BANANA     $50.00  entry 4.2221 -> 4.7825 (+7.34, fnd +0.705)
  LONG  TAO        $50.00  entry 156.86 -> 147.01 (-3.14, fnd -0.002)
  LONG  CC         $50.00  entry 0.097939 -> 0.096233 (-0.85, fnd +0.026)
  LONG  WLD        $50.00  entry 0.22677 -> 0.21385 (-2.76, fnd +0.093)
  SHORT LTC        $50.00  entry 39.967 -> 38.432 (+1.94, fnd +0.023)
  SHORT MON        $50.00  entry 0.008422 -> 0.009098 (-4.00, fnd +0.010)
  SHORT NEAR       $50.00  entry 2.5275 -> 2.4733 (+1.09, fnd +0.022)
  SHORT VVV        $50.00  entry 34.51 -> 36.158 (-2.33, fnd +0.056)
  SHORT USELESS    $50.00  entry 0.10121 -> 0.093116 (+4.02, fnd +0.025)

================================================================
HYPERLIQUID PERPS BOOK N: Hyperliquid Regime Z-Score (short +2.5s; long -2.8s if BTC>EMA168)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $513.25 (+2.7%) | cash $500.26 | open 5 | funding $+0.22 | max drawdown -3.6%
ledger reconciles: YES
closed 2 | win 1/2 (50%) | avg net +0.57% | realized $+0.57
  (n=2 < 100: forward verification in progress)
open:
  LONG  ONDO       $100.00  entry 0.1331 -> 0.13007 (-2.21, fnd +0.069)
  LONG  USELESS    $100.00  entry 0.10121 -> 0.093116 (-8.05, fnd -0.051)
  LONG  MON        $100.00  entry 0.008422 -> 0.009098 (+8.01, fnd -0.019)
  SHORT CASHCAT    $104.08  entry 0.051683 -> 0.048103 (+7.34, fnd +0.131)
  SHORT VVV        $104.46  entry 39.085 -> 36.158 (+7.90, fnd +0.076)
last trades:
  [L] FARTCOIN   +12.89 (+12.9%)  tp
  [S] POPCAT     -12.33 (-11.8%)  stop

CORESIGHT ARCHIVE (499 calls archived, 499 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             499   499     1.45x    33%     9%
tier 1                   118   118     1.36x    32%     9%
tier 2                   284   284     1.48x    32%     8%
tier 3                    59    59     1.32x    31%    14%
tier 5                    38    38     1.64x    42%     8%
bundler 0%               122   122     1.39x    32%     9%
bundler >0-20%            91    91     1.40x    29%     3%
bundler >20%             286   286     1.47x    34%    11%
smart money 0            225   225     1.43x    29%     9%
smart money 1-4          175   175     1.43x    37%    10%
smart money 5+            99    99     1.56x    32%     9%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
