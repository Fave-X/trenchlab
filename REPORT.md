# TrenchLab report

Updated: 2026-12-30 01:02 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           103896
passed SCOUT         241
  killed by SCORE    29
  killed by AUDIT    108
FINAL PASS           104

top kill reasons at first sighting (a pool can have several):
  too_young                   102302
  few_unique_buyers            98972
  liquidity_low                96437
  volume_below_liquidity       77799
  sells_dominate               30347
  wash_churn                   29884
  overheated                   10965
  missing                       3634
  too_old                        945
  coresight_call                  86

OUTCOMES (median price change from first sighting / first pass; 6585 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                  104    -3.1%    -9.4%   -40.0%   -88.1%    57%
SCOUT PASS, killed later    137   +12.1%   +24.3%    -0.4%   -20.6%    56%
KILLED (tracked)          11593    +1.7%    -0.4%   -63.3%    -1.2%    27%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     328     +0.0%    -39.2%    15%
coresight_call                 85    -16.5%   +478.4%     5%
wash_churn                     79     +0.0%       -      18%
overheated                     28    -33.7%       -      36%
liquidity_low                  24     +0.0%    -48.1%    29%
too_old                        23     -1.1%     +2.8%     4%
volume_below_liquidity          9    +11.0%    -17.1%    56%
sells_dominate                  5    +19.1%       -      40%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+       120    -50.8%    -99.5%    63%
70-79      89    -20.5%    -78.9%    53%
60-69      22     -4.8%    -55.8%    41%
<60        10    -12.0%    -53.6%    40%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none     1062     +1.3%     -5.8%    -76.2%    32%
<15%      549     +5.0%     +0.7%     -4.0%    16%
15-30%      9     -0.5%     -0.5%    +11.5%    33%
30%+       19     +7.5%     -0.4%     -0.2%     5%
bundled     n   +1h med   +4h med  +24h med   rug%
none      902     +0.9%     -3.9%    -46.9%    34%
<20%      652     +2.4%     -0.2%    -88.1%    19%
20%+       85    +34.7%     +6.2%       -       8%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%     1630     +2.0%     -1.6%    -53.6%    27%
20-40%      4    +42.3%   +146.3%    -99.5%    50%
40%+        5     +0.0%     +0.0%    +86.1%    20%
tokens analysed: 1247 | helius credits today: 377/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%  103    26%     -7.0%   -13.1%   -99.7%
   -6%     20%  103    26%     -7.3%   -13.9%   -99.7%
   -6%     30%  103    23%     -8.2%   -14.4%   -99.7%
  -10%     12%  103    28%     -6.1%   -14.8%   -99.7%
  -10%     20%  103    29%     -6.7%   -16.4%   -99.7%
  -10%     30%  103    25%     -8.3%   -17.6%   -99.7%
  -15%     12%  103    30%     -6.9%   -18.5%   -99.7%
  -15%     20%  103    32%     -8.3%   -19.6%   -99.7%
  -15%     30%  103    27%    -11.5%   -21.3%   -99.8%
  -25%     12%  103    32%     -9.0%   -11.3%   -99.7%
  -25%     20%  103    35%    -12.3%   -28.3%   -99.8%
  -25%     30%  103    30%    -17.2%   -29.4%   -99.8%
  best so far: stop -10%, trail from +12% -> avg -6.1% per trade over n=103

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J             K             L
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-18 14:50   12-18 14:50   12-20 09:30   12-20 09:30   12-20 09:40   12-22 13:00   12-22 13:00
equity                       $374.47       $358.08       $500.00       $307.74       $407.39       $329.15       $485.67       $408.31       $361.69       $446.49       $448.69       $258.67
return                        -25.1%        -28.4%         +0.0%        -38.5%        -18.5%        -34.2%         -2.9%        -18.3%        -27.7%        -10.7%        -10.3%        -48.3%
closed trades                     70            51             0            61            14           131             5            40            45            28            23            58
win rate                         23%           24%             -           20%            0%           28%           20%           20%           29%           18%           30%           26%
avg net / trade                -7.6%        -12.9%             -        -15.5%        -28.9%        -12.1%        -28.9%         -9.7%        -14.2%         -7.1%         -9.1%        -21.8%
expectancy $/trade            $-1.79        $-2.80             -        $-3.15        $-6.62        $-1.30        $-2.87        $-2.22        $-3.14        $-1.74        $-2.20        $-4.16
max drawdown                  -34.9%        -33.7%          0.0%        -40.6%        -19.6%        -36.5%         -4.2%        -18.6%        -31.1%        -11.0%        -12.5%        -49.2%
open now                           1             1             0             0             0             2             0             2             2             3             1             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $374.47 (-25.1%) | cash $355.48 | open 1 | max drawdown -34.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 70 | win 16/70 (23%) | avg net -7.6% | realized $-125.39 | expectancy $-1.79/trade
exits: stop 52, trail 18
  (n=70 < 100: noise, not evidence)
open:
  QZEC         cost $19.13  now $18.99 (-0.8%)  held 0.5h
last trades:
  WAR          $20.97 -> $2.90 (-86.2%)  stop  0.2h
  ASC          $20.90 -> $18.59 (-11.0%)  stop  1.2h
  CI           $19.88 -> $16.71 (-15.9%)  stop  0.5h
  NIFE         $19.72 -> $16.83 (-14.7%)  stop  0.1h
  warcoin      $19.72 -> $17.14 (-13.1%)  stop  0.1h
  SI           $19.45 -> $16.14 (-17.0%)  stop  0.5h
  FIDEL        $19.28 -> $16.08 (-16.6%)  stop  0.3h
  Max          $19.13 -> $11.24 (-41.2%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 458, daily_loss_limit 205, cooldown_after_loss 14, max_open_positions 4

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $358.08 (-28.4%) | cash $339.10 | open 1 | max drawdown -33.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 51 | win 12/51 (24%) | avg net -12.9% | realized $-143.05 | expectancy $-2.80/trade
exits: stop 37, trail 14
  (n=51 < 100: noise, not evidence)
open:
  Max          cost $17.85  now $18.98 (+6.3%)  held 0.4h
last trades:
  NIFE         $18.81 -> $16.50 (-12.3%)  stop  0.2h
  warcoin      $18.70 -> $20.22 (+8.2%)  trail  0.8h
  SUCHIR       $18.77 -> $15.34 (-18.2%)  stop  0.2h
  FIDEL        $18.60 -> $12.00 (-35.5%)  stop  0.2h
  SI           $18.27 -> $18.23 (-0.2%)  trail  1.0h
  Anthropig    $18.27 -> $11.27 (-38.3%)  stop  0.3h
  QUANT        $18.27 -> $20.33 (+11.3%)  trail  1.2h
  2028         $18.02 -> $14.52 (-19.4%)  stop  0.2h
signals skipped by the sizer/risk rules: setup_rejected:lp_not_locked 144, setup_rejected:few_buyers_now 105, daily_loss_limit 63, setup_rejected:dumping_now 57, setup_rejected:sellers_dominate_now 51, setup_rejected:top10_concentrated 36, setup_rejected:volume_dried_up 12, setup_rejected:b_fresh 10, setup_rejected:rc_danger:Symbol Mismatch 5, setup_rejected:b_bundled 4, cooldown_after_loss 4, setup_rejected:rc_danger:Creator history of rugged tokens 2, setup_rejected:unknown:lp_lock 1, setup_rejected:rc_danger:Top 10 holders high ownership 1, already_traded_token 1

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
equity $307.74 (-38.5%) | cash $307.74 | open 0 | max drawdown -40.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 61 | win 12/61 (20%) | avg net -15.5% | realized $-192.26 | expectancy $-3.15/trade
exits: stop 46, trail 14, time 1
  (n=61 < 100: noise, not evidence)
last trades:
  CRM          $16.35 -> $13.57 (-17.0%)  stop  0.3h
  CC           $16.21 -> $12.55 (-22.6%)  stop  0.5h
  TOMMY        $16.03 -> $13.52 (-15.7%)  stop  0.5h
  Hedwig       $15.90 -> $13.18 (-17.1%)  stop  0.3h
  QPUMP        $15.76 -> $13.35 (-15.3%)  stop  2.3h
  ZECC         $15.64 -> $13.16 (-15.9%)  stop  1.5h
  ORC          $15.52 -> $17.89 (+15.2%)  trail  0.3h
  GEN          $15.64 -> $10.61 (-32.1%)  stop  0.2h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 75

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $407.39 (-18.5%) | cash $407.39 | open 0 | max drawdown -19.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 14 | win 0/14 (0%) | avg net -28.9% | realized $-92.61 | expectancy $-6.62/trade
exits: stop 13, trail 1
  (n=14 < 100: noise, not evidence)
last trades:
  MIRIN        $22.51 -> $18.55 (-17.6%)  stop  0.3h
  MIMIC        $22.31 -> $15.82 (-29.1%)  stop  0.2h
  FIESTA       $21.98 -> $14.45 (-34.3%)  stop  0.2h
  call         $21.61 -> $14.23 (-34.2%)  stop  0.3h
  JELLYT       $21.24 -> $15.31 (-27.9%)  stop  0.2h
  CC           $20.94 -> $16.22 (-22.6%)  stop  0.5h
  TOMMY        $20.71 -> $17.46 (-15.7%)  stop  0.5h
  Hedwig       $20.54 -> $17.04 (-17.0%)  stop  0.3h
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 107, cs_e:bundler_high 10, cs_e:top10_high 2, cs_e:unknown:lp_lock 1, cs_e:top10_concentrated 1, cs_e:lp_not_locked 1

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $329.15 (-34.2%) | cash $312.93 | open 2 | max drawdown -36.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 131 | win 37/131 (28%) | avg net -12.1% | realized $-170.59 | expectancy $-1.30/trade
exits: stop 92, trail 38, time 1
open:
  QZEC         cost $8.24  now $7.99 (-3.1%)  held 0.2h
  Claudinator  cost $8.24  now $8.24 (+0.0%)  held 0.0h
last trades:
  SI           $9.06 -> $6.82 (-24.7%)  stop  1.3h
  USFF         $9.01 -> $0.00 (-100.0%)  stop  0.3h
  UGR          $9.01 -> $0.00 (-100.0%)  stop  0.3h
  WLCCC        $9.02 -> $0.52 (-94.2%)  stop  5.5h
  Max          $8.37 -> $4.49 (-46.3%)  stop  0.2h
  FIDEL        $9.00 -> $5.98 (-33.6%)  stop  7.9h
  Max          $8.16 -> $8.50 (+4.1%)  trail  0.5h
  2027         $8.16 -> $10.67 (+30.8%)  trail  2.2h
signals skipped by the sizer/risk rules: already_traded_token 1393, cooldown_after_loss 39, max_open_positions 1

================================================================
PAPER BOOK G: CoreSight Tier 1/5 clean (wide -25% stop, +50% trail)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $485.67 (-2.9%) | cash $485.67 | open 0 | max drawdown -4.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 5 | win 1/5 (20%) | avg net -28.9% | realized $-14.33 | expectancy $-2.87/trade
exits: stop 4, trail 1
  (n=5 < 100: noise, not evidence)
last trades:
  MIRIN        $10.00 -> $4.22 (-57.8%)  stop  2.3h
  FIESTA       $9.88 -> $6.47 (-34.6%)  stop  0.2h
  call         $9.82 -> $6.43 (-34.5%)  stop  0.3h
  JELLYT       $9.75 -> $6.99 (-28.3%)  stop  0.2h
  Hedwig       $9.69 -> $10.70 (+10.5%)  trail  3.0h
signals skipped by the sizer/risk rules: cs_g:tier_2_excluded 55, cs_g:liquidity_too_low 28, cs_g:tier_3_excluded 8

================================================================
PAPER BOOK H: Mature survivor rotation (age >= 24h, liq >= $100k, fixed TP +35%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $408.31 (-18.3%) | cash $370.19 | open 2 | max drawdown -18.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 40 | win 8/40 (20%) | avg net -9.7% | realized $-88.75 | expectancy $-2.22/trade
exits: stop 22, time 13, tp 5
  (n=40 < 100: noise, not evidence)
open:
  Buttcoin     cost $20.56  now $19.37 (-5.8%)  held 11.0h
  Max          cost $20.50  now $18.75 (-8.5%)  held 0.7h
last trades:
  FCR          $23.02 -> $0.00 (-100.0%)  stop  1.5h
  OpiumBird    $21.74 -> $17.33 (-20.3%)  stop  10.0h
  LOOKSMAX     $21.82 -> $17.64 (-19.1%)  stop  0.2h
  UGR          $23.59 -> $31.90 (+35.2%)  tp  19.0h
  MEOWZILLA    $21.58 -> $17.68 (-18.1%)  stop  2.7h
  2027         $21.37 -> $17.75 (-16.9%)  stop  0.2h
  DOF          $21.39 -> $8.61 (-59.8%)  stop  2.0h
  PAID         $22.03 -> $19.98 (-9.3%)  time  36.0h
signals skipped by the sizer/risk rules: already_traded_token 2157, max_open_positions 20

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $361.69 (-27.7%) | cash $321.55 | open 2 | max drawdown -31.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 45 | win 13/45 (29%) | avg net -14.2% | realized $-141.08 | expectancy $-3.14/trade
exits: stop 23, time 14, tp 8
  (n=45 < 100: noise, not evidence)
open:
  LMAO!        cost $18.55  now $17.68 (-4.7%)  held 23.7h
  UGR          cost $18.82  now $22.45 (+19.3%)  held 17.5h
last trades:
  Punch        $17.79 -> $13.82 (-22.3%)  stop  1.3h
  MEOWZILLA    $17.58 -> $25.34 (+44.1%)  tp  1.8h
  DOF          $17.96 -> $28.13 (+56.6%)  tp  2.3h
  PAID         $18.07 -> $15.69 (-13.2%)  time  24.2h
  2027         $18.49 -> $26.18 (+41.6%)  tp  2.2h
  USFF         $18.84 -> $0.00 (-100.0%)  stop  1.7h
  USOV         $17.94 -> $23.10 (+28.8%)  time  24.2h
  QI           $18.52 -> $14.68 (-20.7%)  stop  15.7h
signals skipped by the sizer/risk rules: already_traded_token 1467, max_open_positions 48

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-20 09:40 UTC
================================================================
equity $446.49 (-10.7%) | cash $383.15 | open 3 | max drawdown -11.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 28 | win 5/28 (18%) | avg net -7.1% | realized $-48.79 | expectancy $-1.74/trade
exits: stop 18, time 6, tp 4
  (n=28 < 100: noise, not evidence)
open:
  WOJAK        cost $23.20  now $20.92 (-9.8%)  held 27.2h
  TripleT      cost $22.46  now $21.92 (-2.4%)  held 6.5h
  Max          cost $22.40  now $20.50 (-8.5%)  held 0.7h
last trades:
  Buttcoin     $24.25 -> $22.07 (-9.0%)  time  36.0h
  $1           $24.57 -> $19.40 (-21.0%)  stop  2.5h
  PRECIOUS     $24.17 -> $13.27 (-45.1%)  stop  0.2h
  Pilly        $24.31 -> $19.24 (-20.9%)  stop  10.0h
  OpiumBird    $23.51 -> $18.75 (-20.3%)  stop  10.0h
  MEOWZILLA    $23.27 -> $18.52 (-20.4%)  stop  6.7h
  2027         $22.97 -> $18.06 (-21.4%)  stop  3.0h
  Punch        $22.78 -> $18.21 (-20.1%)  stop  4.8h
signals skipped by the sizer/risk rules: already_traded_token 1661, max_open_positions 9

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $448.69 (-10.3%) | cash $427.29 | open 1 | max drawdown -12.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 23 | win 7/23 (30%) | avg net -9.1% | realized $-50.63 | expectancy $-2.20/trade
exits: stop 14, time 5, trail 3, breakeven 1
  (n=23 < 100: noise, not evidence)
open:
  AgenC        cost $22.08  now $21.40 (-3.1%)  held 10.4h
last trades:
  fone         $24.38 -> $22.70 (-6.9%)  time  36.2h
  $1           $23.22 -> $18.57 (-20.0%)  stop  7.3h
  OpiumBird    $23.06 -> $29.75 (+29.0%)  trail  18.4h
  Punch        $23.32 -> $18.29 (-21.6%)  stop  34.3h
  UGR          $23.32 -> $4.33 (-81.5%)  stop  14.8h
  MEOWZILLA    $22.36 -> $17.63 (-21.1%)  stop  2.7h
  TROLL        $23.40 -> $25.82 (+10.3%)  time  36.2h
  2027         $22.11 -> $29.35 (+32.7%)  trail  3.0h
signals skipped by the sizer/risk rules: max_open_positions 5

================================================================
PAPER BOOK L: EU/US velocity breakout (08-22 UTC, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $258.67 (-48.3%) | cash $258.67 | open 0 | max drawdown -49.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 58 | win 15/58 (26%) | avg net -21.8% | realized $-241.33 | expectancy $-4.16/trade
exits: stop 41, trail 15, breakeven 2
  (n=58 < 100: noise, not evidence)
last trades:
  cubano       $15.90 -> $0.63 (-96.0%)  stop  0.2h
  NIFE         $15.14 -> $22.70 (+49.9%)  trail  0.8h
  MEOWZILLA    $15.52 -> $8.62 (-44.4%)  stop  0.3h
  SI           $15.52 -> $16.20 (+4.4%)  trail  1.5h
  USFF         $15.24 -> $0.00 (-100.0%)  stop  0.3h
  UGR          $15.24 -> $0.00 (-100.0%)  stop  0.3h
  FCR          $15.24 -> $0.00 (-100.0%)  stop  0.3h
  FIDEL        $15.35 -> $15.64 (+1.9%)  breakeven  2.2h
signals skipped by the sizer/risk rules: already_traded_token 449, daily_loss_limit 9

================================================================
HYPERLIQUID PERPS BOOK M: Hyperliquid Funding Carry (5L/5S dollar-neutral, 48h rebal)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-25 17:30 UTC
================================================================
equity $493.87 (-1.2%) | cash $494.26 | open 10 | funding $+17.27 | max drawdown -4.7%
ledger reconciles: YES
closed 13 | win 5/13 (38%) | avg net -0.83% | realized $-5.44
  (n=13 < 100: forward verification in progress)
open:
  LONG  INIT       $50.00  entry 0.24626 -> 0.19136 (+2.91, fnd +14.057)
  SHORT PUMP       $50.00  entry 0.003099 -> 0.003406 (-4.88, fnd +0.070)
  LONG  kPEPE      $49.65  entry 0.003806 -> 0.003771 (-0.38, fnd +0.076)
  LONG  ADA        $49.65  entry 0.12583 -> 0.12285 (-1.12, fnd +0.059)
  LONG  WLFI       $49.36  entry 0.006173 -> 0.006237 (+0.53, fnd +0.013)
  LONG  WLD        $49.36  entry 0.23955 -> 0.23879 (-0.12, fnd +0.033)
  SHORT ENA        $49.36  entry 0.12071 -> 0.11697 (+1.53, fnd +0.004)
  SHORT UNI        $49.36  entry 4.5682 -> 4.5516 (+0.18, fnd +0.004)
  SHORT ZRO        $49.36  entry 0.51922 -> 0.51502 (+0.40, fnd +0.005)
  SHORT VVV        $49.36  entry 36.393 -> 35.986 (+0.56, fnd +0.004)
last trades:
  [S] ENA        -1.51 (-3.0%)  rebalance
  [S] ZRO        +0.53 (+1.1%)  rebalance
  [S] ZEC        -4.26 (-8.5%)  rebalance
  [L] BIGTIME    -4.90 (-9.9%)  rebalance
  [L] ONDO       -2.53 (-5.1%)  rebalance
  [S] PONS       +3.07 (+6.2%)  rebalance
  [S] CASHCAT    +5.00 (+10.1%)  rebalance
  [S] USELESS    +5.74 (+11.6%)  rebalance

================================================================
HYPERLIQUID PERPS BOOK N: Hyperliquid Regime Z-Score (short +2.5s; long -2.8s if BTC>EMA168)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-25 17:30 UTC
================================================================
equity $525.02 (+5.0%) | cash $527.45 | open 5 | funding $-7.34 | max drawdown -5.2%
ledger reconciles: YES
closed 9 | win 7/9 (78%) | avg net +3.16% | realized $+27.77
  (n=9 < 100: forward verification in progress)
open:
  SHORT PUMP       $105.16  entry 0.00325 -> 0.003406 (-4.97, fnd +0.079)
  SHORT VVV        $106.73  entry 36.718 -> 35.986 (+2.16, fnd +0.036)
  SHORT CC         $106.80  entry 0.095098 -> 0.092764 (+2.64, fnd +0.015)
  SHORT ZEC        $106.72  entry 837.93 -> 868.33 (-3.86, fnd +0.010)
  SHORT ALGO       $105.95  entry 0.1143 -> 0.11258 (+1.60, fnd +0.004)
last trades:
  [L] INIT       +14.37 (+14.1%)  tp
  [S] USELESS    +12.43 (+12.4%)  tp
  [S] XMR        +4.14 (+4.2%)  time
  [S] TAO        +0.49 (+0.5%)  time
  [L] INIT       +13.74 (+13.0%)  tp
  [L] ZRO        -11.53 (-10.8%)  stop
  [S] CHIP       +5.14 (+5.2%)  time
  [S] BANANA     -15.20 (-14.2%)  stop

CORESIGHT ARCHIVE (905 calls archived, 905 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             905   905     1.48x    33%     7%
tier 1                   183   183     1.50x    37%     9%
tier 2                   497   497     1.47x    30%     6%
tier 3                   167   167     1.34x    35%     8%
tier 5                    58    58     1.68x    40%     9%
bundler 0%               190   190     1.50x    36%     8%
bundler >0-20%           172   172     1.46x    31%     4%
bundler >20%             543   543     1.46x    32%     8%
smart money 0            296   296     1.49x    33%     9%
smart money 1-4          300   300     1.42x    31%     6%
smart money 5+           309   309     1.52x    34%     6%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
