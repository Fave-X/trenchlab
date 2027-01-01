# TrenchLab report

Updated: 2027-01-01 18:42 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           7912
passed SCOUT         9
  killed by SCORE    1
  killed by AUDIT    5
FINAL PASS           3

top kill reasons at first sighting (a pool can have several):
  too_young                     7637
  few_unique_buyers             7565
  liquidity_low                 7165
  volume_below_liquidity        5812
  wash_churn                    2524
  sells_dominate                2433
  overheated                     691
  missing                        360
  too_old                        201
  lp_not_locked                    2

OUTCOMES (median price change from first sighting / first pass; 364 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    3    +3.4%   -21.2%   +43.0%      -       0%
SCOUT PASS, killed later      6   +10.6%   +15.4%   -72.5%   +34.0%    33%
KILLED (tracked)            897    +0.0%    -0.1%    -1.3%    -5.9%    23%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                       8    -99.0%       -      25%
wash_churn                      4   +102.6%    -24.5%    25%
too_old                         4     -1.8%    -33.7%     0%
overheated                      4+1144721.4%       -      50%
volume_below_liquidity          2    -46.1%       -      50%
liquidity_low                   1       -         -       0%
coresight_call                  1       -         -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         4    -86.2%       -      50%
70-79       4    +43.0%       -       0%
<60         1    +37.0%    +34.0%     0%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      109     +0.0%     +0.0%    -18.0%    16%
<15%       26     +2.3%     -2.5%    +58.6%    27%
15-30%      1     +0.1%     +1.3%    +10.3%     0%
30%+        1     +0.0%     +0.0%       -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none       74     +0.1%     +0.0%     -6.9%    18%
<20%       61     +0.0%     +0.0%       -      18%
20%+        2       -         -         -       0%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      137     +0.0%     +0.0%     -6.9%    18%
tokens analysed: 75 | helius credits today: 4146/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%    3     0%    -22.8%   -22.9%   -30.9%
   -6%     20%    3     0%    -22.8%   -22.9%   -30.9%
   -6%     30%    3     0%    -22.8%   -22.9%   -30.9%
  -10%     12%    3     0%    -22.8%   -22.9%   -30.9%
  -10%     20%    3     0%    -22.8%   -22.9%   -30.9%
  -10%     30%    3     0%    -22.8%   -22.9%   -30.9%
  -15%     12%    3     0%    -24.2%   -22.9%   -30.9%
  -15%     20%    3     0%    -24.2%   -22.9%   -30.9%
  -15%     30%    3     0%    -24.2%   -22.9%   -30.9%
  -25%     12%    3     0%    -35.7%   -30.9%   -46.0%
  -25%     20%    3     0%    -35.7%   -30.9%   -46.0%
  -25%     30%    3     0%    -35.7%   -30.9%   -46.0%
  best so far: stop -6%, trail from +12% -> avg -22.8% per trade over n=3
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J             K             L
started                  12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10   12-31 18:10
equity                       $483.78       $489.13       $500.00       $471.62       $508.55       $487.85       $500.00       $520.30       $490.30       $482.65       $491.69       $482.20
return                         -3.2%         -2.2%         +0.0%         -5.7%         +1.7%         -2.4%         +0.0%         +4.1%         -1.9%         -3.5%         -1.7%         -3.6%
closed trades                      3             3             0             4             1             6             0             6             4             2             5             4
win rate                          0%            0%             -           25%          100%           17%             -           50%           25%            0%           40%            0%
avg net / trade               -21.9%        -14.6%             -        -28.6%        +34.2%        -16.3%             -        +12.1%        -13.2%        -26.4%         -7.8%        -18.0%
expectancy $/trade            $-5.41        $-3.62             -        $-7.09        $+8.55        $-2.03             -        $+3.04        $-3.27        $-6.64        $-1.93        $-4.45
max drawdown                   -4.4%         -2.2%          0.0%         -5.7%         -0.9%         -2.5%          0.0%         -1.7%         -6.5%         -6.4%         -3.3%         -3.6%
open now                           0             0             0             0             0             0             0             4             4             5             3             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $483.78 (-3.2%) | cash $483.78 | open 0 | max drawdown -4.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 3 | win 0/3 (0%) | avg net -21.9% | realized $-16.22 | expectancy $-5.41/trade
exits: stop 3
  (n=3 < 100: noise, not evidence)
last trades:
  Optimi       $25.00 -> $17.48 (-30.1%)  stop  0.5h
  SF           $24.62 -> $21.29 (-13.5%)  stop  0.2h
  DIABLO       $24.46 -> $19.09 (-22.0%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 18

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
equity $471.62 (-5.7%) | cash $471.62 | open 0 | max drawdown -5.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 4 | win 1/4 (25%) | avg net -28.6% | realized $-28.38 | expectancy $-7.09/trade
exits: stop 3, trail 1
  (n=4 < 100: noise, not evidence)
last trades:
  1st          $25.00 -> $4.97 (-80.1%)  stop  0.2h
  STD          $24.00 -> $32.21 (+34.2%)  trail  1.8h
  DIABLO       $24.41 -> $14.33 (-41.3%)  stop  0.3h
  MUESLI       $23.90 -> $17.43 (-27.1%)  stop  0.2h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 3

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
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 5, cs_e:bundler_high 1

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $487.85 (-2.4%) | cash $487.85 | open 0 | max drawdown -2.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 6 | win 1/6 (17%) | avg net -16.3% | realized $-12.15 | expectancy $-2.03/trade
exits: stop 5, trail 1
  (n=6 < 100: noise, not evidence)
last trades:
  SOLC         $12.50 -> $9.91 (-20.7%)  stop  1.1h
  2027         $12.44 -> $9.28 (-25.4%)  stop  4.5h
  $LEANBOY     $12.36 -> $9.45 (-23.5%)  stop  0.5h
  FARTYBIRD    $12.47 -> $9.87 (-20.8%)  stop  0.3h
  SAM          $12.28 -> $15.57 (+26.8%)  trail  3.5h
  DIABLO       $12.30 -> $8.11 (-34.1%)  stop  0.3h
signals skipped by the sizer/risk rules: already_traded_token 30

================================================================
PAPER BOOK G: CoreSight Tier 1/5 clean (wide -25% stop, +50% trail)
  pricing: - | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
signals skipped by the sizer/risk rules: cs_g:tier_2_excluded 4, cs_g:tier_3_excluded 2, cs_g:liquidity_too_low 1

================================================================
PAPER BOOK H: Mature survivor rotation (age >= 24h, liq >= $100k, fixed TP +35%)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $520.30 (+4.1%) | cash $418.09 | open 4 | max drawdown -1.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 6 | win 3/6 (50%) | avg net +12.1% | realized $+18.24 | expectancy $+3.04/trade
exits: tp 3, stop 3
  (n=6 < 100: noise, not evidence)
open:
  TROLL        cost $25.00  now $26.32 (+5.3%)  held 24.5h
  STONK        cost $24.88  now $25.56 (+2.7%)  held 23.9h
  CLAUDIA      cost $25.23  now $24.40 (-3.3%)  held 18.5h
  Punch        cost $25.04  now $25.94 (+3.6%)  held 16.9h
last trades:
  SOLC         $25.00 -> $36.24 (+45.0%)  tp  0.8h
  Max          $25.00 -> $21.16 (-15.4%)  stop  0.9h
  AINN         $25.25 -> $21.16 (-16.2%)  stop  0.8h
  three        $25.35 -> $21.35 (-15.8%)  stop  9.2h
  KINS         $24.95 -> $34.64 (+38.8%)  tp  1.8h
  AgenC        $25.59 -> $34.83 (+36.1%)  tp  2.5h
signals skipped by the sizer/risk rules: already_traded_token 237, max_open_positions 15

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $490.30 (-1.9%) | cash $388.35 | open 4 | max drawdown -6.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 4 | win 1/4 (25%) | avg net -13.2% | realized $-13.07 | expectancy $-3.27/trade
exits: stop 3, time 1
  (n=4 < 100: noise, not evidence)
open:
  STONK        cost $25.12  now $25.67 (+2.2%)  held 23.7h
  Max          cost $24.93  now $21.22 (-14.9%)  held 21.4h
  FCR          cost $24.19  now $26.90 (+11.2%)  held 8.0h
  AgenC        cost $24.34  now $28.16 (+15.7%)  held 6.7h
last trades:
  AINN         $24.93 -> $19.18 (-23.0%)  stop  9.5h
  three        $24.99 -> $19.73 (-21.1%)  stop  9.0h
  KINS         $24.43 -> $18.38 (-24.8%)  stop  1.2h
  SOLC         $25.00 -> $28.99 (+16.0%)  time  24.2h
signals skipped by the sizer/risk rules: already_traded_token 129, max_open_positions 22

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $482.65 (-3.5%) | cash $362.20 | open 5 | max drawdown -6.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 2 | win 0/2 (0%) | avg net -26.4% | realized $-13.28 | expectancy $-6.64/trade
exits: stop 2
  (n=2 < 100: noise, not evidence)
open:
  SOLC         cost $25.00  now $30.70 (+22.8%)  held 24.5h
  three        cost $25.15  now $20.59 (-18.1%)  held 22.0h
  CLAUDIA      cost $25.29  now $24.46 (-3.3%)  held 18.5h
  PINO         cost $24.78  now $23.26 (-6.1%)  held 16.5h
  AgenC        cost $24.30  now $21.44 (-11.8%)  held 5.0h
last trades:
  AINN         $25.33 -> $17.63 (-30.4%)  stop  1.2h
  Max          $25.00 -> $19.41 (-22.3%)  stop  19.3h
signals skipped by the sizer/risk rules: already_traded_token 206, max_open_positions 39

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $491.69 (-1.7%) | cash $416.67 | open 3 | max drawdown -3.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 5 | win 2/5 (40%) | avg net -7.8% | realized $-9.66 | expectancy $-1.93/trade
exits: stop 3, trail 1, breakeven 1
  (n=5 < 100: noise, not evidence)
open:
  PINO         cost $24.54  now $26.07 (+6.2%)  held 18.4h
  SOLC         cost $24.54  now $24.63 (+0.4%)  held 5.5h
  Pilly        cost $24.59  now $24.33 (-1.1%)  held 4.9h
last trades:
  AINN         $25.00 -> $19.08 (-23.7%)  stop  0.8h
  Snape        $24.70 -> $19.73 (-20.1%)  stop  1.3h
  KINS         $24.45 -> $29.94 (+22.5%)  trail  5.7h
  Max          $24.42 -> $19.49 (-20.2%)  stop  11.7h
  AgenC        $24.50 -> $25.17 (+2.8%)  breakeven  16.4h

================================================================
PAPER BOOK L: EU/US velocity breakout (08-22 UTC, BE+trail)
  pricing: model | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $482.20 (-3.6%) | cash $482.20 | open 0 | max drawdown -3.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 4 | win 0/4 (0%) | avg net -18.0% | realized $-17.80 | expectancy $-4.45/trade
exits: stop 4
  (n=4 < 100: noise, not evidence)
last trades:
  SOLC         $25.00 -> $20.97 (-16.1%)  stop  0.5h
  SAM          $24.80 -> $20.33 (-18.0%)  stop  0.5h
  FARTYBIRD    $24.57 -> $19.51 (-20.6%)  stop  0.3h
  DIABLO       $24.32 -> $20.07 (-17.5%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 26

================================================================
HYPERLIQUID PERPS BOOK M: Hyperliquid Funding Carry (5L/5S dollar-neutral, 48h rebal)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $492.24 (-1.6%) | cash $499.70 | open 10 | funding $+1.45 | max drawdown -5.9%
ledger reconciles: YES
open:
  LONG  MINA       $50.00  entry 0.041988 -> 0.042637 (+1.45, fnd +0.677)
  LONG  BANANA     $50.00  entry 4.2221 -> 4.7833 (+7.26, fnd +0.616)
  LONG  TAO        $50.00  entry 156.86 -> 153.35 (-1.12, fnd -0.004)
  LONG  CC         $50.00  entry 0.097939 -> 0.10024 (+1.20, fnd +0.022)
  LONG  WLD        $50.00  entry 0.22677 -> 0.22885 (+0.51, fnd +0.047)
  SHORT LTC        $50.00  entry 39.967 -> 40.425 (-0.56, fnd +0.015)
  SHORT MON        $50.00  entry 0.008422 -> 0.008969 (-3.24, fnd +0.008)
  SHORT NEAR       $50.00  entry 2.5275 -> 2.6985 (-3.37, fnd +0.015)
  SHORT VVV        $50.00  entry 34.51 -> 38.893 (-6.32, fnd +0.033)
  SHORT USELESS    $50.00  entry 0.10121 -> 0.10787 (-3.27, fnd +0.018)

================================================================
HYPERLIQUID PERPS BOOK N: Hyperliquid Regime Z-Score (short +2.5s; long -2.8s if BTC>EMA168)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-31 18:10 UTC
================================================================
equity $520.69 (+4.1%) | cash $500.26 | open 5 | funding $+0.12 | max drawdown -2.4%
ledger reconciles: YES
closed 2 | win 1/2 (50%) | avg net +0.57% | realized $+0.57
  (n=2 < 100: forward verification in progress)
open:
  LONG  ONDO       $100.00  entry 0.1331 -> 0.14019 (+5.39, fnd +0.062)
  LONG  USELESS    $100.00  entry 0.10121 -> 0.10787 (+6.54, fnd -0.036)
  LONG  MON        $100.00  entry 0.008422 -> 0.008969 (+6.48, fnd -0.017)
  SHORT CASHCAT    $104.08  entry 0.051683 -> 0.050985 (+1.47, fnd +0.065)
  SHORT VVV        $104.46  entry 39.085 -> 38.893 (+0.54, fnd +0.029)
last trades:
  [L] FARTCOIN   +12.89 (+12.9%)  tp
  [S] POPCAT     -12.33 (-11.8%)  stop

CORESIGHT ARCHIVE (497 calls archived, 497 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             497   497     1.45x    33%     9%
tier 1                   117   117     1.35x    32%     9%
tier 2                   283   283     1.48x    32%     8%
tier 3                    59    59     1.32x    31%    14%
tier 5                    38    38     1.64x    42%     8%
bundler 0%               121   121     1.38x    32%     9%
bundler >0-20%            91    91     1.40x    29%     3%
bundler >20%             285   285     1.47x    34%    11%
smart money 0            224   224     1.43x    29%     9%
smart money 1-4          174   174     1.42x    37%    10%
smart money 5+            99    99     1.56x    32%     9%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
