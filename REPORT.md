# TrenchLab report

Updated: 2026-12-31 00:42 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           111458
passed SCOUT         257
  killed by SCORE    34
  killed by AUDIT    114
FINAL PASS           109

top kill reasons at first sighting (a pool can have several):
  too_young                   109760
  few_unique_buyers           106324
  liquidity_low               103181
  volume_below_liquidity       83321
  sells_dominate               32457
  wash_churn                   32258
  overheated                   11639
  missing                       4195
  too_old                       1006
  coresight_call                  90

OUTCOMES (median price change from first sighting / first pass; 6982 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                  109    -2.2%    -9.5%   -40.0%   -87.0%    59%
SCOUT PASS, killed later    148   +11.3%   +24.5%    -0.2%   -53.6%    55%
KILLED (tracked)          12335    +1.2%    -0.4%   -63.3%    -1.3%    27%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     332     -6.5%    -39.2%    15%
coresight_call                 88    -16.7%   +478.4%     5%
wash_churn                     82     +0.0%    -99.5%    17%
overheated                     30    -33.7%       -      37%
liquidity_low                  25     +0.0%    -48.1%    28%
too_old                        23     -1.1%     +2.8%     4%
volume_below_liquidity         10     +7.6%    -17.1%    50%
sells_dominate                  5     +2.0%       -      40%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+       128    -52.1%    -99.5%    64%
70-79      92    -21.3%    -76.5%    54%
60-69      23    -13.5%    -55.8%    39%
<60        14     +1.4%    -53.6%    36%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none     1100     +1.4%     -5.1%    -76.1%    33%
<15%      587     +4.4%     +0.7%     -1.3%    15%
15-30%      9     -0.5%     -0.5%    +11.5%    33%
30%+       19     +7.5%     -0.4%     -0.2%     5%
bundled     n   +1h med   +4h med  +24h med   rug%
none      940     +0.9%     -4.0%    -50.8%    34%
<20%      689     +2.2%     -0.0%    -83.7%    19%
20%+       86    +34.6%     +6.2%       -       8%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%     1706     +2.0%     -1.4%    -54.3%    27%
20-40%      4    +42.3%   +146.3%    -99.5%    50%
40%+        5     +0.0%     +0.0%    +86.1%    20%
tokens analysed: 1287 | helius credits today: 417/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%  109    26%     -6.8%   -13.3%   -99.7%
   -6%     20%  109    27%     -6.9%   -14.0%   -99.7%
   -6%     30%  109    24%     -7.7%   -14.5%   -99.7%
  -10%     12%  109    28%     -5.9%   -15.3%   -99.7%
  -10%     20%  109    29%     -6.3%   -16.4%   -99.7%
  -10%     30%  109    26%     -7.8%   -17.6%   -99.7%
  -15%     12%  109    29%     -6.7%   -18.5%   -99.7%
  -15%     20%  109    32%     -7.8%   -19.6%   -99.7%
  -15%     30%  109    28%    -10.9%   -21.5%   -99.8%
  -25%     12%  109    31%     -9.5%   -12.3%   -99.9%
  -25%     20%  109    35%    -12.4%   -28.3%   -99.9%
  -25%     30%  109    30%    -17.1%   -29.4%   -99.9%
  best so far: stop -10%, trail from +12% -> avg -5.9% per trade over n=109

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J             K             L
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-18 14:50   12-18 14:50   12-20 09:30   12-20 09:30   12-20 09:40   12-22 13:00   12-22 13:00
equity                       $363.12       $357.42       $500.00       $301.31       $407.39       $314.09       $485.67       $414.17       $382.69       $463.97       $467.80       $249.81
return                        -27.4%        -28.5%         +0.0%        -39.7%        -18.5%        -37.2%         -2.9%        -17.2%        -23.5%         -7.2%         -6.4%        -50.0%
closed trades                     72            57             0            65            14           137             5            41            49            30            25            60
win rate                         22%           25%             -           20%            0%           27%           20%           20%           33%           20%           36%           25%
avg net / trade                -8.2%        -11.5%             -        -15.2%        -28.9%        -12.9%        -28.9%         -9.8%        -10.6%         -5.3%         -5.3%        -22.2%
expectancy $/trade            $-1.90        $-2.50             -        $-3.06        $-6.62        $-1.35        $-2.87        $-2.25        $-2.44        $-1.32        $-1.34        $-4.17
max drawdown                  -36.9%        -33.7%          0.0%        -41.9%        -19.6%        -39.0%         -4.2%        -19.2%        -31.1%        -11.4%        -12.5%        -50.9%
open now                           1             0             0             0             0             3             0             3             2             2             1             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $363.12 (-27.4%) | cash $345.27 | open 1 | max drawdown -36.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 72 | win 16/72 (22%) | avg net -8.2% | realized $-136.56 | expectancy $-1.90/trade
exits: stop 54, trail 18
  (n=72 < 100: noise, not evidence)
open:
  MM           cost $18.17  now $17.85 (-1.7%)  held 0.2h
last trades:
  CI           $19.88 -> $16.71 (-15.9%)  stop  0.5h
  NIFE         $19.72 -> $16.83 (-14.7%)  stop  0.1h
  warcoin      $19.72 -> $17.14 (-13.1%)  stop  0.1h
  SI           $19.45 -> $16.14 (-17.0%)  stop  0.5h
  FIDEL        $19.28 -> $16.08 (-16.6%)  stop  0.3h
  Max          $19.13 -> $11.24 (-41.2%)  stop  0.2h
  QZEC         $19.13 -> $16.22 (-15.2%)  stop  0.7h
  2027         $18.72 -> $10.45 (-44.2%)  stop  0.3h
signals skipped by the sizer/risk rules: already_traded_token 471, daily_loss_limit 226, cooldown_after_loss 14, max_open_positions 4

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $357.42 (-28.5%) | cash $357.42 | open 0 | max drawdown -33.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 57 | win 14/57 (25%) | avg net -11.5% | realized $-142.58 | expectancy $-2.50/trade
exits: stop 39, trail 18
  (n=57 < 100: noise, not evidence)
last trades:
  QUANT        $18.27 -> $20.33 (+11.3%)  trail  1.2h
  2028         $18.02 -> $14.52 (-19.4%)  stop  0.2h
  Max          $17.85 -> $28.22 (+58.1%)  trail  4.3h
  2027         $18.56 -> $13.52 (-27.2%)  stop  0.2h
  AINN         $18.11 -> $18.20 (+0.5%)  trail  0.7h
  MAX          $18.12 -> $16.40 (-9.5%)  trail  0.7h
  SOCK         $18.03 -> $15.07 (-16.4%)  stop  0.2h
  Max          $17.88 -> $17.60 (-1.6%)  trail  0.3h
signals skipped by the sizer/risk rules: setup_rejected:lp_not_locked 168, setup_rejected:few_buyers_now 116, daily_loss_limit 63, setup_rejected:dumping_now 61, setup_rejected:sellers_dominate_now 51, setup_rejected:top10_concentrated 36, setup_rejected:volume_dried_up 12, setup_rejected:b_fresh 10, setup_rejected:rc_danger:Symbol Mismatch 5, setup_rejected:b_bundled 4, cooldown_after_loss 4, setup_rejected:rc_danger:Creator history of rugged tokens 2, setup_rejected:unknown:lp_lock 1, setup_rejected:rc_danger:Top 10 holders high ownership 1, already_traded_token 1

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
equity $301.31 (-39.7%) | cash $301.31 | open 0 | max drawdown -41.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 65 | win 13/65 (20%) | avg net -15.2% | realized $-198.69 | expectancy $-3.06/trade
exits: stop 48, trail 16, time 1
  (n=65 < 100: noise, not evidence)
last trades:
  QPUMP        $15.76 -> $13.35 (-15.3%)  stop  2.3h
  ZECC         $15.64 -> $13.16 (-15.9%)  stop  1.5h
  ORC          $15.52 -> $17.89 (+15.2%)  trail  0.3h
  GEN          $15.64 -> $10.61 (-32.1%)  stop  0.2h
  BURGER       $15.39 -> $16.94 (+10.1%)  trail  0.5h
  貓            $15.46 -> $10.98 (-29.0%)  stop  0.3h
  WIFYEAR      $15.24 -> $15.17 (-0.5%)  trail  0.5h
  PFN          $15.24 -> $11.81 (-22.5%)  stop  0.2h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 78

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
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 113, cs_e:bundler_high 11, cs_e:top10_high 2, cs_e:unknown:lp_lock 1, cs_e:top10_concentrated 1, cs_e:lp_not_locked 1

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $314.09 (-37.2%) | cash $290.98 | open 3 | max drawdown -39.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 137 | win 37/137 (27%) | avg net -12.9% | realized $-185.46 | expectancy $-1.35/trade
exits: stop 97, trail 39, time 1
open:
  three        cost $7.86  now $8.14 (+3.6%)  held 1.7h
  POPEMAX      cost $7.85  now $6.39 (-18.6%)  held 0.5h
  MM           cost $7.85  now $8.58 (+9.2%)  held 0.5h
last trades:
  Max          $8.16 -> $8.50 (+4.1%)  trail  0.5h
  2027         $8.16 -> $10.67 (+30.8%)  trail  2.2h
  QZEC         $8.24 -> $6.27 (-23.9%)  stop  1.5h
  Claudinator  $8.24 -> $7.46 (-9.4%)  trail  2.5h
  PS3          $8.17 -> $4.36 (-46.6%)  stop  0.3h
  MAX          $8.07 -> $3.98 (-50.6%)  stop  0.2h
  AINN         $7.97 -> $5.42 (-31.9%)  stop  0.8h
  Max          $7.91 -> $6.23 (-21.2%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 1477, cooldown_after_loss 39, max_open_positions 1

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
signals skipped by the sizer/risk rules: cs_g:tier_2_excluded 60, cs_g:liquidity_too_low 29, cs_g:tier_3_excluded 9

================================================================
PAPER BOOK H: Mature survivor rotation (age >= 24h, liq >= $100k, fixed TP +35%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $414.17 (-17.2%) | cash $346.41 | open 3 | max drawdown -19.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 41 | win 8/41 (20%) | avg net -9.8% | realized $-92.28 | expectancy $-2.25/trade
exits: stop 23, time 13, tp 5
  (n=41 < 100: noise, not evidence)
open:
  Buttcoin     cost $20.56  now $19.58 (-4.8%)  held 34.7h
  OTC          cost $20.31  now $22.57 (+11.1%)  held 22.2h
  UGR          cost $20.44  now $25.61 (+25.3%)  held 21.5h
last trades:
  OpiumBird    $21.74 -> $17.33 (-20.3%)  stop  10.0h
  LOOKSMAX     $21.82 -> $17.64 (-19.1%)  stop  0.2h
  UGR          $23.59 -> $31.90 (+35.2%)  tp  19.0h
  MEOWZILLA    $21.58 -> $17.68 (-18.1%)  stop  2.7h
  2027         $21.37 -> $17.75 (-16.9%)  stop  0.2h
  DOF          $21.39 -> $8.61 (-59.8%)  stop  2.0h
  PAID         $22.03 -> $19.98 (-9.3%)  time  36.0h
  Max          $20.50 -> $16.97 (-17.2%)  stop  1.5h
signals skipped by the sizer/risk rules: already_traded_token 2486, max_open_positions 20

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $382.69 (-23.5%) | cash $343.87 | open 2 | max drawdown -31.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 49 | win 16/49 (33%) | avg net -10.6% | realized $-119.57 | expectancy $-2.44/trade
exits: stop 23, time 16, tp 10
  (n=49 < 100: noise, not evidence)
open:
  OTC          cost $17.97  now $18.28 (+1.7%)  held 22.7h
  UGR          cost $18.59  now $20.54 (+10.5%)  held 19.9h
last trades:
  2027         $18.49 -> $26.18 (+41.6%)  tp  2.2h
  USFF         $18.84 -> $0.00 (-100.0%)  stop  1.7h
  USOV         $17.94 -> $23.10 (+28.8%)  time  24.2h
  QI           $18.52 -> $14.68 (-20.7%)  stop  15.7h
  LMAO!        $18.55 -> $17.43 (-6.1%)  time  24.0h
  Max          $18.08 -> $28.19 (+55.9%)  tp  1.4h
  UGR          $18.82 -> $24.00 (+27.5%)  time  24.2h
  P27          $18.09 -> $25.43 (+40.6%)  tp  20.5h
signals skipped by the sizer/risk rules: already_traded_token 1684, max_open_positions 48

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-20 09:40 UTC
================================================================
equity $463.97 (-7.2%) | cash $414.96 | open 2 | max drawdown -11.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 30 | win 6/30 (20%) | avg net -5.3% | realized $-39.74 | expectancy $-1.32/trade
exits: stop 18, time 7, tp 5
  (n=30 < 100: noise, not evidence)
open:
  TripleT      cost $22.46  now $20.40 (-9.2%)  held 30.2h
  three        cost $22.84  now $28.61 (+25.3%)  held 3.5h
last trades:
  PRECIOUS     $24.17 -> $13.27 (-45.1%)  stop  0.2h
  Pilly        $24.31 -> $19.24 (-20.9%)  stop  10.0h
  OpiumBird    $23.51 -> $18.75 (-20.3%)  stop  10.0h
  MEOWZILLA    $23.27 -> $18.52 (-20.4%)  stop  6.7h
  2027         $22.97 -> $18.06 (-21.4%)  stop  3.0h
  Punch        $22.78 -> $18.21 (-20.1%)  stop  4.8h
  Max          $22.40 -> $33.35 (+48.9%)  tp  2.7h
  WOJAK        $23.20 -> $21.30 (-8.2%)  time  36.0h
signals skipped by the sizer/risk rules: already_traded_token 1930, max_open_positions 9

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $467.80 (-6.4%) | cash $443.25 | open 1 | max drawdown -12.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 25 | win 9/25 (36%) | avg net -5.3% | realized $-33.42 | expectancy $-1.34/trade
exits: stop 14, time 5, trail 5, breakeven 1
  (n=25 < 100: noise, not evidence)
open:
  OTC          cost $23.33  now $24.55 (+5.2%)  held 2.5h
last trades:
  OpiumBird    $23.06 -> $29.75 (+29.0%)  trail  18.4h
  Punch        $23.32 -> $18.29 (-21.6%)  stop  34.3h
  UGR          $23.32 -> $4.33 (-81.5%)  stop  14.8h
  MEOWZILLA    $22.36 -> $17.63 (-21.1%)  stop  2.7h
  TROLL        $23.40 -> $25.82 (+10.3%)  time  36.2h
  2027         $22.11 -> $29.35 (+32.7%)  trail  3.0h
  Max          $22.46 -> $32.66 (+45.4%)  trail  2.3h
  AgenC        $22.08 -> $29.09 (+31.7%)  trail  25.2h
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
equity $493.12 (-1.4%) | cash $494.26 | open 10 | funding $+17.39 | max drawdown -4.8%
ledger reconciles: YES
closed 13 | win 5/13 (38%) | avg net -0.83% | realized $-5.44
  (n=13 < 100: forward verification in progress)
open:
  LONG  INIT       $50.00  entry 0.24626 -> 0.20685 (+6.10, fnd +14.105)
  SHORT PUMP       $50.00  entry 0.003099 -> 0.003544 (-7.09, fnd +0.085)
  LONG  kPEPE      $49.65  entry 0.003806 -> 0.00405 (+3.25, fnd +0.063)
  LONG  ADA        $49.65  entry 0.12583 -> 0.12857 (+1.14, fnd +0.056)
  LONG  WLFI       $49.36  entry 0.006173 -> 0.006802 (+5.04, fnd +0.006)
  LONG  WLD        $49.36  entry 0.23955 -> 0.25988 (+4.23, fnd +0.045)
  SHORT ENA        $49.36  entry 0.12071 -> 0.13021 (-3.87, fnd +0.018)
  SHORT UNI        $49.36  entry 4.5682 -> 4.9763 (-4.39, fnd +0.018)
  SHORT ZRO        $49.36  entry 0.51922 -> 0.57894 (-5.65, fnd +0.027)
  SHORT VVV        $49.36  entry 36.393 -> 36.329 (+0.11, fnd +0.021)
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
equity $500.73 (+0.1%) | cash $505.63 | open 5 | funding $-7.18 | max drawdown -9.3%
ledger reconciles: YES
closed 11 | win 7/11 (64%) | avg net +0.72% | realized $+5.94
  (n=11 < 100: forward verification in progress)
open:
  SHORT VVV        $106.73  entry 36.718 -> 36.329 (+1.20, fnd +0.072)
  SHORT CC         $106.80  entry 0.095098 -> 0.098884 (-4.24, fnd +0.017)
  SHORT ALGO       $105.95  entry 0.1143 -> 0.11811 (-3.50, fnd +0.034)
  SHORT PENGU      $101.90  entry 0.003554 -> 0.003596 (-1.18, fnd +0.020)
  LONG  TAO        $99.76  entry 153.46 -> 157.71 (+2.82, fnd +0.052)
last trades:
  [S] XMR        +4.14 (+4.2%)  time
  [S] TAO        +0.49 (+0.5%)  time
  [L] INIT       +13.74 (+13.0%)  tp
  [L] ZRO        -11.53 (-10.8%)  stop
  [S] CHIP       +5.14 (+5.2%)  time
  [S] BANANA     -15.20 (-14.2%)  stop
  [S] ZEC        -10.86 (-10.2%)  stop
  [S] PUMP       -10.97 (-10.4%)  stop

CORESIGHT ARCHIVE (915 calls archived, 915 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             915   915     1.47x    33%     7%
tier 1                   184   184     1.50x    37%     9%
tier 2                   504   504     1.47x    30%     6%
tier 3                   169   169     1.33x    34%     8%
tier 5                    58    58     1.68x    40%     9%
bundler 0%               191   191     1.50x    36%     8%
bundler >0-20%           174   174     1.44x    30%     4%
bundler >20%             550   550     1.46x    32%     8%
smart money 0            299   299     1.49x    33%     9%
smart money 1-4          306   306     1.42x    31%     6%
smart money 5+           310   310     1.52x    34%     6%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
