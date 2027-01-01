# TrenchLab report

Updated: 2027-01-01 01:02 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           2432
passed SCOUT         4
  killed by SCORE    1
  killed by AUDIT    2
FINAL PASS           1

top kill reasons at first sighting (a pool can have several):
  few_unique_buyers             2321
  too_young                     2298
  liquidity_low                 2153
  volume_below_liquidity        1830
  wash_churn                     749
  sells_dominate                 740
  overheated                     197
  missing                        130
  too_old                        105
  lp_not_locked                    1

OUTCOMES (median price change from first sighting / first pass; 89 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    1   +17.9%   -29.5%      -        -       0%
SCOUT PASS, killed later      3   +12.1%   +10.1%   -17.8%      -      67%
KILLED (tracked)            283    -0.1%    -0.6%    -1.1%      -      19%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_old                         4     +6.5%       -       0%
wash_churn                      3    +47.2%       -       0%
too_young                       3       -         -      33%
volume_below_liquidity          1   -100.0%       -     100%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         2    -72.5%       -     100%
70-79       1       -         -       0%
<60         1    +37.0%       -       0%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none       39     +0.0%     +0.0%       -      10%
<15%       11     -3.1%     -0.4%       -       9%
bundled     n   +1h med   +4h med  +24h med   rug%
none       38     +0.0%     +0.0%       -       8%
<20%       12     -5.8%       -         -      17%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%       50     +0.0%     +0.0%       -      10%
tokens analysed: 31 | helius credits today: 439/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%    1     0%    -30.9%   -30.9%   -30.9%
   -6%     20%    1     0%    -30.9%   -30.9%   -30.9%
   -6%     30%    1     0%    -30.9%   -30.9%   -30.9%
  -10%     12%    1     0%    -30.9%   -30.9%   -30.9%
  -10%     20%    1     0%    -30.9%   -30.9%   -30.9%
  -10%     30%    1     0%    -30.9%   -30.9%   -30.9%
  -15%     12%    1     0%    -30.9%   -30.9%   -30.9%
  -15%     20%    1     0%    -30.9%   -30.9%   -30.9%
  -15%     30%    1     0%    -30.9%   -30.9%   -30.9%
  -25%     12%    1     0%    -30.9%   -30.9%   -30.9%
  -25%     20%    1     0%    -30.9%   -30.9%   -30.9%
  -25%     30%    1     0%    -30.9%   -30.9%   -30.9%
  best so far: stop -6%, trail from +12% -> avg -30.9% per trade over n=1
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J             K             L
started                  12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10
equity                       $492.48       $497.43       $500.00       $479.97       $500.00       $497.02       $500.00       $499.07       $504.71       $498.42       $488.36       $495.97
return                         -1.5%         -0.5%         +0.0%         -4.0%         +0.0%         -0.6%         +0.0%         -0.2%         +0.9%         -0.3%         -2.3%         -0.8%
closed trades                      1             1             0             1             0             1             0             3             0             0             2             1
win rate                          0%            0%             -            0%             -            0%             -           33%             -             -            0%            0%
avg net / trade               -30.1%        -10.3%             -        -80.1%             -        -20.7%             -         +4.5%             -             -        -21.9%        -16.1%
expectancy $/trade            $-7.52        $-2.57             -       $-20.03             -        $-2.59             -        $+1.10             -             -        $-5.45        $-4.03
max drawdown                   -2.7%         -0.5%          0.0%         -4.0%          0.0%         -0.6%          0.0%         -1.6%         -2.0%         -1.9%         -2.3%         -0.8%
open now                           0             0             0             0             0             1             0             4             5             5             2             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $492.48 (-1.5%) | cash $492.48 | open 0 | max drawdown -2.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 0/1 (0%) | avg net -30.1% | realized $-7.52 | expectancy $-7.52/trade
exits: stop 1
  (n=1 < 100: noise, not evidence)
last trades:
  Optimi       $25.00 -> $17.48 (-30.1%)  stop  0.5h

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $497.43 (-0.5%) | cash $497.43 | open 0 | max drawdown -0.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 0/1 (0%) | avg net -10.3% | realized $-2.57 | expectancy $-2.57/trade
exits: stop 1
  (n=1 < 100: noise, not evidence)
last trades:
  Optimi       $25.00 -> $22.43 (-10.3%)  stop  0.3h
signals skipped by the sizer/risk rules: setup_rejected:sellers_dominate_now 13, setup_rejected:b_received 7, setup_rejected:dumping_now 1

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
equity $479.97 (-4.0%) | cash $479.97 | open 0 | max drawdown -4.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 0/1 (0%) | avg net -80.1% | realized $-20.03 | expectancy $-20.03/trade
exits: stop 1
  (n=1 < 100: noise, not evidence)
last trades:
  1st          $25.00 -> $4.97 (-80.1%)  stop  0.2h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 1

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: - | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 2

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $497.02 (-0.6%) | cash $484.97 | open 1 | max drawdown -0.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 0/1 (0%) | avg net -20.7% | realized $-2.59 | expectancy $-2.59/trade
exits: stop 1
  (n=1 < 100: noise, not evidence)
open:
  2027         cost $12.44  now $12.05 (-3.1%)  held 0.2h
last trades:
  SOLC         $12.50 -> $9.91 (-20.7%)  stop  1.1h
signals skipped by the sizer/risk rules: already_traded_token 4

================================================================
PAPER BOOK G: CoreSight Tier 1/5 clean (wide -25% stop, +50% trail)
  pricing: - | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
signals skipped by the sizer/risk rules: cs_g:tier_3_excluded 1, cs_g:tier_2_excluded 1

================================================================
PAPER BOOK H: Mature survivor rotation (age >= 24h, liq >= $100k, fixed TP +35%)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $499.07 (-0.2%) | cash $402.85 | open 4 | max drawdown -1.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 3 | win 1/3 (33%) | avg net +4.5% | realized $+3.31 | expectancy $+1.10/trade
exits: stop 2, tp 1
  (n=3 < 100: noise, not evidence)
open:
  TROLL        cost $25.00  now $25.13 (+0.5%)  held 6.9h
  STONK        cost $24.88  now $24.66 (-0.9%)  held 6.2h
  three        cost $25.35  now $23.24 (-8.3%)  held 4.4h
  CLAUDIA      cost $25.23  now $23.19 (-8.1%)  held 0.9h
last trades:
  SOLC         $25.00 -> $36.24 (+45.0%)  tp  0.8h
  Max          $25.00 -> $21.16 (-15.4%)  stop  0.9h
  AINN         $25.25 -> $21.16 (-16.2%)  stop  0.8h
signals skipped by the sizer/risk rules: already_traded_token 83, max_open_positions 1

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $504.71 (+0.9%) | cash $375.03 | open 5 | max drawdown -2.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
open:
  SOLC         cost $25.00  now $29.44 (+17.7%)  held 6.5h
  AINN         cost $24.93  now $26.65 (+6.9%)  held 6.2h
  STONK        cost $25.12  now $24.63 (-1.9%)  held 6.0h
  three        cost $24.99  now $20.60 (-17.6%)  held 4.5h
  Max          cost $24.93  now $28.35 (+13.7%)  held 3.7h
signals skipped by the sizer/risk rules: already_traded_token 40, max_open_positions 10

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $498.42 (-0.3%) | cash $374.23 | open 5 | max drawdown -1.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
open:
  SOLC         cost $25.00  now $31.17 (+24.7%)  held 6.9h
  Max          cost $25.00  now $25.56 (+2.3%)  held 6.9h
  three        cost $25.15  now $23.05 (-8.3%)  held 4.4h
  AINN         cost $25.33  now $21.16 (-16.4%)  held 1.0h
  CLAUDIA      cost $25.29  now $23.24 (-8.1%)  held 0.9h
signals skipped by the sizer/risk rules: already_traded_token 76, max_open_positions 4

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $488.36 (-2.3%) | cash $440.06 | open 2 | max drawdown -2.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 2 | win 0/2 (0%) | avg net -21.9% | realized $-10.90 | expectancy $-5.45/trade
exits: stop 2
  (n=2 < 100: noise, not evidence)
open:
  AgenC        cost $24.50  now $24.49 (-0.0%)  held 0.7h
  PINO         cost $24.54  now $23.81 (-3.0%)  held 0.7h
last trades:
  AINN         $25.00 -> $19.08 (-23.7%)  stop  0.8h
  Snape        $24.70 -> $19.73 (-20.1%)  stop  1.3h

================================================================
PAPER BOOK L: EU/US velocity breakout (08-22 UTC, BE+trail)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $495.97 (-0.8%) | cash $495.97 | open 0 | max drawdown -0.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 0/1 (0%) | avg net -16.1% | realized $-4.03 | expectancy $-4.03/trade
exits: stop 1
  (n=1 < 100: noise, not evidence)
last trades:
  SOLC         $25.00 -> $20.97 (-16.1%)  stop  0.5h
signals skipped by the sizer/risk rules: already_traded_token 4

================================================================
HYPERLIQUID PERPS BOOK M: Hyperliquid Funding Carry (5L/5S dollar-neutral, 48h rebal)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $512.57 (+2.5%) | cash $499.70 | open 10 | funding $+0.59 | max drawdown -0.8%
ledger reconciles: YES
open:
  LONG  MINA       $50.00  entry 0.041988 -> 0.041627 (-0.16, fnd +0.269)
  LONG  BANANA     $50.00  entry 4.2221 -> 4.8604 (+7.81, fnd +0.246)
  LONG  TAO        $50.00  entry 156.86 -> 155.62 (-0.40, fnd -0.002)
  LONG  CC         $50.00  entry 0.097939 -> 0.10465 (+3.45, fnd +0.019)
  LONG  WLD        $50.00  entry 0.22677 -> 0.22873 (+0.47, fnd +0.036)
  SHORT LTC        $50.00  entry 39.967 -> 39.923 (+0.06, fnd +0.004)
  SHORT MON        $50.00  entry 0.008422 -> 0.008608 (-1.10, fnd -0.000)
  SHORT NEAR       $50.00  entry 2.5275 -> 2.502 (+0.51, fnd +0.004)
  SHORT VVV        $50.00  entry 34.51 -> 34.702 (-0.27, fnd +0.004)
  SHORT USELESS    $50.00  entry 0.10121 -> 0.096107 (+2.53, fnd +0.004)

================================================================
HYPERLIQUID PERPS BOOK N: Hyperliquid Regime Z-Score (short +2.5s; long -2.8s if BTC>EMA168)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $499.93 (-0.0%) | cash $499.76 | open 4 | funding $+0.04 | max drawdown -1.2%
ledger reconciles: YES
open:
  LONG  ONDO       $100.00  entry 0.1331 -> 0.13676 (+2.80, fnd +0.053)
  LONG  USELESS    $100.00  entry 0.10121 -> 0.096107 (-5.05, fnd -0.009)
  LONG  FARTCOIN   $100.00  entry 0.05999 -> 0.06012 (+0.21, fnd -0.009)
  LONG  MON        $100.00  entry 0.008422 -> 0.008608 (+2.21, fnd +0.000)

CORESIGHT ARCHIVE (490 calls archived, 490 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             490   490     1.45x    33%     9%
tier 1                   116   116     1.36x    33%     9%
tier 2                   280   280     1.47x    32%     8%
tier 3                    57    57     1.34x    32%    14%
tier 5                    37    37     1.68x    43%     8%
bundler 0%               120   120     1.39x    32%     9%
bundler >0-20%            90    90     1.38x    29%     3%
bundler >20%             280   280     1.47x    34%    11%
smart money 0            221   221     1.45x    30%     9%
smart money 1-4          173   173     1.43x    37%    10%
smart money 5+            96    96     1.58x    32%     8%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
