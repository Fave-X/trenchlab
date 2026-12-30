# TrenchLab report

Updated: 2026-12-30 08:42 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           106372
passed SCOUT         247
  killed by SCORE    31
  killed by AUDIT    110
FINAL PASS           106

top kill reasons at first sighting (a pool can have several):
  too_young                   104738
  few_unique_buyers           101360
  liquidity_low                98696
  volume_below_liquidity       79677
  sells_dominate               31041
  wash_churn                   30693
  overheated                   11194
  missing                       3748
  too_old                        966
  coresight_call                  87

OUTCOMES (median price change from first sighting / first pass; 6734 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                  106    -2.2%    -9.5%   -40.0%   -88.1%    58%
SCOUT PASS, killed later    141   +11.7%   +24.3%    -3.1%   -20.6%    55%
KILLED (tracked)          11869    +1.4%    -0.4%   -63.5%    -1.2%    27%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     330     -3.3%    -39.2%    15%
coresight_call                 86    -16.7%   +478.4%     5%
wash_churn                     81     +0.0%    -99.5%    17%
overheated                     31    -33.7%       -      32%
liquidity_low                  25     +0.0%    -48.1%    28%
too_old                        23     -1.1%     +2.8%     4%
volume_below_liquidity         10     +7.6%    -17.1%    50%
sells_dominate                  5     +2.0%       -      40%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+       123    -50.8%    -99.5%    63%
70-79      91    -23.0%    -78.5%    54%
60-69      22    -13.5%    -55.8%    41%
<60        11    -12.0%    -53.6%    36%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none     1079     +1.3%     -7.6%    -76.5%    33%
<15%      578     +3.7%     +0.7%     -1.3%    15%
15-30%      9     -0.5%     -0.5%    +11.5%    33%
30%+       19     +7.5%     -0.4%     -0.2%     5%
bundled     n   +1h med   +4h med  +24h med   rug%
none      919     +0.9%     -4.0%    -47.2%    34%
<20%      680     +2.2%     -0.1%    -83.7%    18%
20%+       86    +34.6%     +6.2%       -       8%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%     1676     +2.0%     -1.7%    -53.6%    26%
20-40%      4    +42.3%   +146.3%    -99.5%    50%
40%+        5     +0.0%     +0.0%    +86.1%    20%
tokens analysed: 1268 | helius credits today: 2771/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%  106    25%     -7.6%   -13.4%   -99.7%
   -6%     20%  106    25%     -8.0%   -14.1%   -99.7%
   -6%     30%  106    23%     -8.8%   -14.5%   -99.7%
  -10%     12%  106    27%     -6.8%   -15.5%   -99.7%
  -10%     20%  106    28%     -7.3%   -16.6%   -99.7%
  -10%     30%  106    25%     -8.9%   -17.6%   -99.7%
  -15%     12%  106    29%     -7.6%   -18.6%   -99.7%
  -15%     20%  106    31%     -8.9%   -19.8%   -99.7%
  -15%     30%  106    26%    -12.1%   -21.6%   -99.8%
  -25%     12%  106    31%    -10.4%   -13.1%   -99.9%
  -25%     20%  106    34%    -13.6%   -28.4%   -99.9%
  -25%     30%  106    29%    -18.4%   -29.5%   -99.9%
  best so far: stop -10%, trail from +12% -> avg -6.8% per trade over n=106

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J             K             L
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-18 14:50   12-18 14:50   12-20 09:30   12-20 09:30   12-20 09:40   12-22 13:00   12-22 13:00
equity                       $363.44       $362.37       $500.00       $307.74       $407.39       $322.85       $485.67       $407.65       $374.16       $456.74       $463.89       $258.67
return                        -27.3%        -27.5%         +0.0%        -38.5%        -18.5%        -35.4%         -2.9%        -18.5%        -25.2%         -8.7%         -7.2%        -48.3%
closed trades                     72            54             0            61            14           134             5            41            48            29            24            58
win rate                         22%           26%             -           20%            0%           28%           20%           20%           31%           21%           33%           26%
avg net / trade                -8.2%        -11.6%             -        -15.5%        -28.9%        -12.4%        -28.9%         -9.8%        -11.7%         -5.2%         -6.8%        -21.8%
expectancy $/trade            $-1.90        $-2.55             -        $-3.15        $-6.62        $-1.32        $-2.87        $-2.25        $-2.64        $-1.30        $-1.68        $-4.16
max drawdown                  -36.9%        -33.7%          0.0%        -40.6%        -19.6%        -37.3%         -4.2%        -19.2%        -31.1%        -11.4%        -12.5%        -49.2%
open now                           0             0             0             0             0             1             0             3             3             2             1             1
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $363.44 (-27.3%) | cash $363.44 | open 0 | max drawdown -36.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 72 | win 16/72 (22%) | avg net -8.2% | realized $-136.56 | expectancy $-1.90/trade
exits: stop 54, trail 18
  (n=72 < 100: noise, not evidence)
last trades:
  CI           $19.88 -> $16.71 (-15.9%)  stop  0.5h
  NIFE         $19.72 -> $16.83 (-14.7%)  stop  0.1h
  warcoin      $19.72 -> $17.14 (-13.1%)  stop  0.1h
  SI           $19.45 -> $16.14 (-17.0%)  stop  0.5h
  FIDEL        $19.28 -> $16.08 (-16.6%)  stop  0.3h
  Max          $19.13 -> $11.24 (-41.2%)  stop  0.2h
  QZEC         $19.13 -> $16.22 (-15.2%)  stop  0.7h
  2027         $18.72 -> $10.45 (-44.2%)  stop  0.3h
signals skipped by the sizer/risk rules: already_traded_token 471, daily_loss_limit 211, cooldown_after_loss 14, max_open_positions 4

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $362.37 (-27.5%) | cash $362.37 | open 0 | max drawdown -33.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 54 | win 14/54 (26%) | avg net -11.6% | realized $-137.63 | expectancy $-2.55/trade
exits: stop 38, trail 16
  (n=54 < 100: noise, not evidence)
last trades:
  FIDEL        $18.60 -> $12.00 (-35.5%)  stop  0.2h
  SI           $18.27 -> $18.23 (-0.2%)  trail  1.0h
  Anthropig    $18.27 -> $11.27 (-38.3%)  stop  0.3h
  QUANT        $18.27 -> $20.33 (+11.3%)  trail  1.2h
  2028         $18.02 -> $14.52 (-19.4%)  stop  0.2h
  Max          $17.85 -> $28.22 (+58.1%)  trail  4.3h
  2027         $18.56 -> $13.52 (-27.2%)  stop  0.2h
  AINN         $18.11 -> $18.20 (+0.5%)  trail  0.7h
signals skipped by the sizer/risk rules: setup_rejected:lp_not_locked 159, setup_rejected:few_buyers_now 105, daily_loss_limit 63, setup_rejected:dumping_now 59, setup_rejected:sellers_dominate_now 51, setup_rejected:top10_concentrated 36, setup_rejected:volume_dried_up 12, setup_rejected:b_fresh 10, setup_rejected:rc_danger:Symbol Mismatch 5, setup_rejected:b_bundled 4, cooldown_after_loss 4, setup_rejected:rc_danger:Creator history of rugged tokens 2, setup_rejected:unknown:lp_lock 1, setup_rejected:rc_danger:Top 10 holders high ownership 1, already_traded_token 1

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
signals skipped by the sizer/risk rules: cs:liquidity_too_low 76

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
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 108, cs_e:bundler_high 10, cs_e:top10_high 2, cs_e:unknown:lp_lock 1, cs_e:top10_concentrated 1, cs_e:lp_not_locked 1

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $322.85 (-35.4%) | cash $314.78 | open 1 | max drawdown -37.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 134 | win 37/134 (28%) | avg net -12.4% | realized $-177.15 | expectancy $-1.32/trade
exits: stop 94, trail 39, time 1
open:
  MAX          cost $8.07  now $8.07 (+0.0%)  held 0.0h
last trades:
  WLCCC        $9.02 -> $0.52 (-94.2%)  stop  5.5h
  Max          $8.37 -> $4.49 (-46.3%)  stop  0.2h
  FIDEL        $9.00 -> $5.98 (-33.6%)  stop  7.9h
  Max          $8.16 -> $8.50 (+4.1%)  trail  0.5h
  2027         $8.16 -> $10.67 (+30.8%)  trail  2.2h
  QZEC         $8.24 -> $6.27 (-23.9%)  stop  1.5h
  Claudinator  $8.24 -> $7.46 (-9.4%)  trail  2.5h
  PS3          $8.17 -> $4.36 (-46.6%)  stop  0.3h
signals skipped by the sizer/risk rules: already_traded_token 1445, cooldown_after_loss 39, max_open_positions 1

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
signals skipped by the sizer/risk rules: cs_g:tier_2_excluded 56, cs_g:liquidity_too_low 28, cs_g:tier_3_excluded 8

================================================================
PAPER BOOK H: Mature survivor rotation (age >= 24h, liq >= $100k, fixed TP +35%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $407.65 (-18.5%) | cash $346.41 | open 3 | max drawdown -19.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 41 | win 8/41 (20%) | avg net -9.8% | realized $-92.28 | expectancy $-2.25/trade
exits: stop 23, time 13, tp 5
  (n=41 < 100: noise, not evidence)
open:
  Buttcoin     cost $20.56  now $19.87 (-3.4%)  held 18.7h
  OTC          cost $20.31  now $20.53 (+1.1%)  held 6.2h
  UGR          cost $20.44  now $20.84 (+2.0%)  held 5.5h
last trades:
  OpiumBird    $21.74 -> $17.33 (-20.3%)  stop  10.0h
  LOOKSMAX     $21.82 -> $17.64 (-19.1%)  stop  0.2h
  UGR          $23.59 -> $31.90 (+35.2%)  tp  19.0h
  MEOWZILLA    $21.58 -> $17.68 (-18.1%)  stop  2.7h
  2027         $21.37 -> $17.75 (-16.9%)  stop  0.2h
  DOF          $21.39 -> $8.61 (-59.8%)  stop  2.0h
  PAID         $22.03 -> $19.98 (-9.3%)  time  36.0h
  Max          $20.50 -> $16.97 (-17.2%)  stop  1.5h
signals skipped by the sizer/risk rules: already_traded_token 2303, max_open_positions 20

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $374.16 (-25.2%) | cash $318.44 | open 3 | max drawdown -31.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 48 | win 15/48 (31%) | avg net -11.7% | realized $-126.91 | expectancy $-2.64/trade
exits: stop 23, time 16, tp 9
  (n=48 < 100: noise, not evidence)
open:
  P27          cost $18.09  now $20.34 (+12.4%)  held 6.9h
  OTC          cost $17.97  now $16.63 (-7.5%)  held 6.7h
  UGR          cost $18.59  now $18.76 (+0.9%)  held 3.9h
last trades:
  PAID         $18.07 -> $15.69 (-13.2%)  time  24.2h
  2027         $18.49 -> $26.18 (+41.6%)  tp  2.2h
  USFF         $18.84 -> $0.00 (-100.0%)  stop  1.7h
  USOV         $17.94 -> $23.10 (+28.8%)  time  24.2h
  QI           $18.52 -> $14.68 (-20.7%)  stop  15.7h
  LMAO!        $18.55 -> $17.43 (-6.1%)  time  24.0h
  Max          $18.08 -> $28.19 (+55.9%)  tp  1.4h
  UGR          $18.82 -> $24.00 (+27.5%)  time  24.2h
signals skipped by the sizer/risk rules: already_traded_token 1559, max_open_positions 48

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-20 09:40 UTC
================================================================
equity $456.74 (-8.7%) | cash $416.50 | open 2 | max drawdown -11.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 29 | win 6/29 (21%) | avg net -5.2% | realized $-37.84 | expectancy $-1.30/trade
exits: stop 18, time 6, tp 5
  (n=29 < 100: noise, not evidence)
open:
  WOJAK        cost $23.20  now $21.00 (-9.5%)  held 34.9h
  TripleT      cost $22.46  now $19.24 (-14.3%)  held 14.2h
last trades:
  $1           $24.57 -> $19.40 (-21.0%)  stop  2.5h
  PRECIOUS     $24.17 -> $13.27 (-45.1%)  stop  0.2h
  Pilly        $24.31 -> $19.24 (-20.9%)  stop  10.0h
  OpiumBird    $23.51 -> $18.75 (-20.3%)  stop  10.0h
  MEOWZILLA    $23.27 -> $18.52 (-20.4%)  stop  6.7h
  2027         $22.97 -> $18.06 (-21.4%)  stop  3.0h
  Punch        $22.78 -> $18.21 (-20.1%)  stop  4.8h
  Max          $22.40 -> $33.35 (+48.9%)  tp  2.7h
signals skipped by the sizer/risk rules: already_traded_token 1771, max_open_positions 9

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $463.89 (-7.2%) | cash $437.49 | open 1 | max drawdown -12.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 24 | win 8/24 (33%) | avg net -6.8% | realized $-40.43 | expectancy $-1.68/trade
exits: stop 14, time 5, trail 4, breakeven 1
  (n=24 < 100: noise, not evidence)
open:
  AgenC        cost $22.08  now $26.40 (+19.6%)  held 18.0h
last trades:
  $1           $23.22 -> $18.57 (-20.0%)  stop  7.3h
  OpiumBird    $23.06 -> $29.75 (+29.0%)  trail  18.4h
  Punch        $23.32 -> $18.29 (-21.6%)  stop  34.3h
  UGR          $23.32 -> $4.33 (-81.5%)  stop  14.8h
  MEOWZILLA    $22.36 -> $17.63 (-21.1%)  stop  2.7h
  TROLL        $23.40 -> $25.82 (+10.3%)  time  36.2h
  2027         $22.11 -> $29.35 (+32.7%)  trail  3.0h
  Max          $22.46 -> $32.66 (+45.4%)  trail  2.3h
signals skipped by the sizer/risk rules: max_open_positions 5

================================================================
PAPER BOOK L: EU/US velocity breakout (08-22 UTC, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $258.67 (-48.3%) | cash $245.74 | open 1 | max drawdown -49.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 58 | win 15/58 (26%) | avg net -21.8% | realized $-241.33 | expectancy $-4.16/trade
exits: stop 41, trail 15, breakeven 2
  (n=58 < 100: noise, not evidence)
open:
  MAX          cost $12.93  now $12.93 (+0.0%)  held 0.0h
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
equity $493.60 (-1.3%) | cash $494.26 | open 10 | funding $+17.60 | max drawdown -4.7%
ledger reconciles: YES
closed 13 | win 5/13 (38%) | avg net -0.83% | realized $-5.44
  (n=13 < 100: forward verification in progress)
open:
  LONG  INIT       $50.00  entry 0.24626 -> 0.19421 (+3.78, fnd +14.347)
  SHORT PUMP       $50.00  entry 0.003099 -> 0.003466 (-5.85, fnd +0.075)
  LONG  kPEPE      $49.65  entry 0.003806 -> 0.003849 (+0.63, fnd +0.071)
  LONG  ADA        $49.65  entry 0.12583 -> 0.1247 (-0.38, fnd +0.061)
  LONG  WLFI       $49.36  entry 0.006173 -> 0.00636 (+1.51, fnd +0.013)
  LONG  WLD        $49.36  entry 0.23955 -> 0.25265 (+2.75, fnd +0.048)
  SHORT ENA        $49.36  entry 0.12071 -> 0.12301 (-0.93, fnd +0.008)
  SHORT UNI        $49.36  entry 4.5682 -> 4.6421 (-0.79, fnd +0.009)
  SHORT ZRO        $49.36  entry 0.51922 -> 0.53408 (-1.40, fnd +0.011)
  SHORT VVV        $49.36  entry 36.393 -> 36.378 (+0.03, fnd +0.009)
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
equity $498.41 (-0.3%) | cash $516.59 | open 5 | funding $-7.31 | max drawdown -9.0%
ledger reconciles: YES
closed 10 | win 7/10 (70%) | avg net +1.83% | realized $+16.91
  (n=10 < 100: forward verification in progress)
open:
  SHORT PUMP       $105.16  entry 0.00325 -> 0.003466 (-6.90, fnd +0.089)
  SHORT VVV        $106.73  entry 36.718 -> 36.378 (+1.03, fnd +0.046)
  SHORT CC         $106.80  entry 0.095098 -> 0.099283 (-4.69, fnd +0.007)
  SHORT ALGO       $105.95  entry 0.1143 -> 0.11939 (-4.71, fnd +0.013)
  SHORT PENGU      $101.90  entry 0.003554 -> 0.003656 (-2.92, fnd +0.003)
last trades:
  [S] USELESS    +12.43 (+12.4%)  tp
  [S] XMR        +4.14 (+4.2%)  time
  [S] TAO        +0.49 (+0.5%)  time
  [L] INIT       +13.74 (+13.0%)  tp
  [L] ZRO        -11.53 (-10.8%)  stop
  [S] CHIP       +5.14 (+5.2%)  time
  [S] BANANA     -15.20 (-14.2%)  stop
  [S] ZEC        -10.86 (-10.2%)  stop

CORESIGHT ARCHIVE (906 calls archived, 906 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             906   906     1.48x    33%     7%
tier 1                   183   183     1.50x    37%     9%
tier 2                   498   498     1.47x    30%     6%
tier 3                   167   167     1.34x    35%     8%
tier 5                    58    58     1.68x    40%     9%
bundler 0%               190   190     1.50x    36%     8%
bundler >0-20%           172   172     1.46x    31%     4%
bundler >20%             544   544     1.46x    32%     8%
smart money 0            296   296     1.49x    33%     9%
smart money 1-4          300   300     1.42x    31%     6%
smart money 5+           310   310     1.52x    34%     6%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
