# TrenchLab report

Updated: 2026-12-31 16:12 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           116071
passed SCOUT         264
  killed by SCORE    34
  killed by AUDIT    116
FINAL PASS           114

top kill reasons at first sighting (a pool can have several):
  too_young                   114314
  few_unique_buyers           110831
  liquidity_low               107261
  volume_below_liquidity       86624
  wash_churn                   33863
  sells_dominate               33835
  overheated                   12043
  missing                       4587
  too_old                       1044
  coresight_call                  91

OUTCOMES (median price change from first sighting / first pass; 7192 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                  114    -3.2%   -11.3%   -44.0%   -88.9%    59%
SCOUT PASS, killed later    150   +11.3%   +24.5%    -0.4%   -53.6%    57%
KILLED (tracked)          12726    +1.1%    -0.4%   -64.6%    -1.1%    27%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     332    -12.6%    -39.2%    16%
coresight_call                 89    -20.5%   +478.4%     4%
wash_churn                     82     +0.0%    -99.5%    18%
overheated                     30    -33.7%       -      37%
too_old                        25     -1.0%     +2.8%     4%
liquidity_low                  25     +0.0%    -48.1%    28%
volume_below_liquidity         12     +5.7%    -17.1%    50%
sells_dominate                  5     +2.0%       -      40%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+       132    -53.5%    -99.5%    66%
70-79      93    -21.3%    -77.5%    54%
60-69      25    -25.5%    -55.8%    40%
<60        14     +1.4%    -53.6%    36%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none     1135     +1.3%     -6.6%    -76.6%    33%
<15%      594     +4.2%     +0.7%     -1.3%    16%
15-30%      9     -0.5%     -0.5%    +11.5%    33%
30%+       19     +7.5%     -0.4%     -0.2%     5%
bundled     n   +1h med   +4h med  +24h med   rug%
none      956     +0.8%     -4.0%    -53.3%    35%
<20%      715     +2.2%     -0.0%    -88.1%    18%
20%+       86    +34.6%     +6.2%       -       8%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%     1748     +2.0%     -1.5%    -55.1%    27%
20-40%      4    +42.3%   +146.3%    -99.5%    50%
40%+        5     +0.0%     +0.0%    +86.1%    20%
tokens analysed: 1303 | helius credits today: 2969/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%  114    25%     -8.4%   -13.8%   -99.7%
   -6%     20%  114    26%     -8.5%   -14.3%   -99.7%
   -6%     30%  114    24%     -9.3%   -14.6%   -99.7%
  -10%     12%  114    27%     -7.7%   -16.1%   -99.7%
  -10%     20%  114    29%     -8.0%   -17.0%   -99.7%
  -10%     30%  114    25%     -9.5%   -17.7%   -99.7%
  -15%     12%  114    29%     -8.6%   -18.9%   -99.7%
  -15%     20%  114    32%     -9.6%   -20.3%   -99.7%
  -15%     30%  114    27%    -12.5%   -22.0%   -99.8%
  -25%     12%  114    31%    -11.2%   -15.0%   -99.9%
  -25%     20%  114    34%    -14.0%   -28.4%   -99.9%
  -25%     30%  114    30%    -18.5%   -29.5%   -99.9%
  best so far: stop -10%, trail from +12% -> avg -7.7% per trade over n=114

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J             K             L
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-18 14:50   12-18 14:50   12-20 09:30   12-20 09:30   12-20 09:40   12-22 13:00   12-22 13:00
equity                       $333.65       $350.74       $500.00       $301.31       $407.39       $297.03       $485.67       $384.39       $381.53       $462.36       $457.20       $249.81
return                        -33.3%        -29.9%         +0.0%        -39.7%        -18.5%        -40.6%         -2.9%        -23.1%        -23.7%         -7.5%         -8.6%        -50.0%
closed trades                     76            58             0            65            14           143             5            44            52            31            26            60
win rate                         22%           24%             -           20%            0%           26%           20%           18%           33%           19%           35%           25%
avg net / trade               -10.0%        -11.9%             -        -15.2%        -28.9%        -14.0%        -28.9%        -11.5%        -10.2%         -5.4%         -6.0%        -22.2%
expectancy $/trade            $-2.19        $-2.57             -        $-3.06        $-6.62        $-1.42        $-2.87        $-2.58        $-2.33        $-1.34        $-1.49        $-4.17
max drawdown                  -42.0%        -33.7%          0.0%        -41.9%        -19.6%        -42.3%         -4.2%        -23.4%        -31.1%        -11.4%        -12.5%        -50.9%
open now                           0             0             0             1             0             0             0             1             1             2             1             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $333.65 (-33.3%) | cash $333.65 | open 0 | max drawdown -42.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 76 | win 17/76 (22%) | avg net -10.0% | realized $-166.35 | expectancy $-2.19/trade
exits: stop 57, trail 19
  (n=76 < 100: noise, not evidence)
last trades:
  FIDEL        $19.28 -> $16.08 (-16.6%)  stop  0.3h
  Max          $19.13 -> $11.24 (-41.2%)  stop  0.2h
  QZEC         $19.13 -> $16.22 (-15.2%)  stop  0.7h
  2027         $18.72 -> $10.45 (-44.2%)  stop  0.3h
  MM           $18.16 -> $5.95 (-67.2%)  stop  0.2h
  RAT          $17.83 -> $14.45 (-19.0%)  stop  0.2h
  MM           $18.17 -> $21.51 (+18.4%)  trail  1.7h
  PEPE2027     $17.56 -> $0.03 (-99.8%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 471, daily_loss_limit 229, cooldown_after_loss 16, max_open_positions 4

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $350.74 (-29.9%) | cash $350.74 | open 0 | max drawdown -33.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 58 | win 14/58 (24%) | avg net -11.9% | realized $-149.26 | expectancy $-2.57/trade
exits: stop 40, trail 18
  (n=58 < 100: noise, not evidence)
last trades:
  2028         $18.02 -> $14.52 (-19.4%)  stop  0.2h
  Max          $17.85 -> $28.22 (+58.1%)  trail  4.3h
  2027         $18.56 -> $13.52 (-27.2%)  stop  0.2h
  AINN         $18.11 -> $18.20 (+0.5%)  trail  0.7h
  MAX          $18.12 -> $16.40 (-9.5%)  trail  0.7h
  SOCK         $18.03 -> $15.07 (-16.4%)  stop  0.2h
  Max          $17.88 -> $17.60 (-1.6%)  trail  0.3h
  YUTO         $17.87 -> $11.19 (-37.4%)  stop  0.5h
signals skipped by the sizer/risk rules: setup_rejected:lp_not_locked 172, setup_rejected:few_buyers_now 116, daily_loss_limit 63, setup_rejected:dumping_now 61, setup_rejected:sellers_dominate_now 51, setup_rejected:top10_concentrated 36, setup_rejected:volume_dried_up 12, setup_rejected:b_fresh 10, setup_rejected:rc_danger:Symbol Mismatch 5, setup_rejected:b_bundled 4, cooldown_after_loss 4, setup_rejected:rc_danger:Creator history of rugged tokens 2, setup_rejected:unknown:lp_lock 1, setup_rejected:rc_danger:Top 10 holders high ownership 1, already_traded_token 1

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
equity $301.31 (-39.7%) | cash $286.24 | open 1 | max drawdown -41.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 65 | win 13/65 (20%) | avg net -15.2% | realized $-198.69 | expectancy $-3.06/trade
exits: stop 48, trail 16, time 1
  (n=65 < 100: noise, not evidence)
open:
  $LEANBOY     cost $15.07  now $15.07 (+0.0%)  held 0.0h
last trades:
  QPUMP        $15.76 -> $13.35 (-15.3%)  stop  2.3h
  ZECC         $15.64 -> $13.16 (-15.9%)  stop  1.5h
  ORC          $15.52 -> $17.89 (+15.2%)  trail  0.3h
  GEN          $15.64 -> $10.61 (-32.1%)  stop  0.2h
  BURGER       $15.39 -> $16.94 (+10.1%)  trail  0.5h
  貓            $15.46 -> $10.98 (-29.0%)  stop  0.3h
  WIFYEAR      $15.24 -> $15.17 (-0.5%)  trail  0.5h
  PFN          $15.24 -> $11.81 (-22.5%)  stop  0.2h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 79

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
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 114, cs_e:bundler_high 12, cs_e:top10_high 2, cs_e:unknown:lp_lock 1, cs_e:top10_concentrated 1, cs_e:lp_not_locked 1

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $297.03 (-40.6%) | cash $297.03 | open 0 | max drawdown -42.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 143 | win 37/143 (26%) | avg net -14.0% | realized $-202.97 | expectancy $-1.42/trade
exits: stop 101, trail 40, time 2
last trades:
  AINN         $7.97 -> $5.42 (-31.9%)  stop  0.8h
  Max          $7.91 -> $6.23 (-21.2%)  stop  0.2h
  MM           $7.85 -> $5.12 (-34.7%)  stop  0.7h
  POPEMAX      $7.85 -> $5.76 (-26.6%)  stop  0.8h
  SOCKS        $7.76 -> $4.58 (-40.9%)  stop  0.2h
  AINY         $7.74 -> $6.48 (-16.2%)  trail  0.8h
  PEPE2027     $7.64 -> $0.00 (-100.0%)  stop  0.7h
  three        $7.86 -> $7.24 (-7.8%)  time  12.0h
signals skipped by the sizer/risk rules: already_traded_token 1482, cooldown_after_loss 39, max_open_positions 1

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
signals skipped by the sizer/risk rules: cs_g:tier_2_excluded 61, cs_g:liquidity_too_low 30, cs_g:tier_3_excluded 9

================================================================
PAPER BOOK H: Mature survivor rotation (age >= 24h, liq >= $100k, fixed TP +35%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $384.39 (-23.1%) | cash $367.13 | open 1 | max drawdown -23.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 44 | win 8/44 (18%) | avg net -11.5% | realized $-113.53 | expectancy $-2.58/trade
exits: stop 24, time 15, tp 5
  (n=44 < 100: noise, not evidence)
open:
  AINN         cost $19.34  now $17.26 (-10.7%)  held 11.2h
last trades:
  MEOWZILLA    $21.58 -> $17.68 (-18.1%)  stop  2.7h
  2027         $21.37 -> $17.75 (-16.9%)  stop  0.2h
  DOF          $21.39 -> $8.61 (-59.8%)  stop  2.0h
  PAID         $22.03 -> $19.98 (-9.3%)  time  36.0h
  Max          $20.50 -> $16.97 (-17.2%)  stop  1.5h
  Buttcoin     $20.56 -> $19.60 (-4.7%)  time  36.2h
  UGR          $20.44 -> $1.42 (-93.1%)  stop  24.8h
  OTC          $20.31 -> $19.04 (-6.2%)  time  36.2h
signals skipped by the sizer/risk rules: already_traded_token 2662, max_open_positions 20

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $381.53 (-23.7%) | cash $359.69 | open 1 | max drawdown -31.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 52 | win 17/52 (33%) | avg net -10.2% | realized $-121.38 | expectancy $-2.33/trade
exits: stop 24, time 18, tp 10
  (n=52 < 100: noise, not evidence)
open:
  P27          cost $18.93  now $21.84 (+15.4%)  held 7.2h
last trades:
  QI           $18.52 -> $14.68 (-20.7%)  stop  15.7h
  LMAO!        $18.55 -> $17.43 (-6.1%)  time  24.0h
  Max          $18.08 -> $28.19 (+55.9%)  tp  1.4h
  UGR          $18.82 -> $24.00 (+27.5%)  time  24.2h
  P27          $18.09 -> $25.43 (+40.6%)  tp  20.5h
  OTC          $17.97 -> $17.61 (-2.0%)  time  24.2h
  UGR          $18.59 -> $21.13 (+13.7%)  time  24.0h
  AINN         $19.12 -> $15.12 (-20.9%)  stop  2.5h
signals skipped by the sizer/risk rules: already_traded_token 1840, max_open_positions 48

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-20 09:40 UTC
================================================================
equity $462.36 (-7.5%) | cash $412.46 | open 2 | max drawdown -11.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 31 | win 6/31 (19%) | avg net -5.4% | realized $-41.66 | expectancy $-1.34/trade
exits: stop 18, time 8, tp 5
  (n=31 < 100: noise, not evidence)
open:
  three        cost $22.84  now $29.32 (+28.4%)  held 19.0h
  AINN         cost $23.04  now $20.58 (-10.7%)  held 11.2h
last trades:
  Pilly        $24.31 -> $19.24 (-20.9%)  stop  10.0h
  OpiumBird    $23.51 -> $18.75 (-20.3%)  stop  10.0h
  MEOWZILLA    $23.27 -> $18.52 (-20.4%)  stop  6.7h
  2027         $22.97 -> $18.06 (-21.4%)  stop  3.0h
  Punch        $22.78 -> $18.21 (-20.1%)  stop  4.8h
  Max          $22.40 -> $33.35 (+48.9%)  tp  2.7h
  WOJAK        $23.20 -> $21.30 (-8.2%)  time  36.0h
  TripleT      $22.46 -> $20.54 (-8.6%)  time  36.0h
signals skipped by the sizer/risk rules: already_traded_token 2113, max_open_positions 9

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $457.20 (-8.6%) | cash $437.82 | open 1 | max drawdown -12.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 26 | win 9/26 (35%) | avg net -6.0% | realized $-38.85 | expectancy $-1.49/trade
exits: stop 15, time 5, trail 5, breakeven 1
  (n=26 < 100: noise, not evidence)
open:
  OTC          cost $23.33  now $19.37 (-17.0%)  held 18.0h
last trades:
  Punch        $23.32 -> $18.29 (-21.6%)  stop  34.3h
  UGR          $23.32 -> $4.33 (-81.5%)  stop  14.8h
  MEOWZILLA    $22.36 -> $17.63 (-21.1%)  stop  2.7h
  TROLL        $23.40 -> $25.82 (+10.3%)  time  36.2h
  2027         $22.11 -> $29.35 (+32.7%)  trail  3.0h
  Max          $22.46 -> $32.66 (+45.4%)  trail  2.3h
  AgenC        $22.08 -> $29.09 (+31.7%)  trail  25.2h
  AINN         $23.22 -> $17.80 (-23.4%)  stop  1.3h
signals skipped by the sizer/risk rules: max_open_positions 5

================================================================
PAPER BOOK L: EU/US velocity breakout (08-22 UTC, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $249.81 (-50.0%) | cash $249.81 | open 0 | max drawdown -50.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 60 | win 15/60 (25%) | avg net -22.2% | realized $-250.19 | expectancy $-4.17/trade
exits: stop 43, trail 15, breakeven 2
  (n=60 < 100: noise, not evidence)
last trades:
  MEOWZILLA    $15.52 -> $8.62 (-44.4%)  stop  0.3h
  SI           $15.52 -> $16.20 (+4.4%)  trail  1.5h
  USFF         $15.24 -> $0.00 (-100.0%)  stop  0.3h
  UGR          $15.24 -> $0.00 (-100.0%)  stop  0.3h
  FCR          $15.24 -> $0.00 (-100.0%)  stop  0.3h
  FIDEL        $15.35 -> $15.64 (+1.9%)  breakeven  2.2h
  MAX          $12.93 -> $6.43 (-50.3%)  stop  0.2h
  AINN         $12.61 -> $10.24 (-18.8%)  stop  0.3h
signals skipped by the sizer/risk rules: already_traded_token 472, daily_loss_limit 9

================================================================
HYPERLIQUID PERPS BOOK M: Hyperliquid Funding Carry (5L/5S dollar-neutral, 48h rebal)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-25 17:30 UTC
================================================================
equity $482.44 (-3.5%) | cash $494.26 | open 10 | funding $+18.69 | max drawdown -6.5%
ledger reconciles: YES
closed 13 | win 5/13 (38%) | avg net -0.83% | realized $-5.44
  (n=13 < 100: forward verification in progress)
open:
  LONG  INIT       $50.00  entry 0.24626 -> 0.19811 (+5.58, fnd +15.355)
  SHORT PUMP       $50.00  entry 0.003099 -> 0.003579 (-7.65, fnd +0.095)
  LONG  kPEPE      $49.65  entry 0.003806 -> 0.003765 (-0.47, fnd +0.061)
  LONG  ADA        $49.65  entry 0.12583 -> 0.12504 (-0.26, fnd +0.047)
  LONG  WLFI       $49.36  entry 0.006173 -> 0.006228 (+0.44, fnd -0.002)
  LONG  WLD        $49.36  entry 0.23955 -> 0.22588 (-2.78, fnd +0.037)
  SHORT ENA        $49.36  entry 0.12071 -> 0.12252 (-0.71, fnd +0.028)
  SHORT UNI        $49.36  entry 4.5682 -> 4.8302 (-2.80, fnd +0.027)
  SHORT ZRO        $49.36  entry 0.51922 -> 0.57775 (-5.51, fnd +0.059)
  SHORT VVV        $49.36  entry 36.393 -> 34.689 (+2.35, fnd +0.038)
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
equity $508.90 (+1.8%) | cash $494.65 | open 5 | funding $-6.99 | max drawdown -12.2%
ledger reconciles: YES
closed 12 | win 7/12 (58%) | avg net -0.20% | realized $-5.04
  (n=12 < 100: forward verification in progress)
open:
  SHORT VVV        $106.73  entry 36.718 -> 34.689 (+6.01, fnd +0.110)
  SHORT ALGO       $105.95  entry 0.1143 -> 0.11042 (+3.65, fnd +0.055)
  SHORT PENGU      $101.90  entry 0.003554 -> 0.003552 (+0.10, fnd +0.040)
  LONG  TAO        $99.76  entry 153.46 -> 155.57 (+1.53, fnd +0.152)
  SHORT BNB        $97.51  entry 477.61 -> 463.19 (+2.96, fnd +0.015)
last trades:
  [S] TAO        +0.49 (+0.5%)  time
  [L] INIT       +13.74 (+13.0%)  tp
  [L] ZRO        -11.53 (-10.8%)  stop
  [S] CHIP       +5.14 (+5.2%)  time
  [S] BANANA     -15.20 (-14.2%)  stop
  [S] ZEC        -10.86 (-10.2%)  stop
  [S] PUMP       -10.97 (-10.4%)  stop
  [S] CC         -10.98 (-10.3%)  stop

CORESIGHT ARCHIVE (919 calls archived, 918 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             919   918     1.47x    33%     7%
tier 1                   184   184     1.50x    37%     9%
tier 2                   506   505     1.47x    30%     6%
tier 3                   169   169     1.34x    35%     8%
tier 5                    60    60     1.68x    40%     8%
bundler 0%               191   191     1.50x    36%     8%
bundler >0-20%           174   174     1.44x    30%     4%
bundler >20%             554   553     1.46x    33%     8%
smart money 0            299   299     1.49x    33%     9%
smart money 1-4          310   309     1.42x    31%     6%
smart money 5+           310   310     1.52x    34%     6%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
