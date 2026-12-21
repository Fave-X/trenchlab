# TrenchLab report

Updated: 2026-12-21 01:59 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           37669
passed SCOUT         75
  killed by SCORE    8
  killed by AUDIT    37
FINAL PASS           30

top kill reasons at first sighting (a pool can have several):
  too_young                    36971
  few_unique_buyers            35679
  liquidity_low                34968
  volume_below_liquidity       27640
  sells_dominate               11244
  wash_churn                   10481
  overheated                    4052
  missing                       1297
  too_old                        461
  coresight_call                  50

OUTCOMES (median price change from first sighting / first pass; 2397 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   30    -3.1%   -12.0%   -50.7%   -75.7%    47%
SCOUT PASS, killed later     45   +13.1%   +28.2%   -18.8%   -20.6%    62%
KILLED (tracked)           4187    +2.9%    -0.7%   -56.5%    -0.0%    25%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     133     -2.7%       -      10%
coresight_call                 49     -3.0%   +478.4%     6%
wash_churn                     17    -70.8%       -      24%
overheated                     12    -72.4%       -      17%
too_old                        11     -1.8%    +44.8%     0%
liquidity_low                   9     +0.0%    -69.7%     0%
volume_below_liquidity          7     +7.6%    -99.8%    57%
sells_dominate                  2    -48.6%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        34    -61.2%    -99.3%    62%
70-79      29    -71.8%    -75.9%    62%
60-69       8     +5.9%    -29.4%    12%
<60         4     -7.9%     +5.1%    50%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      356    +11.0%    -39.5%    -53.6%    34%
<15%      201    +21.1%     +1.1%     +4.0%    13%
15-30%      2    -15.9%    +37.7%    -44.7%     0%
30%+        7    +12.8%     +1.1%       -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      321     +4.2%     -9.7%    -17.7%    34%
<20%      217    +23.0%     -0.1%    -24.4%    18%
20%+       28    +20.2%     +1.1%       -       4%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      562    +12.8%     -5.3%    -19.0%    26%
20-40%      2   +257.5%   +257.5%       -       0%
40%+        2     +0.0%     +0.0%       -       0%
tokens analysed: 501 | helius credits today: 885/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   30    23%    -10.7%   -12.8%   -99.2%
   -6%     20%   30    23%    -10.7%   -12.8%   -99.2%
   -6%     30%   30    17%    -12.3%   -14.4%   -99.2%
  -10%     12%   30    27%    -10.9%   -16.1%   -99.2%
  -10%     20%   30    27%    -11.9%   -18.3%   -99.2%
  -10%     30%   30    17%    -14.4%   -19.5%   -99.2%
  -15%     12%   30    30%    -11.2%   -20.3%   -99.2%
  -15%     20%   30    30%    -12.2%   -20.4%   -99.2%
  -15%     30%   30    20%    -15.5%   -21.5%   -99.2%
  -25%     12%   30    33%    -16.6%   -28.3%   -99.3%
  -25%     20%   30    33%    -20.8%   -29.3%   -99.8%
  -25%     30%   30    23%    -28.0%   -32.6%   -99.8%
  best so far: stop -6%, trail from +12% -> avg -10.7% per trade over n=30
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G             H             I             J
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-18 14:50   12-18 14:50   12-20 09:30   12-20 09:30   12-20 09:40
equity                       $447.75       $442.00       $500.00       $405.55       $457.15       $430.16       $500.00       $493.98       $504.63       $487.45
return                        -10.4%        -11.6%         +0.0%        -18.9%         -8.6%        -14.0%         +0.0%         -1.2%         +0.9%         -2.5%
closed trades                     18            15             0            33             5            29             0             4             1             2
win rate                         11%           27%             -           21%            0%           21%             -           25%            0%            0%
avg net / trade               -12.4%        -16.1%             -        -12.3%        -35.2%        -20.3%             -         -2.0%        -23.1%        -23.5%
expectancy $/trade            $-3.17        $-3.87             -        $-2.86        $-8.57        $-2.47             -        $-0.50        $-5.75        $-5.87
max drawdown                  -23.1%        -16.6%          0.0%        -27.0%         -9.8%        -16.9%          0.0%         -2.7%         -1.5%         -3.3%
open now                           1             0             0             0             0             2             0             3             5             5
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $447.75 (-10.4%) | cash $420.76 | open 1 | max drawdown -23.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 18 | win 2/18 (11%) | avg net -12.4% | realized $-57.10 | expectancy $-3.17/trade
exits: stop 15, trail 3
  (n=18 < 100: noise, not evidence)
open:
  SCLAUDE      cost $22.14  now $26.99 (+21.9%)  held 0.2h
last trades:
  TRD          $24.37 -> $20.32 (-16.6%)  stop  0.2h
  tip          $24.17 -> $20.09 (-16.9%)  stop  1.2h
  RATTLE       $23.96 -> $20.30 (-15.3%)  stop  0.9h
  OSTR         $23.78 -> $19.50 (-18.0%)  stop  0.3h
  INSTAR       $23.78 -> $21.27 (-10.6%)  stop  0.8h
  Claudn't     $23.44 -> $23.12 (-1.4%)  trail  0.7h
  DOGEMAS      $23.42 -> $0.84 (-96.4%)  stop  0.5h
  Dariowa      $22.29 -> $19.32 (-13.3%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 73, daily_loss_limit 50, cooldown_after_loss 4, max_open_positions 2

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
equity $405.55 (-18.9%) | cash $405.55 | open 0 | max drawdown -27.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 33 | win 7/33 (21%) | avg net -12.3% | realized $-94.45 | expectancy $-2.86/trade
exits: stop 23, trail 9, time 1
  (n=33 < 100: noise, not evidence)
last trades:
  CATEMAS      $20.33 -> $16.52 (-18.7%)  stop  0.3h
  PIKACHU      $20.36 -> $15.80 (-22.4%)  stop  0.5h
  RATTLE       $20.14 -> $29.82 (+48.1%)  trail  1.7h
  Pincer1      $20.40 -> $14.99 (-26.5%)  stop  0.1h
  NIKUMARU     $20.13 -> $19.33 (-4.0%)  time  12.0h
  ROOTBIT      $20.09 -> $16.83 (-16.2%)  stop  0.2h
  REINAI       $19.93 -> $0.74 (-96.3%)  stop  0.2h
  Hoppy        $18.97 -> $45.19 (+138.2%)  trail  1.2h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 48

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
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 67, cs_e:bundler_high 6, cs_e:unknown:lp_lock 1, cs_e:top10_high 1, cs_e:top10_concentrated 1

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $430.16 (-14.0%) | cash $406.02 | open 2 | max drawdown -16.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 29 | win 6/29 (21%) | avg net -20.3% | realized $-71.62 | expectancy $-2.47/trade
exits: stop 23, trail 6
  (n=29 < 100: noise, not evidence)
open:
  SAKURA       cost $11.28  now $11.15 (-1.1%)  held 8.7h
  Dariowa      cost $11.08  now $12.98 (+17.1%)  held 1.5h
last trades:
  Claudn't     $11.96 -> $6.79 (-43.2%)  stop  0.2h
  SANTABALLS   $12.11 -> $9.03 (-25.4%)  stop  4.0h
  DOGEMAS      $11.64 -> $0.39 (-96.6%)  stop  0.5h
  CA           $11.36 -> $7.92 (-30.3%)  stop  0.8h
  GOOSE        $11.29 -> $5.45 (-51.7%)  stop  0.2h
  SixM         $11.28 -> $8.69 (-23.0%)  stop  0.3h
  P27          $11.34 -> $0.00 (-100.0%)  stop  11.3h
  SCLAUDE      $11.08 -> $8.37 (-24.5%)  stop  0.6h
signals skipped by the sizer/risk rules: already_traded_token 221, cooldown_after_loss 13

================================================================
PAPER BOOK G: CoreSight Tier 1/5 clean (wide -25% stop, +50% trail)
  pricing: - | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
signals skipped by the sizer/risk rules: cs_g:tier_2_excluded 23, cs_g:liquidity_too_low 16, cs_g:tier_3_excluded 2

================================================================
PAPER BOOK H: Mature survivor rotation (age >= 24h, liq >= $100k, fixed TP +35%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $493.98 (-1.2%) | cash $423.21 | open 3 | max drawdown -2.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 4 | win 1/4 (25%) | avg net -2.0% | realized $-2.02 | expectancy $-0.50/trade
exits: stop 3, tp 1
  (n=4 < 100: noise, not evidence)
open:
  AgenC        cost $25.00  now $22.87 (-8.5%)  held 16.5h
  CLAUDIA      cost $24.84  now $23.66 (-4.8%)  held 15.0h
  STONK        cost $24.93  now $24.24 (-2.8%)  held 12.5h
last trades:
  LAMPORT      $25.00 -> $21.24 (-15.0%)  stop  1.5h
  JOB          $24.83 -> $21.10 (-15.0%)  stop  9.2h
  LAURA        $24.75 -> $20.93 (-15.4%)  stop  3.3h
  TWO          $24.78 -> $34.08 (+37.5%)  tp  12.3h
signals skipped by the sizer/risk rules: already_traded_token 155, max_open_positions 6

================================================================
PAPER BOOK I: Organic buyer breadth (age >= 12h, buyers >= 100, fixed TP +40%)
  pricing: model | start $500.00 on 2026-12-20 09:30 UTC
================================================================
equity $504.63 (+0.9%) | cash $369.65 | open 5 | max drawdown -1.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 0/1 (0%) | avg net -23.1% | realized $-5.75 | expectancy $-5.75/trade
exits: stop 1
  (n=1 < 100: noise, not evidence)
open:
  AgenC        cost $25.00  now $22.87 (-8.5%)  held 16.5h
  USFF         cost $25.00  now $31.20 (+24.8%)  held 16.5h
  TWO          cost $24.88  now $30.11 (+21.0%)  held 15.2h
  GTFS         cost $24.88  now $26.70 (+7.3%)  held 15.2h
  CLAUDIA      cost $24.84  now $24.11 (-2.9%)  held 13.1h
last trades:
  LAMPORT      $24.96 -> $19.21 (-23.1%)  stop  2.8h
signals skipped by the sizer/risk rules: already_traded_token 123, max_open_positions 37

================================================================
PAPER BOOK J: Midcap sweet-spot ($1M-$20M FDV, age >= 24h, fixed TP +45%)
  pricing: model | start $500.00 on 2026-12-20 09:40 UTC
================================================================
equity $487.45 (-2.5%) | cash $364.64 | open 5 | max drawdown -3.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 2 | win 0/2 (0%) | avg net -23.5% | realized $-11.74 | expectancy $-5.87/trade
exits: stop 2
  (n=2 < 100: noise, not evidence)
open:
  AgenC        cost $25.00  now $22.67 (-9.3%)  held 16.3h
  TWO          cost $24.80  now $30.02 (+21.0%)  held 15.2h
  CLAUDIA      cost $24.87  now $23.69 (-4.8%)  held 15.0h
  LAURA        cost $24.68  now $23.28 (-5.7%)  held 6.4h
  CATE         cost $24.27  now $23.16 (-4.6%)  held 5.0h
last trades:
  LAMPORT      $25.00 -> $18.30 (-26.8%)  stop  3.0h
  JOB          $25.00 -> $19.96 (-20.2%)  stop  11.2h
signals skipped by the sizer/risk rules: already_traded_token 186, max_open_positions 3

CORESIGHT ARCHIVE (837 calls archived, 837 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             837   837     1.46x    32%     7%
tier 1                   171   171     1.49x    35%     8%
tier 2                   455   455     1.46x    29%     5%
tier 3                   159   159     1.34x    34%     9%
tier 5                    52    52     1.71x    40%    10%
bundler 0%               177   177     1.49x    34%     8%
bundler >0-20%           162   162     1.47x    31%     4%
bundler >20%             498   498     1.44x    31%     7%
smart money 0            262   262     1.49x    33%     9%
smart money 1-4          270   270     1.40x    28%     5%
smart money 5+           305   305     1.52x    34%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
