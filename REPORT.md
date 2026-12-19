# TrenchLab report

Updated: 2026-12-19 05:32 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           23780
passed SCOUT         47
  killed by SCORE    6
  killed by AUDIT    27
FINAL PASS           14

top kill reasons at first sighting (a pool can have several):
  too_young                    23248
  few_unique_buyers            22658
  liquidity_low                21945
  volume_below_liquidity       17409
  sells_dominate                7100
  wash_churn                    6501
  overheated                    2488
  missing                        972
  too_old                        366
  coresight_call                  36

OUTCOMES (median price change from first sighting / first pass; 1440 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   14    -3.9%   -30.7%   -63.0%   -87.7%    50%
SCOUT PASS, killed later     33   +12.2%   +28.8%   -28.8%   -20.6%    61%
KILLED (tracked)           2536    +0.8%    -0.8%   -32.1%    +1.1%    24%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      57    -12.8%       -       9%
coresight_call                 35     -3.6%       -       9%
wash_churn                     13    -51.0%       -      15%
too_old                         9     -1.7%    +23.8%     0%
volume_below_liquidity          7     -8.4%    -99.8%    43%
overheated                      6    -67.5%       -      17%
liquidity_low                   4     -0.6%    -69.7%     0%
sells_dominate                  2    -48.6%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        22    -68.2%    -98.9%    59%
70-79      19    -85.4%    -87.7%    63%
60-69       3    -28.8%    -55.9%     0%
<60         3    -18.8%     +5.1%    67%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      189     +1.2%    -20.3%    -21.7%    34%
<15%      108    +18.1%     +1.8%     +1.7%    15%
15-30%      1    -31.3%    +76.0%       -       0%
30%+        5    +12.8%     +1.1%       -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      180     +0.7%     -4.0%     -1.7%    34%
<20%      106    +22.7%     +0.0%    -99.4%    19%
20%+       17    +21.0%    +16.3%       -       0%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      299     +6.0%     -2.7%     -2.1%    27%
20-40%      2   +257.5%   +257.5%       -       0%
40%+        2     +0.0%     +0.0%       -       0%
tokens analysed: 258 | helius credits today: 2066/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   14    21%     -6.0%   -16.2%   -99.2%
   -6%     20%   14    21%     -6.0%   -16.2%   -99.2%
   -6%     30%   14    14%     -8.4%   -17.8%   -99.2%
  -10%     12%   14    21%     -5.5%   -16.8%   -99.2%
  -10%     20%   14    21%     -6.9%   -19.0%   -99.2%
  -10%     30%   14    14%     -9.2%   -19.1%   -99.2%
  -15%     12%   14    21%     -7.3%   -21.4%   -99.2%
  -15%     20%   14    21%     -8.7%   -21.7%   -99.2%
  -15%     30%   14    14%    -13.4%   -23.6%   -99.2%
  -25%     12%   14    29%    -15.5%   -30.4%   -99.3%
  -25%     20%   14    29%    -22.5%   -34.8%   -99.8%
  -25%     30%   14    21%    -32.4%   -42.3%   -99.8%
  best so far: stop -10%, trail from +12% -> avg -5.5% per trade over n=14
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-18 14:50   12-18 14:50
equity                       $479.22       $462.52       $500.00       $418.03       $480.26       $475.79       $500.00
return                         -4.2%         -7.5%         +0.0%        -16.4%         -3.9%         -4.8%         +0.0%
closed trades                     12            10             0            22             4             8             0
win rate                         17%           30%             -           18%            0%           38%             -
avg net / trade                -5.7%        -15.2%             -        -16.4%        -20.0%        -22.9%             -
expectancy $/trade            $-1.73        $-3.75             -        $-3.80        $-4.94        $-2.83             -
max drawdown                  -16.7%        -12.4%          0.0%        -20.0%         -5.2%         -7.6%          0.0%
open now                           0             1             0             1             0             1             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $479.22 (-4.2%) | cash $479.22 | open 0 | max drawdown -16.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 12 | win 2/12 (17%) | avg net -5.7% | realized $-20.78 | expectancy $-1.73/trade
exits: stop 10, trail 2
  (n=12 < 100: noise, not evidence)
last trades:
  PUMPDOG      $27.52 -> $22.17 (-19.4%)  stop  0.2h
  BEANIE       $27.25 -> $19.87 (-27.1%)  stop  0.1h
  SI           $26.88 -> $21.03 (-21.8%)  stop  0.2h
  Gem          $26.59 -> $11.84 (-55.5%)  stop  0.2h
  DOOMSDAY     $25.85 -> $0.16 (-99.4%)  stop  0.3h
  BAWK         $24.57 -> $20.52 (-16.5%)  stop  0.2h
  TRD          $24.37 -> $20.32 (-16.6%)  stop  0.2h
  tip          $24.17 -> $20.09 (-16.9%)  stop  1.2h
signals skipped by the sizer/risk rules: already_traded_token 44, daily_loss_limit 16

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $462.52 (-7.5%) | cash $439.39 | open 1 | max drawdown -12.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 10 | win 3/10 (30%) | avg net -15.2% | realized $-37.48 | expectancy $-3.75/trade
exits: stop 7, trail 3
  (n=10 < 100: noise, not evidence)
open:
  Santa        cost $23.13  now $23.13 (+0.0%)  held 0.0h
last trades:
  rock         $26.07 -> $5.74 (-78.0%)  stop  0.2h
  QUOTA        $25.05 -> $22.06 (-11.9%)  stop  0.3h
  BEANIE       $24.90 -> $25.48 (+2.3%)  trail  0.3h
  BROKBTC      $24.93 -> $21.77 (-12.7%)  stop  0.7h
  PNUT         $24.77 -> $21.36 (-13.8%)  stop  0.5h
  Gem          $24.60 -> $11.36 (-53.8%)  stop  0.2h
  AgenX        $23.94 -> $10.83 (-54.8%)  stop  0.2h
  tip          $23.28 -> $20.14 (-13.5%)  stop  0.2h
signals skipped by the sizer/risk rules: setup_rejected:few_buyers_now 34, setup_rejected:sellers_dominate_now 12, setup_rejected:b_fresh 10, setup_rejected:top10_concentrated 9, setup_rejected:lp_not_locked 8, setup_rejected:dumping_now 8, daily_loss_limit 7, setup_rejected:volume_dried_up 6, setup_rejected:unknown:lp_lock 1, cooldown_after_loss 1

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
equity $418.03 (-16.4%) | cash $395.58 | open 1 | max drawdown -20.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 22 | win 4/22 (18%) | avg net -16.4% | realized $-83.60 | expectancy $-3.80/trade
exits: stop 16, trail 6
  (n=22 < 100: noise, not evidence)
open:
  WTP          cost $20.82  now $22.46 (+7.9%)  held 1.7h
last trades:
  豆豆           $23.54 -> $18.01 (-23.5%)  stop  0.5h
  PEERSWAP     $23.48 -> $19.63 (-16.4%)  stop  0.3h
  MrBeast      $23.07 -> $0.43 (-98.1%)  stop  0.2h
  PEPEMAS      $21.94 -> $18.51 (-15.6%)  stop  0.8h
  MULTIPOOL    $21.77 -> $16.50 (-24.2%)  stop  0.2h
  BAWK         $21.51 -> $20.24 (-5.9%)  trail  0.3h
  KING         $21.44 -> $12.46 (-41.9%)  stop  0.8h
  RATTLESNAKE  $21.00 -> $17.49 (-16.7%)  stop  0.2h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 31

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $480.26 (-3.9%) | cash $480.26 | open 0 | max drawdown -5.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 4 | win 0/4 (0%) | avg net -20.0% | realized $-19.74 | expectancy $-4.94/trade
exits: stop 3, trail 1
  (n=4 < 100: noise, not evidence)
last trades:
  PUSHUP98     $25.00 -> $23.92 (-4.3%)  trail  0.3h
  REVV         $24.95 -> $20.38 (-18.3%)  stop  0.2h
  PQC          $24.72 -> $20.91 (-15.4%)  stop  0.3h
  KING         $24.53 -> $14.25 (-41.9%)  stop  0.8h
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 43, cs_e:bundler_high 4, cs_e:unknown:lp_lock 1, cs_e:top10_high 1, cs_e:top10_concentrated 1

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $475.79 (-4.8%) | cash $465.41 | open 1 | max drawdown -7.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 8 | win 3/8 (38%) | avg net -22.9% | realized $-22.66 | expectancy $-2.83/trade
exits: stop 5, trail 3
  (n=8 < 100: noise, not evidence)
open:
  Santa        cost $11.93  now $10.38 (-13.0%)  held 0.9h
last trades:
  ABTC         $12.50 -> $13.21 (+5.7%)  trail  0.6h
  CHADMAS      $12.52 -> $3.21 (-74.3%)  stop  0.2h
  SI           $12.29 -> $13.59 (+10.6%)  trail  1.0h
  2SAKURAS     $12.32 -> $5.42 (-56.0%)  stop  0.3h
  USCIT        $12.15 -> $7.32 (-39.7%)  stop  0.7h
  Jesus        $12.02 -> $6.86 (-42.9%)  stop  0.2h
  ANGELS       $12.02 -> $9.24 (-23.1%)  stop  0.7h
  tip          $11.83 -> $16.13 (+36.3%)  trail  0.8h
signals skipped by the sizer/risk rules: already_traded_token 59

================================================================
PAPER BOOK G: CoreSight Tier 1/5 clean (wide -25% stop, +50% trail)
  pricing: - | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
signals skipped by the sizer/risk rules: cs_g:tier_2_excluded 7, cs_g:liquidity_too_low 6, cs_g:tier_3_excluded 1

CORESIGHT ARCHIVE (803 calls archived, 803 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             803   803     1.46x    32%     7%
tier 1                   160   160     1.51x    37%     9%
tier 2                   436   436     1.45x    29%     6%
tier 3                   158   158     1.34x    34%     9%
tier 5                    49    49     1.60x    39%    10%
bundler 0%               166   166     1.51x    36%     8%
bundler >0-20%           158   158     1.47x    31%     4%
bundler >20%             479   479     1.42x    31%     8%
smart money 0            243   243     1.50x    34%     9%
smart money 1-4          256   256     1.40x    28%     5%
smart money 5+           304   304     1.51x    34%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
