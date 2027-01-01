# TrenchLab report

Updated: 2027-01-01 12:42 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           6069
passed SCOUT         7
  killed by SCORE    1
  killed by AUDIT    4
FINAL PASS           2

top kill reasons at first sighting (a pool can have several):
  too_young                     5839
  few_unique_buyers             5783
  liquidity_low                 5517
  volume_below_liquidity        4488
  wash_churn                    2056
  sells_dominate                1865
  overheated                     547
  missing                        225
  too_old                        167
  lp_not_locked                    1

OUTCOMES (median price change from first sighting / first pass; 289 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    2   +10.6%   -11.1%    -1.7%      -       0%
SCOUT PASS, killed later      5    +9.1%   +15.4%   -72.5%      -      40%
KILLED (tracked)            723    +0.0%    -0.1%    -2.3%      -      23%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                       8    -99.5%       -      25%
wash_churn                      4   +102.6%       -      25%
too_old                         4     -1.8%       -       0%
overheated                      4+1144721.4%       -      50%
volume_below_liquidity          2   -100.0%       -      50%
liquidity_low                   1       -         -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         3    -86.2%       -      67%
70-79       3     -1.7%       -       0%
<60         1    +37.0%       -       0%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none       95     +0.0%     +0.0%       -      15%
<15%       24     +2.0%     -2.9%       -      25%
30%+        1     +0.0%     +0.0%       -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none       60     +0.3%     +0.0%       -      17%
<20%       58     +0.0%     +0.0%       -      17%
20%+        2       -         -         -       0%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      120     +0.0%     +0.0%       -      17%
tokens analysed: 68 | helius credits today: 3265/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%    2     0%    -22.8%   -22.8%   -30.9%
   -6%     20%    2     0%    -22.8%   -22.8%   -30.9%
   -6%     30%    2     0%    -22.8%   -22.8%   -30.9%
  -10%     12%    2     0%    -22.8%   -22.8%   -30.9%
  -10%     20%    2     0%    -22.8%   -22.8%   -30.9%
  -10%     30%    2     0%    -22.8%   -22.8%   -30.9%
  -15%     12%    2     0%    -24.8%   -24.8%   -30.9%
  -15%     20%    2     0%    -24.8%   -24.8%   -30.9%
  -15%     30%    2     0%    -24.8%   -24.8%   -30.9%
  -25%     12%    2     0%    -30.5%   -30.5%   -30.9%
  -25%     20%    2     0%    -30.5%   -30.5%   -30.9%
  -25%     30%    2     0%    -30.5%   -30.5%   -30.9%
  best so far: stop -6%, trail from +12% -> avg -22.8% per trade over n=2
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J             K             L
started                  12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10
equity                       $489.15       $489.13       $500.00       $488.18       $508.55       $494.25       $500.00       $517.29       $490.31       $485.87       $492.28       $491.50
return                         -2.2%         -2.2%         +0.0%         -2.4%         +1.7%         -1.2%         +0.0%         +3.5%         -1.9%         -2.8%         -1.5%         -1.7%
closed trades                      2             3             0             2             1             3             0             5             3             1             3             2
win rate                          0%            0%             -           50%          100%            0%             -           40%            0%            0%           33%            0%
avg net / trade               -21.8%        -14.6%             -        -23.0%        +34.2%        -23.2%             -         +7.3%        -23.0%        -30.4%         -7.1%        -17.1%
expectancy $/trade            $-5.42        $-3.62             -        $-5.91        $+8.55        $-2.88             -        $+1.80        $-5.69        $-7.70        $-1.80        $-4.25
max drawdown                   -3.4%         -2.2%          0.0%         -4.7%         -0.9%         -2.3%          0.0%         -1.7%         -6.5%         -5.2%         -3.3%         -1.7%
open now                           0             0             0             0             0             1             0             5             5             5             3             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $489.15 (-2.2%) | cash $489.15 | open 0 | max drawdown -3.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 2 | win 0/2 (0%) | avg net -21.8% | realized $-10.85 | expectancy $-5.42/trade
exits: stop 2
  (n=2 < 100: noise, not evidence)
last trades:
  Optimi       $25.00 -> $17.48 (-30.1%)  stop  0.5h
  SF           $24.62 -> $21.29 (-13.5%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 11

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $489.13 (-2.2%) | cash $489.13 | open 0 | max drawdown -2.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 3 | win 0/3 (0%) | avg net -14.6% | realized $-10.87 | expectancy $-3.62/trade
exits: stop 3
  (n=3 < 100: noise, not evidence)
last trades:
  Optimi       $25.00 -> $22.43 (-10.3%)  stop  0.3h
  SAM          $24.87 -> $20.78 (-16.5%)  stop  0.8h
  $LEANBOY     $24.67 -> $20.46 (-17.0%)  stop  0.2h
signals skipped by the sizer/risk rules: setup_rejected:sellers_dominate_now 38, setup_rejected:b_received 9, setup_rejected:b_bundled 8, setup_rejected:few_buyers_now 5, setup_rejected:volume_dried_up 1, setup_rejected:rc_danger:Single holder ownership 1, setup_rejected:rc_danger:Low Liquidity 1, setup_rejected:dumping_now 1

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
equity $488.18 (-2.4%) | cash $488.18 | open 0 | max drawdown -4.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 2 | win 1/2 (50%) | avg net -23.0% | realized $-11.82 | expectancy $-5.91/trade
exits: stop 1, trail 1
  (n=2 < 100: noise, not evidence)
last trades:
  1st          $25.00 -> $4.97 (-80.1%)  stop  0.2h
  STD          $24.00 -> $32.21 (+34.2%)  trail  1.8h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 2

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $508.55 (+1.7%) | cash $508.55 | open 0 | max drawdown -0.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 1/1 (100%) | avg net +34.2% | realized $+8.55 | expectancy $+8.55/trade
exits: trail 1
  (n=1 < 100: noise, not evidence)
last trades:
  STD          $25.00 -> $33.55 (+34.2%)  trail  1.8h
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 3

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $494.25 (-1.2%) | cash $479.07 | open 1 | max drawdown -2.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 3 | win 0/3 (0%) | avg net -23.2% | realized $-8.65 | expectancy $-2.88/trade
exits: stop 3
  (n=3 < 100: noise, not evidence)
open:
  SAM          cost $12.28  now $15.18 (+23.6%)  held 2.7h
last trades:
  SOLC         $12.50 -> $9.91 (-20.7%)  stop  1.1h
  2027         $12.44 -> $9.28 (-25.4%)  stop  4.5h
  $LEANBOY     $12.36 -> $9.45 (-23.5%)  stop  0.5h
signals skipped by the sizer/risk rules: already_traded_token 10

================================================================
PAPER BOOK G: CoreSight Tier 1/5 clean (wide -25% stop, +50% trail)
  pricing: - | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
signals skipped by the sizer/risk rules: cs_g:tier_2_excluded 3, cs_g:tier_3_excluded 1

================================================================
PAPER BOOK H: Mature survivor rotation (age >= 24h, liq >= $100k, fixed TP +35%)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $517.29 (+3.5%) | cash $383.26 | open 5 | max drawdown -1.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 5 | win 2/5 (40%) | avg net +7.3% | realized $+9.00 | expectancy $+1.80/trade
exits: stop 3, tp 2
  (n=5 < 100: noise, not evidence)
open:
  TROLL        cost $25.00  now $26.30 (+5.2%)  held 18.5h
  STONK        cost $24.88  now $25.46 (+2.3%)  held 17.9h
  CLAUDIA      cost $25.23  now $24.89 (-1.4%)  held 12.5h
  Punch        cost $25.04  now $25.08 (+0.2%)  held 10.9h
  AgenC        cost $25.59  now $32.31 (+26.2%)  held 0.7h
last trades:
  SOLC         $25.00 -> $36.24 (+45.0%)  tp  0.8h
  Max          $25.00 -> $21.16 (-15.4%)  stop  0.9h
  AINN         $25.25 -> $21.16 (-16.2%)  stop  0.8h
  three        $25.35 -> $21.35 (-15.8%)  stop  9.2h
  KINS         $24.95 -> $34.64 (+38.8%)  tp  1.8h
signals skipped by the sizer/risk rules: already_traded_token 165, max_open_positions 15

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $490.31 (-1.9%) | cash $359.36 | open 5 | max drawdown -6.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 3 | win 0/3 (0%) | avg net -23.0% | realized $-17.06 | expectancy $-5.69/trade
exits: stop 3
  (n=3 < 100: noise, not evidence)
open:
  SOLC         cost $25.00  now $25.48 (+1.9%)  held 18.2h
  STONK        cost $25.12  now $25.73 (+2.4%)  held 17.7h
  Max          cost $24.93  now $24.61 (-1.3%)  held 15.4h
  FCR          cost $24.19  now $24.40 (+0.9%)  held 2.0h
  AgenC        cost $24.34  now $30.72 (+26.2%)  held 0.7h
last trades:
  AINN         $24.93 -> $19.18 (-23.0%)  stop  9.5h
  three        $24.99 -> $19.73 (-21.1%)  stop  9.0h
  KINS         $24.43 -> $18.38 (-24.8%)  stop  1.2h
signals skipped by the sizer/risk rules: already_traded_token 82, max_open_positions 22

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $485.87 (-2.8%) | cash $367.08 | open 5 | max drawdown -5.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 0/1 (0%) | avg net -30.4% | realized $-7.70 | expectancy $-7.70/trade
exits: stop 1
  (n=1 < 100: noise, not evidence)
open:
  SOLC         cost $25.00  now $26.99 (+8.0%)  held 18.5h
  Max          cost $25.00  now $22.19 (-11.2%)  held 18.5h
  three        cost $25.15  now $23.39 (-7.0%)  held 16.0h
  CLAUDIA      cost $25.29  now $24.95 (-1.4%)  held 12.5h
  PINO         cost $24.78  now $21.27 (-14.2%)  held 10.5h
last trades:
  AINN         $25.33 -> $17.63 (-30.4%)  stop  1.2h
signals skipped by the sizer/risk rules: already_traded_token 147, max_open_positions 30

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $492.28 (-1.5%) | cash $421.13 | open 3 | max drawdown -3.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 3 | win 1/3 (33%) | avg net -7.1% | realized $-5.41 | expectancy $-1.80/trade
exits: stop 2, trail 1
  (n=3 < 100: noise, not evidence)
open:
  AgenC        cost $24.50  now $27.31 (+11.5%)  held 12.4h
  PINO         cost $24.54  now $23.84 (-2.9%)  held 12.4h
  Max          cost $24.42  now $19.99 (-18.1%)  held 11.5h
last trades:
  AINN         $25.00 -> $19.08 (-23.7%)  stop  0.8h
  Snape        $24.70 -> $19.73 (-20.1%)  stop  1.3h
  KINS         $24.45 -> $29.94 (+22.5%)  trail  5.7h

================================================================
PAPER BOOK L: EU/US velocity breakout (08-22 UTC, BE+trail)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $491.50 (-1.7%) | cash $491.50 | open 0 | max drawdown -1.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 2 | win 0/2 (0%) | avg net -17.1% | realized $-8.50 | expectancy $-4.25/trade
exits: stop 2
  (n=2 < 100: noise, not evidence)
last trades:
  SOLC         $25.00 -> $20.97 (-16.1%)  stop  0.5h
  SAM          $24.80 -> $20.33 (-18.0%)  stop  0.5h
signals skipped by the sizer/risk rules: already_traded_token 6

================================================================
HYPERLIQUID PERPS BOOK M: Hyperliquid Funding Carry (5L/5S dollar-neutral, 48h rebal)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $499.74 (-0.1%) | cash $499.70 | open 10 | funding $+1.20 | max drawdown -3.2%
ledger reconciles: YES
open:
  LONG  MINA       $50.00  entry 0.041988 -> 0.040529 (-1.14, fnd +0.601)
  LONG  BANANA     $50.00  entry 4.2221 -> 4.7919 (+7.23, fnd +0.480)
  LONG  TAO        $50.00  entry 156.86 -> 154.31 (-0.81, fnd +0.000)
  LONG  CC         $50.00  entry 0.097939 -> 0.10284 (+2.52, fnd +0.021)
  LONG  WLD        $50.00  entry 0.22677 -> 0.23645 (+2.18, fnd +0.050)
  SHORT LTC        $50.00  entry 39.967 -> 39.943 (+0.04, fnd +0.012)
  SHORT MON        $50.00  entry 0.008422 -> 0.009178 (-4.48, fnd +0.005)
  SHORT NEAR       $50.00  entry 2.5275 -> 2.7119 (-3.64, fnd +0.012)
  SHORT VVV        $50.00  entry 34.51 -> 35.376 (-1.24, fnd +0.011)
  SHORT USELESS    $50.00  entry 0.10121 -> 0.1025 (-0.63, fnd +0.012)

================================================================
HYPERLIQUID PERPS BOOK N: Hyperliquid Regime Z-Score (short +2.5s; long -2.8s if BTC>EMA168)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $528.13 (+5.6%) | cash $512.65 | open 4 | funding $+0.02 | max drawdown -1.3%
ledger reconciles: YES
closed 1 | win 1/1 (100%) | avg net +12.89% | realized $+12.89
  (n=1 < 100: forward verification in progress)
open:
  LONG  ONDO       $100.00  entry 0.1331 -> 0.13866 (+4.25, fnd +0.068)
  LONG  USELESS    $100.00  entry 0.10121 -> 0.1025 (+1.25, fnd -0.023)
  LONG  MON        $100.00  entry 0.008422 -> 0.009178 (+8.97, fnd -0.009)
  SHORT POPCAT     $104.85  entry 0.029777 -> 0.029491 (+1.01, fnd +0.002)
last trades:
  [L] FARTCOIN   +12.89 (+12.9%)  tp

CORESIGHT ARCHIVE (493 calls archived, 493 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             493   493     1.45x    33%     9%
tier 1                   117   117     1.35x    32%     9%
tier 2                   282   282     1.47x    32%     8%
tier 3                    57    57     1.34x    32%    14%
tier 5                    37    37     1.68x    43%     8%
bundler 0%               121   121     1.38x    32%     9%
bundler >0-20%            91    91     1.40x    29%     3%
bundler >20%             281   281     1.47x    34%    11%
smart money 0            223   223     1.43x    30%     9%
smart money 1-4          173   173     1.43x    37%    10%
smart money 5+            97    97     1.56x    32%     8%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
