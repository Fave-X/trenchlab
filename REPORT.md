# TrenchLab report

Updated: 2026-12-20 19:46 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           35707
passed SCOUT         72
  killed by SCORE    7
  killed by AUDIT    37
FINAL PASS           28

top kill reasons at first sighting (a pool can have several):
  too_young                    35039
  few_unique_buyers            33804
  liquidity_low                33118
  volume_below_liquidity       26112
  sells_dominate               10643
  wash_churn                    9979
  overheated                    3862
  missing                       1245
  too_old                        438
  coresight_call                  49

OUTCOMES (median price change from first sighting / first pass; 2302 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   28    -4.9%   -14.6%   -64.6%   -75.8%    50%
SCOUT PASS, killed later     44   +13.7%   +28.8%   -23.8%   -20.6%    61%
KILLED (tracked)           4000    +3.0%    -0.5%   -55.1%    +0.0%    24%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     125     +1.1%       -       9%
coresight_call                 48     -2.9%   +478.4%     6%
wash_churn                     15    -51.0%       -      13%
too_old                        11     -1.8%    +23.8%     0%
overheated                     11    -72.4%       -      18%
liquidity_low                   9     +0.0%    -69.7%     0%
volume_below_liquidity          7     +7.6%    -99.8%    57%
sells_dominate                  2    -48.6%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        33    -71.9%    -99.3%    61%
70-79      27    -84.2%    -75.9%    67%
60-69       8    +15.8%     -3.1%    12%
<60         4     -7.9%     +5.1%    50%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      344     +8.4%    -27.7%    -24.9%    33%
<15%      183    +22.8%     +1.5%     +3.4%    13%
15-30%      1    -31.3%    +76.0%    -44.7%     0%
30%+        7    +12.8%     +1.1%       -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      305     +4.7%     -9.7%    -12.1%    34%
<20%      203    +23.5%     -0.1%    -75.9%    17%
20%+       27    +20.2%     +1.1%       -       4%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      531    +15.0%     -7.6%    -17.7%    26%
20-40%      2   +257.5%   +257.5%       -       0%
40%+        2     +0.0%     +0.0%       -       0%
tokens analysed: 474 | helius credits today: 8345/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   28    21%    -11.4%   -12.8%   -99.2%
   -6%     20%   28    21%    -11.4%   -12.8%   -99.2%
   -6%     30%   28    14%    -13.0%   -14.6%   -99.2%
  -10%     12%   28    21%    -11.7%   -16.1%   -99.2%
  -10%     20%   28    21%    -12.7%   -18.3%   -99.2%
  -10%     30%   28    14%    -14.7%   -19.5%   -99.2%
  -15%     12%   28    21%    -12.8%   -20.3%   -99.2%
  -15%     20%   28    21%    -13.8%   -20.4%   -99.2%
  -15%     30%   28    14%    -17.0%   -21.5%   -99.2%
  -25%     12%   28    25%    -18.4%   -28.3%   -99.3%
  -25%     20%   28    25%    -22.9%   -29.7%   -99.8%
  -25%     30%   28    18%    -29.1%   -32.6%   -99.8%
  best so far: stop -6%, trail from +12% -> avg -11.4% per trade over n=28
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-18 14:50   12-18 14:50   12-20 09:30   12-20 09:30   12-20 09:40
equity                       $445.87       $442.00       $500.00       $379.33       $457.15       $455.06       $500.00       $494.32       $502.22       $491.69
return                        -10.8%        -11.6%         +0.0%        -24.1%         -8.6%         -9.0%         +0.0%         -1.1%         +0.4%         -1.7%
closed trades                     17            15             0            32             5            25             0             2             1             1
win rate                         12%           27%             -           19%            0%           24%             -            0%            0%            0%
avg net / trade               -12.4%        -16.1%             -        -17.0%        -35.2%        -15.6%             -        -15.0%        -23.1%        -26.8%
expectancy $/trade            $-3.18        $-3.87             -        $-3.77        $-8.57        $-1.97             -        $-3.75        $-5.75        $-6.70
max drawdown                  -22.5%        -16.6%          0.0%        -26.8%         -9.8%        -12.4%          0.0%         -1.6%         -1.1%         -1.8%
open now                           0             0             0             0             0             2             0             5             5             5
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $445.87 (-10.8%) | cash $445.87 | open 0 | max drawdown -22.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 17 | win 2/17 (12%) | avg net -12.4% | realized $-54.13 | expectancy $-3.18/trade
exits: stop 14, trail 3
  (n=17 < 100: noise, not evidence)
last trades:
  BAWK         $24.57 -> $20.52 (-16.5%)  stop  0.2h
  TRD          $24.37 -> $20.32 (-16.6%)  stop  0.2h
  tip          $24.17 -> $20.09 (-16.9%)  stop  1.2h
  RATTLE       $23.96 -> $20.30 (-15.3%)  stop  0.9h
  OSTR         $23.78 -> $19.50 (-18.0%)  stop  0.3h
  INSTAR       $23.78 -> $21.27 (-10.6%)  stop  0.8h
  Claudn't     $23.44 -> $23.12 (-1.4%)  trail  0.7h
  DOGEMAS      $23.42 -> $0.84 (-96.4%)  stop  0.5h
signals skipped by the sizer/risk rules: already_traded_token 68, daily_loss_limit 43, cooldown_after_loss 4, max_open_positions 2

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $442.00 (-11.6%) | cash $442.00 | open 0 | max drawdown -16.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 15 | win 4/15 (27%) | avg net -16.1% | realized $-58.00 | expectancy $-3.87/trade
exits: stop 11, trail 4
  (n=15 < 100: noise, not evidence)
last trades:
  Gem          $24.60 -> $11.36 (-53.8%)  stop  0.2h
  AgenX        $23.94 -> $10.83 (-54.8%)  stop  0.2h
  tip          $23.28 -> $20.14 (-13.5%)  stop  0.2h
  Santa        $23.13 -> $18.98 (-18.0%)  stop  0.3h
  CLAV         $22.92 -> $8.98 (-60.8%)  stop  0.2h
  SixM         $22.22 -> $19.45 (-12.5%)  stop  0.3h
  INUTILITY    $22.21 -> $24.91 (+12.2%)  trail  3.7h
  SANTABALLS   $22.08 -> $19.72 (-10.7%)  stop  1.0h
signals skipped by the sizer/risk rules: setup_rejected:few_buyers_now 34, daily_loss_limit 24, setup_rejected:lp_not_locked 14, setup_rejected:sellers_dominate_now 12, setup_rejected:dumping_now 10, setup_rejected:b_fresh 10, setup_rejected:top10_concentrated 9, setup_rejected:volume_dried_up 8, setup_rejected:unknown:lp_lock 1, cooldown_after_loss 1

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
equity $379.33 (-24.1%) | cash $379.33 | open 0 | max drawdown -26.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 32 | win 6/32 (19%) | avg net -17.0% | realized $-120.67 | expectancy $-3.77/trade
exits: stop 23, trail 8, time 1
  (n=32 < 100: noise, not evidence)
last trades:
  coal         $20.24 -> $22.17 (+9.5%)  trail  1.0h
  CATEMAS      $20.33 -> $16.52 (-18.7%)  stop  0.3h
  PIKACHU      $20.36 -> $15.80 (-22.4%)  stop  0.5h
  RATTLE       $20.14 -> $29.82 (+48.1%)  trail  1.7h
  Pincer1      $20.40 -> $14.99 (-26.5%)  stop  0.1h
  NIKUMARU     $20.13 -> $19.33 (-4.0%)  time  12.0h
  ROOTBIT      $20.09 -> $16.83 (-16.2%)  stop  0.2h
  REINAI       $19.93 -> $0.74 (-96.3%)  stop  0.2h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 44

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $457.15 (-8.6%) | cash $457.15 | open 0 | max drawdown -9.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 5 | win 0/5 (0%) | avg net -35.2% | realized $-42.85 | expectancy $-8.57/trade
exits: stop 4, trail 1
  (n=5 < 100: noise, not evidence)
last trades:
  PUSHUP98     $25.00 -> $23.92 (-4.3%)  trail  0.3h
  REVV         $24.95 -> $20.38 (-18.3%)  stop  0.2h
  PQC          $24.72 -> $20.91 (-15.4%)  stop  0.3h
  KING         $24.53 -> $14.25 (-41.9%)  stop  0.8h
  REINAI       $24.01 -> $0.90 (-96.3%)  stop  0.2h
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 63, cs_e:bundler_high 5, cs_e:unknown:lp_lock 1, cs_e:top10_high 1, cs_e:top10_concentrated 1

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $455.06 (-9.0%) | cash $428.25 | open 2 | max drawdown -12.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 25 | win 6/25 (24%) | avg net -15.6% | realized $-49.13 | expectancy $-1.97/trade
exits: stop 19, trail 6
  (n=25 < 100: noise, not evidence)
open:
  P27          cost $11.34  now $12.28 (+8.3%)  held 5.9h
  SAKURA       cost $11.28  now $14.53 (+28.8%)  held 2.4h
last trades:
  INSTAR       $12.06 -> $14.40 (+19.4%)  trail  1.3h
  BOOBILLIONS  $12.10 -> $8.70 (-28.1%)  stop  0.3h
  OSTR         $12.12 -> $9.38 (-22.6%)  stop  1.3h
  funny        $11.96 -> $7.74 (-35.3%)  stop  0.2h
  Claudn't     $11.96 -> $6.79 (-43.2%)  stop  0.2h
  SANTABALLS   $12.11 -> $9.03 (-25.4%)  stop  4.0h
  DOGEMAS      $11.64 -> $0.39 (-96.6%)  stop  0.5h
  CA           $11.36 -> $7.92 (-30.3%)  stop  0.8h
signals skipped by the sizer/risk rules: already_traded_token 177, cooldown_after_loss 5

================================================================
PAPER BOOK G: CoreSight Tier 1/5 clean (wide -25% stop, +50% trail)
  pricing: - | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
signals skipped by the sizer/risk rules: cs_g:tier_2_excluded 20, cs_g:liquidity_too_low 14, cs_g:tier_3_excluded 2

================================================================
PAPER BOOK H: Mature survivor rotation (age >= 24h, liq >= $100k, fixed TP +35%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $494.32 (-1.1%) | cash $368.21 | open 5 | max drawdown -1.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 2 | win 0/2 (0%) | avg net -15.0% | realized $-7.49 | expectancy $-3.75/trade
exits: stop 2
  (n=2 < 100: noise, not evidence)
open:
  AgenC        cost $25.00  now $24.13 (-3.5%)  held 10.3h
  TWO          cost $24.78  now $28.80 (+16.2%)  held 8.9h
  CLAUDIA      cost $24.84  now $24.08 (-3.1%)  held 8.8h
  STONK        cost $24.93  now $24.80 (-0.5%)  held 6.3h
  LAURA        cost $24.75  now $24.31 (-1.8%)  held 0.1h
last trades:
  LAMPORT      $25.00 -> $21.24 (-15.0%)  stop  1.5h
  JOB          $24.83 -> $21.10 (-15.0%)  stop  9.2h
signals skipped by the sizer/risk rules: already_traded_token 103

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $502.22 (+0.4%) | cash $369.65 | open 5 | max drawdown -1.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 0/1 (0%) | avg net -23.1% | realized $-5.75 | expectancy $-5.75/trade
exits: stop 1
  (n=1 < 100: noise, not evidence)
open:
  AgenC        cost $25.00  now $24.13 (-3.5%)  held 10.3h
  USFF         cost $25.00  now $28.89 (+15.6%)  held 10.3h
  TWO          cost $24.88  now $28.92 (+16.2%)  held 8.9h
  GTFS         cost $24.88  now $26.10 (+4.9%)  held 8.9h
  CLAUDIA      cost $24.84  now $24.54 (-1.2%)  held 6.9h
last trades:
  LAMPORT      $24.96 -> $19.21 (-23.1%)  stop  2.8h
signals skipped by the sizer/risk rules: already_traded_token 85, max_open_positions 22

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-20 09:40 UTC
================================================================
equity $491.69 (-1.7%) | cash $368.95 | open 5 | max drawdown -1.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 0/1 (0%) | avg net -26.8% | realized $-6.70 | expectancy $-6.70/trade
exits: stop 1
  (n=1 < 100: noise, not evidence)
open:
  AgenC        cost $25.00  now $23.92 (-4.3%)  held 10.1h
  JOB          cost $25.00  now $21.65 (-13.4%)  held 10.1h
  TWO          cost $24.80  now $28.83 (+16.2%)  held 8.9h
  CLAUDIA      cost $24.87  now $24.10 (-3.1%)  held 8.8h
  LAURA        cost $24.68  now $24.24 (-1.8%)  held 0.1h
last trades:
  LAMPORT      $25.00 -> $18.30 (-26.8%)  stop  3.0h
signals skipped by the sizer/risk rules: already_traded_token 119, max_open_positions 1

CORESIGHT ARCHIVE (830 calls archived, 829 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             830   829     1.46x    32%     7%
tier 1                   168   167     1.50x    36%     8%
tier 2                   451   451     1.45x    29%     6%
tier 3                   159   159     1.34x    34%     9%
tier 5                    52    52     1.70x    38%    10%
bundler 0%               174   173     1.49x    35%     8%
bundler >0-20%           162   162     1.47x    31%     4%
bundler >20%             494   494     1.43x    31%     7%
smart money 0            256   255     1.50x    33%     9%
smart money 1-4          270   270     1.40x    27%     5%
smart money 5+           304   304     1.51x    34%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
