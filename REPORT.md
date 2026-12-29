# TrenchLab report

Updated: 2026-12-29 00:12 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           96357
passed SCOUT         224
  killed by SCORE    27
  killed by AUDIT    103
FINAL PASS           94

top kill reasons at first sighting (a pool can have several):
  too_young                    94853
  few_unique_buyers            91679
  liquidity_low                89495
  volume_below_liquidity       71985
  sells_dominate               28089
  wash_churn                   27504
  overheated                   10327
  missing                       3294
  too_old                        904
  coresight_call                  84

OUTCOMES (median price change from first sighting / first pass; 6108 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   94    -3.3%    -9.0%   -40.4%   -81.2%    57%
SCOUT PASS, killed later    130   +12.1%   +25.5%    -1.7%   -20.6%    56%
KILLED (tracked)          10842    +1.7%    -0.4%   -62.0%    -1.3%    26%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     320     +0.4%    +14.9%    15%
coresight_call                 83    -16.5%   +478.4%     5%
wash_churn                     75     +0.0%       -      17%
overheated                     26    -33.7%       -      31%
too_old                        22     -1.5%     +2.8%     5%
liquidity_low                  22     +0.0%    -48.1%    27%
volume_below_liquidity          8    +11.0%    -17.1%    62%
sells_dominate                  2    -48.6%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+       114    -53.5%    -99.5%    62%
70-79      82    -19.7%    -75.9%    55%
60-69      20     -4.8%    -55.8%    35%
<60         8    -12.0%    -53.6%    50%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      961     +1.5%     -7.8%    -70.4%    33%
<15%      528     +4.7%     +0.6%     -1.3%    16%
15-30%      9     -0.5%     -0.5%    +11.5%    33%
30%+       19     +7.5%     -0.3%     -0.2%     5%
bundled     n   +1h med   +4h med  +24h med   rug%
none      839     +1.1%     -4.0%    -44.7%    34%
<20%      600     +3.3%     -0.1%    -85.8%    18%
20%+       78    +34.7%     +6.2%       -       9%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%     1508     +2.3%     -1.7%    -50.8%    27%
20-40%      4   +149.9%   +201.9%       -      25%
40%+        5     +0.0%     +0.0%    +86.1%    20%
tokens analysed: 1180 | helius credits today: 248/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   94    27%     -6.8%   -12.7%   -99.7%
   -6%     20%   94    27%     -7.2%   -13.4%   -99.7%
   -6%     30%   94    23%     -8.1%   -14.2%   -99.7%
  -10%     12%   94    29%     -5.8%   -14.6%   -99.7%
  -10%     20%   94    30%     -6.5%   -16.1%   -99.7%
  -10%     30%   94    26%     -8.2%   -17.7%   -99.7%
  -15%     12%   94    31%     -6.6%   -16.4%   -99.7%
  -15%     20%   94    33%     -8.1%   -19.8%   -99.7%
  -15%     30%   94    28%    -11.6%   -21.6%   -99.8%
  -25%     12%   94    32%     -8.6%   -10.9%   -99.7%
  -25%     20%   94    35%    -12.3%   -28.2%   -99.8%
  -25%     30%   94    30%    -17.7%   -29.3%   -99.8%
  best so far: stop -10%, trail from +12% -> avg -5.8% per trade over n=94
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J             K             L
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-18 14:50   12-18 14:50   12-20 09:30   12-20 09:30   12-20 09:40   12-22 13:00   12-22 13:00
equity                       $400.94       $374.78       $500.00       $312.77       $407.39       $371.12       $485.67       $427.67       $370.78       $462.26       $444.35       $310.32
return                        -19.8%        -25.0%         +0.0%        -37.4%        -18.5%        -25.8%         -2.9%        -14.5%        -25.8%         -7.5%        -11.1%        -37.9%
closed trades                     64            44             0            60            14           120             5            37            40            25            20            52
win rate                         25%           23%             -           20%            0%           29%           20%           22%           28%           20%           25%           25%
avg net / trade                -6.5%        -12.9%             -        -15.3%        -28.9%         -9.5%        -28.9%         -8.1%        -14.4%         -5.5%        -11.6%        -17.8%
expectancy $/trade            $-1.60        $-2.87             -        $-3.12        $-6.62        $-1.09        $-2.87        $-1.90        $-3.22        $-1.38        $-2.78        $-3.65
max drawdown                  -30.9%        -33.7%          0.0%        -40.1%        -19.6%        -30.4%         -4.2%        -14.8%        -31.1%         -8.3%        -11.5%        -40.5%
open now                           1             1             0             0             0             1             0             1             2             2             2             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $400.94 (-19.8%) | cash $377.77 | open 1 | max drawdown -30.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 64 | win 16/64 (25%) | avg net -6.5% | realized $-102.35 | expectancy $-1.60/trade
exits: stop 46, trail 18
  (n=64 < 100: noise, not evidence)
open:
  CI           cost $19.88  now $23.17 (+16.5%)  held 0.2h
last trades:
  MEOWZILLA    $20.56 -> $22.87 (+11.2%)  trail  1.0h
  RUSHMINE     $20.65 -> $18.53 (-10.3%)  stop  0.5h
  CLAVICULAR   $20.58 -> $29.37 (+42.7%)  trail  1.2h
  BONNIE       $20.91 -> $18.74 (-10.4%)  stop  0.3h
  PCT          $20.94 -> $18.26 (-12.8%)  stop  0.7h
  2027         $20.67 -> $25.34 (+22.6%)  trail  0.7h
  WAR          $20.97 -> $2.90 (-86.2%)  stop  0.2h
  ASC          $20.90 -> $18.59 (-11.0%)  stop  1.2h
signals skipped by the sizer/risk rules: already_traded_token 424, daily_loss_limit 173, cooldown_after_loss 13, max_open_positions 3

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $374.78 (-25.0%) | cash $355.23 | open 1 | max drawdown -33.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 44 | win 10/44 (23%) | avg net -12.9% | realized $-126.07 | expectancy $-2.87/trade
exits: stop 33, trail 11
  (n=44 < 100: noise, not evidence)
open:
  warcoin      cost $18.70  now $19.55 (+4.6%)  held 0.4h
last trades:
  JellyStocks  $19.53 -> $12.61 (-35.4%)  stop  0.3h
  2027         $19.01 -> $11.96 (-37.1%)  stop  0.2h
  1SOL         $18.65 -> $16.48 (-11.6%)  stop  0.8h
  BUNKER       $18.54 -> $0.03 (-99.8%)  stop  0.2h
  Hedwig       $17.62 -> $15.49 (-12.1%)  stop  0.1h
  BONNIE       $17.69 -> $40.64 (+129.7%)  trail  0.7h
  MEOWZILLA    $17.51 -> $20.55 (+17.4%)  trail  1.8h
  NIFE         $18.81 -> $16.50 (-12.3%)  stop  0.2h
signals skipped by the sizer/risk rules: setup_rejected:lp_not_locked 143, setup_rejected:few_buyers_now 105, daily_loss_limit 63, setup_rejected:dumping_now 55, setup_rejected:sellers_dominate_now 51, setup_rejected:top10_concentrated 36, setup_rejected:volume_dried_up 12, setup_rejected:b_fresh 10, setup_rejected:rc_danger:Symbol Mismatch 5, setup_rejected:b_bundled 4, cooldown_after_loss 4, setup_rejected:rc_danger:Creator history of rugged tokens 2, setup_rejected:unknown:lp_lock 1, setup_rejected:rc_danger:Top 10 holders high ownership 1, already_traded_token 1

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
equity $312.77 (-37.4%) | cash $312.77 | open 0 | max drawdown -40.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 60 | win 12/60 (20%) | avg net -15.3% | realized $-187.23 | expectancy $-3.12/trade
exits: stop 45, trail 14, time 1
  (n=60 < 100: noise, not evidence)
last trades:
  MrBeast      $17.20 -> $0.22 (-98.7%)  stop  0.3h
  CRM          $16.35 -> $13.57 (-17.0%)  stop  0.3h
  CC           $16.21 -> $12.55 (-22.6%)  stop  0.5h
  TOMMY        $16.03 -> $13.52 (-15.7%)  stop  0.5h
  Hedwig       $15.90 -> $13.18 (-17.1%)  stop  0.3h
  QPUMP        $15.76 -> $13.35 (-15.3%)  stop  2.3h
  ZECC         $15.64 -> $13.16 (-15.9%)  stop  1.5h
  ORC          $15.52 -> $17.89 (+15.2%)  trail  0.3h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 73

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
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 105, cs_e:bundler_high 9, cs_e:top10_high 2, cs_e:unknown:lp_lock 1, cs_e:top10_concentrated 1, cs_e:lp_not_locked 1

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $371.12 (-25.8%) | cash $360.39 | open 1 | max drawdown -30.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 120 | win 35/120 (29%) | avg net -9.5% | realized $-130.37 | expectancy $-1.09/trade
exits: stop 83, trail 36, time 1
open:
  CI           cost $9.24  now $10.73 (+16.1%)  held 0.2h
last trades:
  RUSHMINE     $9.42 -> $11.27 (+19.6%)  trail  6.2h
  CTO          $9.34 -> $6.76 (-27.6%)  stop  1.0h
  Max          $9.20 -> $7.03 (-23.6%)  stop  4.2h
  WAR          $9.18 -> $9.71 (+5.7%)  trail  0.5h
  ASC          $9.15 -> $9.73 (+6.3%)  trail  1.5h
  cubano       $9.17 -> $0.34 (-96.3%)  stop  0.2h
  NIFE         $8.95 -> $13.37 (+49.4%)  trail  0.8h
  warcoin      $9.15 -> $16.22 (+77.3%)  trail  0.7h
signals skipped by the sizer/risk rules: already_traded_token 1176, cooldown_after_loss 38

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
signals skipped by the sizer/risk rules: cs_g:tier_2_excluded 53, cs_g:liquidity_too_low 27, cs_g:tier_3_excluded 8

================================================================
PAPER BOOK H: Mature survivor rotation (age >= 24h, liq >= $100k, fixed TP +35%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $427.67 (-14.5%) | cash $407.67 | open 1 | max drawdown -14.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 37 | win 8/37 (22%) | avg net -8.1% | realized $-70.30 | expectancy $-1.90/trade
exits: stop 20, time 12, tp 5
  (n=37 < 100: noise, not evidence)
open:
  PAID         cost $22.03  now $19.99 (-9.3%)  held 23.5h
last trades:
  PRECIOUS     $23.44 -> $12.87 (-45.1%)  stop  0.2h
  Punch        $23.48 -> $21.69 (-7.6%)  time  36.0h
  Pilly        $23.38 -> $19.72 (-15.7%)  stop  10.8h
  FCR          $23.02 -> $0.00 (-100.0%)  stop  1.5h
  OpiumBird    $21.74 -> $17.33 (-20.3%)  stop  10.0h
  LOOKSMAX     $21.82 -> $17.64 (-19.1%)  stop  0.2h
  UGR          $23.59 -> $31.90 (+35.2%)  tp  19.0h
  MEOWZILLA    $21.58 -> $17.68 (-18.1%)  stop  2.7h
signals skipped by the sizer/risk rules: already_traded_token 1904, max_open_positions 20

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $370.78 (-25.8%) | cash $335.12 | open 2 | max drawdown -31.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 40 | win 11/40 (28%) | avg net -14.4% | realized $-128.87 | expectancy $-3.22/trade
exits: stop 21, time 12, tp 7
  (n=40 < 100: noise, not evidence)
open:
  PAID         cost $18.07  now $15.74 (-12.9%)  held 23.7h
  USOV         cost $17.94  now $19.92 (+11.0%)  held 11.2h
last trades:
  USOV         $20.04 -> $0.00 (-100.0%)  stop  4.8h
  OpiumBird    $19.53 -> $27.72 (+41.9%)  tp  17.0h
  UGR          $19.73 -> $1.82 (-90.8%)  stop  14.2h
  FCR          $19.48 -> $13.84 (-29.0%)  stop  1.7h
  LOOKSMAX     $18.00 -> $13.82 (-23.2%)  stop  0.3h
  Punch        $17.79 -> $13.82 (-22.3%)  stop  1.3h
  MEOWZILLA    $17.58 -> $25.34 (+44.1%)  tp  1.8h
  DOF          $17.96 -> $28.13 (+56.6%)  tp  2.3h
signals skipped by the sizer/risk rules: already_traded_token 1268, max_open_positions 48

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-20 09:40 UTC
================================================================
equity $462.26 (-7.5%) | cash $418.98 | open 2 | max drawdown -8.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 25 | win 5/25 (20%) | avg net -5.5% | realized $-34.55 | expectancy $-1.38/trade
exits: stop 15, time 6, tp 4
  (n=25 < 100: noise, not evidence)
open:
  MEOWZILLA    cost $23.27  now $21.30 (-8.5%)  held 4.5h
  WOJAK        cost $23.20  now $21.98 (-5.2%)  held 2.4h
last trades:
  Imagine      $24.34 -> $37.77 (+55.2%)  tp  5.2h
  MEOWCIA      $24.89 -> $19.30 (-22.4%)  stop  0.2h
  baton        $24.27 -> $23.31 (-4.0%)  time  36.0h
  Buttcoin     $24.25 -> $22.07 (-9.0%)  time  36.0h
  $1           $24.57 -> $19.40 (-21.0%)  stop  2.5h
  PRECIOUS     $24.17 -> $13.27 (-45.1%)  stop  0.2h
  Pilly        $24.31 -> $19.24 (-20.9%)  stop  10.0h
  OpiumBird    $23.51 -> $18.75 (-20.3%)  stop  10.0h
signals skipped by the sizer/risk rules: already_traded_token 1504, max_open_positions 9

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $444.35 (-11.1%) | cash $398.68 | open 2 | max drawdown -11.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 20 | win 5/20 (25%) | avg net -11.6% | realized $-55.56 | expectancy $-2.78/trade
exits: stop 13, time 4, trail 2, breakeven 1
  (n=20 < 100: noise, not evidence)
open:
  TROLL        cost $23.40  now $26.46 (+13.1%)  held 26.5h
  MEOWZILLA    cost $22.36  now $19.21 (-14.1%)  held 0.7h
last trades:
  three        $24.59 -> $19.52 (-20.6%)  stop  16.4h
  PIE          $23.59 -> $18.52 (-21.5%)  stop  1.3h
  baton        $24.57 -> $19.65 (-20.0%)  stop  31.2h
  fone         $24.38 -> $22.70 (-6.9%)  time  36.2h
  $1           $23.22 -> $18.57 (-20.0%)  stop  7.3h
  OpiumBird    $23.06 -> $29.75 (+29.0%)  trail  18.4h
  Punch        $23.32 -> $18.29 (-21.6%)  stop  34.3h
  UGR          $23.32 -> $4.33 (-81.5%)  stop  14.8h
signals skipped by the sizer/risk rules: max_open_positions 5

================================================================
PAPER BOOK L: EU/US velocity breakout (08-22 UTC, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $310.32 (-37.9%) | cash $310.32 | open 0 | max drawdown -40.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 52 | win 13/52 (25%) | avg net -17.8% | realized $-189.68 | expectancy $-3.65/trade
exits: stop 37, trail 14, breakeven 1
  (n=52 < 100: noise, not evidence)
last trades:
  CLAVICULAR   $17.29 -> $5.27 (-69.5%)  stop  0.7h
  BONNIE       $16.26 -> $12.55 (-22.8%)  stop  0.2h
  Max          $16.08 -> $12.96 (-19.4%)  stop  0.2h
  PCT          $15.92 -> $13.49 (-15.2%)  stop  0.3h
  WAR          $16.02 -> $17.00 (+6.1%)  trail  0.5h
  ASC          $15.92 -> $17.00 (+6.8%)  trail  1.5h
  cubano       $15.90 -> $0.63 (-96.0%)  stop  0.2h
  NIFE         $15.14 -> $22.70 (+49.9%)  trail  0.8h
signals skipped by the sizer/risk rules: already_traded_token 375

================================================================
HYPERLIQUID PERPS BOOK M: Hyperliquid Funding Carry (5L/5S dollar-neutral, 48h rebal)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-25 17:30 UTC
================================================================
equity $494.00 (-1.2%) | cash $492.14 | open 10 | funding $+15.64 | max drawdown -3.8%
ledger reconciles: YES
closed 7 | win 2/7 (29%) | avg net -2.16% | realized $-7.56
  (n=7 < 100: forward verification in progress)
open:
  LONG  INIT       $50.00  entry 0.24626 -> 0.20555 (+4.55, fnd +12.817)
  SHORT PUMP       $50.00  entry 0.003099 -> 0.003472 (-5.96, fnd +0.056)
  SHORT ZEC        $50.00  entry 798.06 -> 817.19 (-1.15, fnd +0.045)
  LONG  BIGTIME    $49.65  entry 0.004902 -> 0.004393 (-3.57, fnd +1.586)
  LONG  ONDO       $49.65  entry 0.15379 -> 0.14885 (-1.56, fnd +0.033)
  LONG  kPEPE      $49.65  entry 0.003806 -> 0.003732 (-0.92, fnd +0.049)
  LONG  ADA        $49.65  entry 0.12583 -> 0.12295 (-1.11, fnd +0.030)
  SHORT PONS       $49.65  entry 0.12409 -> 0.11663 (+3.00, fnd +0.017)
  SHORT CASHCAT    $49.65  entry 0.050594 -> 0.047553 (+3.00, fnd +0.019)
  SHORT USELESS    $49.65  entry 0.12332 -> 0.10955 (+5.57, fnd +0.027)
last trades:
  [L] SUPER      -0.83 (-1.7%)  rebalance
  [L] GALA       -2.33 (-4.7%)  rebalance
  [L] WLFI       -0.18 (-0.4%)  rebalance
  [L] AERO       +1.44 (+2.9%)  rebalance
  [S] LIT        -4.68 (-9.4%)  rebalance
  [S] ENA        -1.51 (-3.0%)  rebalance
  [S] ZRO        +0.53 (+1.1%)  rebalance

================================================================
HYPERLIQUID PERPS BOOK N: Hyperliquid Regime Z-Score (short +2.5s; long -2.8s if BTC>EMA168)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-25 17:30 UTC
================================================================
equity $531.74 (+6.3%) | cash $534.82 | open 5 | funding $-7.99 | max drawdown -3.3%
ledger reconciles: YES
closed 4 | win 4/4 (100%) | avg net +8.71% | realized $+35.13
  (n=4 < 100: forward verification in progress)
open:
  SHORT TAO        $99.14  entry 176.93 -> 176.97 (+0.06, fnd +0.083)
  SHORT CHIP       $99.34  entry 0.021012 -> 0.019346 (+7.95, fnd +0.072)
  SHORT PUMP       $105.16  entry 0.00325 -> 0.003472 (-7.13, fnd +0.048)
  LONG  ZRO        $107.19  entry 0.57901 -> 0.55648 (-4.20, fnd -0.032)
  SHORT VVV        $106.73  entry 36.718 -> 36.636 (+0.24, fnd +0.003)
last trades:
  [S] MOVE       +4.20 (+4.2%)  tp
  [L] INIT       +14.37 (+14.1%)  tp
  [S] USELESS    +12.43 (+12.4%)  tp
  [S] XMR        +4.14 (+4.2%)  time

CORESIGHT ARCHIVE (902 calls archived, 902 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             902   902     1.48x    33%     7%
tier 1                   182   182     1.50x    37%     9%
tier 2                   495   495     1.47x    30%     6%
tier 3                   167   167     1.34x    35%     8%
tier 5                    58    58     1.68x    40%     9%
bundler 0%               189   189     1.50x    37%     8%
bundler >0-20%           172   172     1.46x    31%     4%
bundler >20%             541   541     1.46x    33%     8%
smart money 0            294   294     1.50x    34%     9%
smart money 1-4          300   300     1.42x    31%     6%
smart money 5+           308   308     1.52x    34%     6%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
