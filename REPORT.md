# TrenchLab report

Updated: 2027-01-01 13:12 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           6206
passed SCOUT         7
  killed by SCORE    1
  killed by AUDIT    4
FINAL PASS           2

top kill reasons at first sighting (a pool can have several):
  too_young                     5973
  few_unique_buyers             5914
  liquidity_low                 5643
  volume_below_liquidity        4599
  wash_churn                    2097
  sells_dominate                1904
  overheated                     559
  missing                        230
  too_old                        169
  lp_not_locked                    1

OUTCOMES (median price change from first sighting / first pass; 295 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    2   +10.6%   -11.1%    -1.7%      -       0%
SCOUT PASS, killed later      5    +9.1%   +15.4%   -72.5%      -      40%
KILLED (tracked)            739    +0.0%    -0.1%    -2.3%      -      23%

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
<15%       25     +2.0%     -2.9%       -      24%
30%+        1     +0.0%     +0.0%       -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none       60     +0.3%     +0.0%       -      17%
<20%       59     +0.0%     +0.0%       -      17%
20%+        2       -         -         -       0%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      121     +0.0%     +0.0%       -      17%
tokens analysed: 69 | helius credits today: 3328/25000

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
equity                       $489.15       $489.13       $500.00       $488.18       $508.55       $495.77       $500.00       $518.80       $494.17       $487.35       $492.73       $490.54
return                         -2.2%         -2.2%         +0.0%         -2.4%         +1.7%         -0.8%         +0.0%         +3.8%         -1.2%         -2.5%         -1.5%         -1.9%
closed trades                      2             3             0             2             1             3             0             5             3             1             4             2
win rate                          0%            0%             -           50%          100%            0%             -           40%            0%            0%           25%            0%
avg net / trade               -21.8%        -14.6%             -        -23.0%        +34.2%        -23.2%             -         +7.3%        -23.0%        -30.4%        -10.4%        -17.1%
expectancy $/trade            $-5.42        $-3.62             -        $-5.91        $+8.55        $-2.88             -        $+1.80        $-5.69        $-7.70        $-2.58        $-4.25
max drawdown                   -3.4%         -2.2%          0.0%         -4.7%         -0.9%         -2.3%          0.0%         -1.7%         -6.5%         -5.2%         -3.3%         -1.9%
open now                           0             0             0             0             0             2             0             5             5             5             3             1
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
equity $495.77 (-0.8%) | cash $466.60 | open 2 | max drawdown -2.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 3 | win 0/3 (0%) | avg net -23.2% | realized $-8.65 | expectancy $-2.88/trade
exits: stop 3
  (n=3 < 100: noise, not evidence)
open:
  SAM          cost $12.28  now $17.23 (+40.3%)  held 3.2h
  FARTYBIRD    cost $12.47  now $11.95 (-4.2%)  held 0.2h
last trades:
  SOLC         $12.50 -> $9.91 (-20.7%)  stop  1.1h
  2027         $12.44 -> $9.28 (-25.4%)  stop  4.5h
  $LEANBOY     $12.36 -> $9.45 (-23.5%)  stop  0.5h
signals skipped by the sizer/risk rules: already_traded_token 14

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
equity $518.80 (+3.8%) | cash $383.26 | open 5 | max drawdown -1.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 5 | win 2/5 (40%) | avg net +7.3% | realized $+9.00 | expectancy $+1.80/trade
exits: stop 3, tp 2
  (n=5 < 100: noise, not evidence)
open:
  TROLL        cost $25.00  now $26.29 (+5.2%)  held 19.0h
  STONK        cost $24.88  now $25.46 (+2.3%)  held 18.4h
  CLAUDIA      cost $25.23  now $24.99 (-1.0%)  held 13.0h
  Punch        cost $25.04  now $25.02 (-0.1%)  held 11.4h
  AgenC        cost $25.59  now $33.79 (+32.0%)  held 1.2h
last trades:
  SOLC         $25.00 -> $36.24 (+45.0%)  tp  0.8h
  Max          $25.00 -> $21.16 (-15.4%)  stop  0.9h
  AINN         $25.25 -> $21.16 (-16.2%)  stop  0.8h
  three        $25.35 -> $21.35 (-15.8%)  stop  9.2h
  KINS         $24.95 -> $34.64 (+38.8%)  tp  1.8h
signals skipped by the sizer/risk rules: already_traded_token 169, max_open_positions 15

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $494.17 (-1.2%) | cash $359.36 | open 5 | max drawdown -6.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 3 | win 0/3 (0%) | avg net -23.0% | realized $-17.06 | expectancy $-5.69/trade
exits: stop 3
  (n=3 < 100: noise, not evidence)
open:
  SOLC         cost $25.00  now $28.18 (+12.7%)  held 18.7h
  STONK        cost $25.12  now $25.87 (+3.0%)  held 18.2h
  Max          cost $24.93  now $23.98 (-3.8%)  held 15.9h
  FCR          cost $24.19  now $24.65 (+1.9%)  held 2.5h
  AgenC        cost $24.34  now $32.13 (+32.0%)  held 1.2h
last trades:
  AINN         $24.93 -> $19.18 (-23.0%)  stop  9.5h
  three        $24.99 -> $19.73 (-21.1%)  stop  9.0h
  KINS         $24.43 -> $18.38 (-24.8%)  stop  1.2h
signals skipped by the sizer/risk rules: already_traded_token 82, max_open_positions 22

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $487.35 (-2.5%) | cash $367.08 | open 5 | max drawdown -5.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 0/1 (0%) | avg net -30.4% | realized $-7.70 | expectancy $-7.70/trade
exits: stop 1
  (n=1 < 100: noise, not evidence)
open:
  SOLC         cost $25.00  now $29.84 (+19.4%)  held 19.0h
  Max          cost $25.00  now $21.62 (-13.5%)  held 19.0h
  three        cost $25.15  now $22.75 (-9.5%)  held 16.5h
  CLAUDIA      cost $25.29  now $25.05 (-1.0%)  held 13.0h
  PINO         cost $24.78  now $21.01 (-15.2%)  held 11.0h
last trades:
  AINN         $25.33 -> $17.63 (-30.4%)  stop  1.2h
signals skipped by the sizer/risk rules: already_traded_token 149, max_open_positions 32

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $492.73 (-1.5%) | cash $416.08 | open 3 | max drawdown -3.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 4 | win 1/4 (25%) | avg net -10.4% | realized $-10.34 | expectancy $-2.58/trade
exits: stop 3, trail 1
  (n=4 < 100: noise, not evidence)
open:
  AgenC        cost $24.50  now $28.57 (+16.6%)  held 12.9h
  PINO         cost $24.54  now $23.54 (-4.1%)  held 12.9h
  SOLC         cost $24.54  now $24.54 (+0.0%)  held 0.0h
last trades:
  AINN         $25.00 -> $19.08 (-23.7%)  stop  0.8h
  Snape        $24.70 -> $19.73 (-20.1%)  stop  1.3h
  KINS         $24.45 -> $29.94 (+22.5%)  trail  5.7h
  Max          $24.42 -> $19.49 (-20.2%)  stop  11.7h

================================================================
PAPER BOOK L: EU/US velocity breakout (08-22 UTC, BE+trail)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $490.54 (-1.9%) | cash $466.93 | open 1 | max drawdown -1.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 2 | win 0/2 (0%) | avg net -17.1% | realized $-8.50 | expectancy $-4.25/trade
exits: stop 2
  (n=2 < 100: noise, not evidence)
open:
  FARTYBIRD    cost $24.57  now $23.61 (-3.9%)  held 0.2h
last trades:
  SOLC         $25.00 -> $20.97 (-16.1%)  stop  0.5h
  SAM          $24.80 -> $20.33 (-18.0%)  stop  0.5h
signals skipped by the sizer/risk rules: already_traded_token 10

================================================================
HYPERLIQUID PERPS BOOK M: Hyperliquid Funding Carry (5L/5S dollar-neutral, 48h rebal)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $498.78 (-0.2%) | cash $499.70 | open 10 | funding $+1.22 | max drawdown -3.3%
ledger reconciles: YES
open:
  LONG  MINA       $50.00  entry 0.041988 -> 0.040859 (-0.74, fnd +0.609)
  LONG  BANANA     $50.00  entry 4.2221 -> 4.8015 (+7.35, fnd +0.492)
  LONG  TAO        $50.00  entry 156.86 -> 154.78 (-0.66, fnd -0.000)
  LONG  CC         $50.00  entry 0.097939 -> 0.1017 (+1.94, fnd +0.021)
  LONG  WLD        $50.00  entry 0.22677 -> 0.23646 (+2.19, fnd +0.050)
  SHORT LTC        $50.00  entry 39.967 -> 40.042 (-0.08, fnd +0.012)
  SHORT MON        $50.00  entry 0.008422 -> 0.009118 (-4.13, fnd +0.005)
  SHORT NEAR       $50.00  entry 2.5275 -> 2.7115 (-3.63, fnd +0.012)
  SHORT VVV        $50.00  entry 34.51 -> 35.774 (-1.82, fnd +0.012)
  SHORT USELESS    $50.00  entry 0.10121 -> 0.10395 (-1.34, fnd +0.012)

================================================================
HYPERLIQUID PERPS BOOK N: Hyperliquid Regime Z-Score (short +2.5s; long -2.8s if BTC>EMA168)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $521.46 (+4.3%) | cash $512.65 | open 4 | funding $+0.02 | max drawdown -1.3%
ledger reconciles: YES
closed 1 | win 1/1 (100%) | avg net +12.89% | realized $+12.89
  (n=1 < 100: forward verification in progress)
open:
  LONG  ONDO       $100.00  entry 0.1331 -> 0.13946 (+4.85, fnd +0.068)
  LONG  USELESS    $100.00  entry 0.10121 -> 0.10395 (+2.68, fnd -0.024)
  LONG  MON        $100.00  entry 0.008422 -> 0.009118 (+8.25, fnd -0.010)
  SHORT POPCAT     $104.85  entry 0.029777 -> 0.031759 (-6.97, fnd +0.007)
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
