# TrenchLab report

Updated: 2026-12-29 15:32 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           101088
passed SCOUT         233
  killed by SCORE    29
  killed by AUDIT    105
FINAL PASS           99

top kill reasons at first sighting (a pool can have several):
  too_young                    99539
  few_unique_buyers            96235
  liquidity_low                93897
  volume_below_liquidity       75675
  sells_dominate               29519
  wash_churn                   29167
  overheated                   10749
  missing                       3442
  too_old                        924
  coresight_call                  84

OUTCOMES (median price change from first sighting / first pass; 6423 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   99    -1.3%    -9.4%   -40.0%   -81.5%    59%
SCOUT PASS, killed later    134   +12.0%   +24.5%    -0.4%   -20.6%    56%
KILLED (tracked)          11348    +1.7%    -0.4%   -63.0%    -1.2%    27%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     327     +0.0%    -39.2%    15%
coresight_call                 83    -16.5%   +478.4%     5%
wash_churn                     77     +0.0%       -      18%
overheated                     28    -33.7%       -      36%
liquidity_low                  23     +0.0%    -48.1%    30%
too_old                        22     -1.5%     +2.8%     5%
volume_below_liquidity          9    +11.0%    -17.1%    56%
sells_dominate                  4    -48.6%       -      25%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+       117    -53.5%    -99.5%    64%
70-79      86    -20.5%    -77.2%    53%
60-69      20     -4.8%    -55.8%    40%
<60        10    -12.0%    -53.6%    40%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none     1039     +1.3%     -7.6%    -72.1%    33%
<15%      543     +5.3%     +0.8%     -1.3%    16%
15-30%      9     -0.5%     -0.5%    +11.5%    33%
30%+       19     +7.5%     -0.4%     -0.2%     5%
bundled     n   +1h med   +4h med  +24h med   rug%
none      882     +1.0%     -4.1%    -45.6%    34%
<20%      644     +2.5%     -0.1%    -85.8%    19%
20%+       84    +34.6%     +6.2%       -       8%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%     1601     +2.1%     -1.7%    -53.3%    27%
20-40%      4    +42.3%   +146.3%       -      50%
40%+        5     +0.0%     +0.0%    +86.1%    20%
tokens analysed: 1230 | helius credits today: 4984/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   99    27%     -6.6%   -13.0%   -99.7%
   -6%     20%   99    27%     -6.9%   -13.6%   -99.7%
   -6%     30%   99    24%     -7.8%   -14.3%   -99.7%
  -10%     12%   99    29%     -5.7%   -14.8%   -99.7%
  -10%     20%   99    30%     -6.2%   -16.4%   -99.7%
  -10%     30%   99    26%     -7.9%   -17.6%   -99.7%
  -15%     12%   99    31%     -6.4%   -16.9%   -99.7%
  -15%     20%   99    33%     -7.9%   -19.6%   -99.7%
  -15%     30%   99    28%    -11.2%   -21.3%   -99.8%
  -25%     12%   99    33%     -8.4%   -10.5%   -99.7%
  -25%     20%   99    36%    -11.8%   -28.2%   -99.8%
  -25%     30%   99    31%    -17.0%   -29.3%   -99.8%
  best so far: stop -10%, trail from +12% -> avg -5.7% per trade over n=99
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J             K             L
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-18 14:50   12-18 14:50   12-20 09:30   12-20 09:30   12-20 09:40   12-22 13:00   12-22 13:00
equity                       $382.50       $360.45       $500.00       $312.77       $407.39       $329.33       $485.67       $410.11       $359.73       $452.24       $447.39       $258.67
return                        -23.5%        -27.9%         +0.0%        -37.4%        -18.5%        -34.1%         -2.9%        -18.0%        -28.1%         -9.6%        -10.5%        -48.3%
closed trades                     69            50             0            60            14           128             5            40            44            28            22            58
win rate                         23%           24%             -           20%            0%           27%           20%           20%           30%           18%           27%           26%
avg net / trade                -7.1%        -12.8%             -        -15.3%        -28.9%        -12.4%        -28.9%         -9.7%        -14.1%         -7.1%        -11.0%        -21.8%
expectancy $/trade            $-1.70        $-2.79             -        $-3.12        $-6.62        $-1.33        $-2.87        $-2.22        $-3.12        $-1.74        $-2.63        $-4.16
max drawdown                  -33.5%        -33.7%          0.0%        -40.1%        -19.6%        -36.1%         -4.2%        -18.3%        -31.1%        -10.3%        -12.5%        -49.2%
open now                           0             0             0             0             0             1             0             1             3             1             2             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $382.50 (-23.5%) | cash $382.50 | open 0 | max drawdown -33.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 69 | win 16/69 (23%) | avg net -7.1% | realized $-117.50 | expectancy $-1.70/trade
exits: stop 51, trail 18
  (n=69 < 100: noise, not evidence)
last trades:
  2027         $20.67 -> $25.34 (+22.6%)  trail  0.7h
  WAR          $20.97 -> $2.90 (-86.2%)  stop  0.2h
  ASC          $20.90 -> $18.59 (-11.0%)  stop  1.2h
  CI           $19.88 -> $16.71 (-15.9%)  stop  0.5h
  NIFE         $19.72 -> $16.83 (-14.7%)  stop  0.1h
  warcoin      $19.72 -> $17.14 (-13.1%)  stop  0.1h
  SI           $19.45 -> $16.14 (-17.0%)  stop  0.5h
  FIDEL        $19.28 -> $16.08 (-16.6%)  stop  0.3h
signals skipped by the sizer/risk rules: already_traded_token 452, daily_loss_limit 198, cooldown_after_loss 13, max_open_positions 3

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $360.45 (-27.9%) | cash $360.45 | open 0 | max drawdown -33.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 50 | win 12/50 (24%) | avg net -12.8% | realized $-139.55 | expectancy $-2.79/trade
exits: stop 36, trail 14
  (n=50 < 100: noise, not evidence)
last trades:
  MEOWZILLA    $17.51 -> $20.55 (+17.4%)  trail  1.8h
  NIFE         $18.81 -> $16.50 (-12.3%)  stop  0.2h
  warcoin      $18.70 -> $20.22 (+8.2%)  trail  0.8h
  SUCHIR       $18.77 -> $15.34 (-18.2%)  stop  0.2h
  FIDEL        $18.60 -> $12.00 (-35.5%)  stop  0.2h
  SI           $18.27 -> $18.23 (-0.2%)  trail  1.0h
  Anthropig    $18.27 -> $11.27 (-38.3%)  stop  0.3h
  QUANT        $18.27 -> $20.33 (+11.3%)  trail  1.2h
signals skipped by the sizer/risk rules: setup_rejected:lp_not_locked 143, setup_rejected:few_buyers_now 105, daily_loss_limit 63, setup_rejected:dumping_now 57, setup_rejected:sellers_dominate_now 51, setup_rejected:top10_concentrated 36, setup_rejected:volume_dried_up 12, setup_rejected:b_fresh 10, setup_rejected:rc_danger:Symbol Mismatch 5, setup_rejected:b_bundled 4, cooldown_after_loss 4, setup_rejected:rc_danger:Creator history of rugged tokens 2, setup_rejected:unknown:lp_lock 1, setup_rejected:rc_danger:Top 10 holders high ownership 1, already_traded_token 1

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
equity $329.33 (-34.1%) | cash $320.58 | open 1 | max drawdown -36.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 128 | win 35/128 (27%) | avg net -12.4% | realized $-170.42 | expectancy $-1.33/trade
exits: stop 91, trail 36, time 1
open:
  FIDEL        cost $9.00  now $8.75 (-2.8%)  held 6.5h
last trades:
  CI           $9.24 -> $6.09 (-34.1%)  stop  0.7h
  SUCHIR       $9.15 -> $7.15 (-21.9%)  stop  0.3h
  WOJAK27      $9.16 -> $6.90 (-24.7%)  stop  1.7h
  SI           $9.06 -> $6.82 (-24.7%)  stop  1.3h
  USFF         $9.01 -> $0.00 (-100.0%)  stop  0.3h
  UGR          $9.01 -> $0.00 (-100.0%)  stop  0.3h
  WLCCC        $9.02 -> $0.52 (-94.2%)  stop  5.5h
  Max          $8.37 -> $4.49 (-46.3%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 1290, cooldown_after_loss 39, max_open_positions 1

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
equity $410.11 (-18.0%) | cash $390.69 | open 1 | max drawdown -18.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 40 | win 8/40 (20%) | avg net -9.7% | realized $-88.75 | expectancy $-2.22/trade
exits: stop 22, time 13, tp 5
  (n=40 < 100: noise, not evidence)
open:
  Buttcoin     cost $20.56  now $19.42 (-5.5%)  held 1.5h
last trades:
  FCR          $23.02 -> $0.00 (-100.0%)  stop  1.5h
  OpiumBird    $21.74 -> $17.33 (-20.3%)  stop  10.0h
  LOOKSMAX     $21.82 -> $17.64 (-19.1%)  stop  0.2h
  UGR          $23.59 -> $31.90 (+35.2%)  tp  19.0h
  MEOWZILLA    $21.58 -> $17.68 (-18.1%)  stop  2.7h
  2027         $21.37 -> $17.75 (-16.9%)  stop  0.2h
  DOF          $21.39 -> $8.61 (-59.8%)  stop  2.0h
  PAID         $22.03 -> $19.98 (-9.3%)  time  36.0h
signals skipped by the sizer/risk rules: already_traded_token 2030, max_open_positions 20

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $359.73 (-28.1%) | cash $306.87 | open 3 | max drawdown -31.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 44 | win 13/44 (30%) | avg net -14.1% | realized $-137.24 | expectancy $-3.12/trade
exits: stop 22, time 14, tp 8
  (n=44 < 100: noise, not evidence)
open:
  LMAO!        cost $18.55  now $17.06 (-8.0%)  held 14.2h
  QI           cost $18.52  now $16.46 (-11.1%)  held 12.7h
  UGR          cost $18.82  now $19.34 (+2.8%)  held 8.0h
last trades:
  LOOKSMAX     $18.00 -> $13.82 (-23.2%)  stop  0.3h
  Punch        $17.79 -> $13.82 (-22.3%)  stop  1.3h
  MEOWZILLA    $17.58 -> $25.34 (+44.1%)  tp  1.8h
  DOF          $17.96 -> $28.13 (+56.6%)  tp  2.3h
  PAID         $18.07 -> $15.69 (-13.2%)  time  24.2h
  2027         $18.49 -> $26.18 (+41.6%)  tp  2.2h
  USFF         $18.84 -> $0.00 (-100.0%)  stop  1.7h
  USOV         $17.94 -> $23.10 (+28.8%)  time  24.2h
signals skipped by the sizer/risk rules: already_traded_token 1396, max_open_positions 48

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-20 09:40 UTC
================================================================
equity $452.24 (-9.6%) | cash $428.01 | open 1 | max drawdown -10.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 28 | win 5/28 (18%) | avg net -7.1% | realized $-48.79 | expectancy $-1.74/trade
exits: stop 18, time 6, tp 4
  (n=28 < 100: noise, not evidence)
open:
  WOJAK        cost $23.20  now $24.23 (+4.4%)  held 17.7h
last trades:
  Buttcoin     $24.25 -> $22.07 (-9.0%)  time  36.0h
  $1           $24.57 -> $19.40 (-21.0%)  stop  2.5h
  PRECIOUS     $24.17 -> $13.27 (-45.1%)  stop  0.2h
  Pilly        $24.31 -> $19.24 (-20.9%)  stop  10.0h
  OpiumBird    $23.51 -> $18.75 (-20.3%)  stop  10.0h
  MEOWZILLA    $23.27 -> $18.52 (-20.4%)  stop  6.7h
  2027         $22.97 -> $18.06 (-21.4%)  stop  3.0h
  Punch        $22.78 -> $18.21 (-20.1%)  stop  4.8h
signals skipped by the sizer/risk rules: already_traded_token 1570, max_open_positions 9

================================================================
PAPER BOOK K: Donchian 6h breakout (age >= 24h, anti-staircase, BE+trail)
  pricing: model | start $500.00 on 2026-12-22 13:00 UTC
================================================================
equity $447.39 (-10.5%) | cash $397.94 | open 2 | max drawdown -12.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 22 | win 6/22 (27%) | avg net -11.0% | realized $-57.87 | expectancy $-2.63/trade
exits: stop 14, time 5, trail 2, breakeven 1
  (n=22 < 100: noise, not evidence)
open:
  2027         cost $22.11  now $29.11 (+31.7%)  held 2.7h
  AgenC        cost $22.08  now $20.34 (-7.9%)  held 0.9h
last trades:
  baton        $24.57 -> $19.65 (-20.0%)  stop  31.2h
  fone         $24.38 -> $22.70 (-6.9%)  time  36.2h
  $1           $23.22 -> $18.57 (-20.0%)  stop  7.3h
  OpiumBird    $23.06 -> $29.75 (+29.0%)  trail  18.4h
  Punch        $23.32 -> $18.29 (-21.6%)  stop  34.3h
  UGR          $23.32 -> $4.33 (-81.5%)  stop  14.8h
  MEOWZILLA    $22.36 -> $17.63 (-21.1%)  stop  2.7h
  TROLL        $23.40 -> $25.82 (+10.3%)  time  36.2h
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
signals skipped by the sizer/risk rules: already_traded_token 403, daily_loss_limit 3

================================================================
HYPERLIQUID PERPS BOOK M: Hyperliquid Funding Carry (5L/5S dollar-neutral, 48h rebal)
  pricing: live Hyperliquid mark (0.06%/side) | start $500.00 on 2026-12-25 17:30 UTC
================================================================
equity $495.58 (-0.9%) | cash $492.14 | open 10 | funding $+16.95 | max drawdown -4.7%
ledger reconciles: YES
closed 7 | win 2/7 (29%) | avg net -2.16% | realized $-7.56
  (n=7 < 100: forward verification in progress)
open:
  LONG  INIT       $50.00  entry 0.24626 -> 0.20795 (+6.05, fnd +13.825)
  SHORT PUMP       $50.00  entry 0.003099 -> 0.003409 (-4.94, fnd +0.065)
  SHORT ZEC        $50.00  entry 798.06 -> 835.8 (-2.31, fnd +0.054)
  LONG  BIGTIME    $49.65  entry 0.004902 -> 0.004288 (-4.42, fnd +1.798)
  LONG  ONDO       $49.65  entry 0.15379 -> 0.14622 (-2.42, fnd +0.028)
  LONG  kPEPE      $49.65  entry 0.003806 -> 0.003751 (-0.64, fnd +0.075)
  LONG  ADA        $49.65  entry 0.12583 -> 0.12255 (-1.25, fnd +0.048)
  SHORT PONS       $49.65  entry 0.12409 -> 0.11658 (+3.03, fnd +0.025)
  SHORT CASHCAT    $49.65  entry 0.050594 -> 0.045775 (+4.76, fnd +0.028)
  SHORT USELESS    $49.65  entry 0.12332 -> 0.10957 (+5.57, fnd +0.036)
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
equity $539.12 (+7.8%) | cash $542.65 | open 5 | funding $-7.35 | max drawdown -5.2%
ledger reconciles: YES
closed 8 | win 7/8 (88%) | avg net +5.34% | realized $+42.97
  (n=8 < 100: forward verification in progress)
open:
  SHORT PUMP       $105.16  entry 0.00325 -> 0.003409 (-5.08, fnd +0.068)
  SHORT VVV        $106.73  entry 36.718 -> 37.025 (-0.87, fnd +0.023)
  SHORT CC         $106.80  entry 0.095098 -> 0.095021 (+0.09, fnd +0.007)
  SHORT BANANA     $106.93  entry 3.2731 -> 3.2102 (+2.05, fnd -0.009)
  SHORT ZEC        $106.72  entry 837.93 -> 835.8 (+0.27, fnd +0.001)
last trades:
  [S] MOVE       +4.20 (+4.2%)  tp
  [L] INIT       +14.37 (+14.1%)  tp
  [S] USELESS    +12.43 (+12.4%)  tp
  [S] XMR        +4.14 (+4.2%)  time
  [S] TAO        +0.49 (+0.5%)  time
  [L] INIT       +13.74 (+13.0%)  tp
  [L] ZRO        -11.53 (-10.8%)  stop
  [S] CHIP       +5.14 (+5.2%)  time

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
