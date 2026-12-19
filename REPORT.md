# TrenchLab report

Updated: 2026-12-19 09:12 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           24860
passed SCOUT         48
  killed by SCORE    6
  killed by AUDIT    27
FINAL PASS           15

top kill reasons at first sighting (a pool can have several):
  too_young                    24317
  few_unique_buyers            23657
  liquidity_low                22969
  volume_below_liquidity       18205
  sells_dominate                7405
  wash_churn                    6867
  overheated                    2623
  missing                        981
  too_old                        370
  coresight_call                  36

OUTCOMES (median price change from first sighting / first pass; 1528 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   15    -4.9%   -30.7%   -68.2%   -87.7%    53%
SCOUT PASS, killed later     33   +12.2%   +28.8%   -23.8%   -20.6%    61%
KILLED (tracked)           2686    +0.8%    -0.8%   -39.1%    +1.1%    24%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      65    -12.8%       -       9%
coresight_call                 35     -7.6%       -       9%
wash_churn                     13    -51.0%       -      15%
too_old                         9     +0.1%    +23.8%     0%
volume_below_liquidity          7     +7.6%    -99.8%    43%
overheated                      6    -67.5%       -      17%
liquidity_low                   5     -0.6%    -69.7%     0%
sells_dominate                  2    -48.6%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        22    -68.2%    -98.9%    59%
70-79      19    -71.8%    -87.7%    68%
60-69       4    -28.8%    -55.9%     0%
<60         3    -18.8%     +5.1%    67%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      204     +2.8%    -18.5%    -21.0%    33%
<15%      113    +20.0%     +1.3%     +1.7%    15%
15-30%      1    -31.3%    +76.0%       -       0%
30%+        5    +12.8%     +1.1%       -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      190     +0.9%     -3.9%     -1.3%    33%
<20%      114    +23.0%     -0.1%    -99.4%    18%
20%+       19    +21.0%    +16.3%       -       0%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      319     +6.8%     -2.0%     -1.7%    26%
20-40%      2   +257.5%   +257.5%       -       0%
40%+        2     +0.0%     +0.0%       -       0%
tokens analysed: 278 | helius credits today: 3358/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   15    20%     -6.3%   -14.8%   -99.2%
   -6%     20%   15    20%     -6.3%   -14.8%   -99.2%
   -6%     30%   15    13%     -8.5%   -17.7%   -99.2%
  -10%     12%   15    20%     -5.4%   -15.8%   -99.2%
  -10%     20%   15    20%     -6.7%   -17.7%   -99.2%
  -10%     30%   15    13%     -8.9%   -18.0%   -99.2%
  -15%     12%   15    20%     -7.1%   -20.5%   -99.2%
  -15%     20%   15    20%     -8.4%   -21.1%   -99.2%
  -15%     30%   15    13%    -12.8%   -22.7%   -99.2%
  -25%     12%   15    27%    -14.8%   -28.0%   -99.3%
  -25%     20%   15    27%    -21.3%   -32.9%   -99.8%
  -25%     30%   15    20%    -30.5%   -38.2%   -99.8%
  best so far: stop -10%, trail from +12% -> avg -5.4% per trade over n=15
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-18 14:50   12-18 14:50
equity                       $478.44       $458.37       $500.00       $404.76       $480.26       $463.87       $500.00
return                         -4.3%         -8.3%         +0.0%        -19.0%         -3.9%         -7.2%         +0.0%
closed trades                     12            11             0            24             4            10             0
win rate                         17%           27%             -           17%            0%           30%             -
avg net / trade                -5.7%        -15.4%             -        -17.3%        -20.0%        -30.9%             -
expectancy $/trade            $-1.73        $-3.78             -        $-3.97        $-4.94        $-3.75             -
max drawdown                  -17.1%        -13.2%          0.0%        -21.9%         -5.2%         -9.5%          0.0%
open now                           1             0             0             1             0             2             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $478.44 (-4.3%) | cash $455.26 | open 1 | max drawdown -17.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 12 | win 2/12 (17%) | avg net -5.7% | realized $-20.78 | expectancy $-1.73/trade
exits: stop 10, trail 2
  (n=12 < 100: noise, not evidence)
open:
  RATTLE       cost $23.96  now $23.18 (-3.2%)  held 0.6h
last trades:
  PUMPDOG      $27.52 -> $22.17 (-19.4%)  stop  0.2h
  BEANIE       $27.25 -> $19.87 (-27.1%)  stop  0.1h
  SI           $26.88 -> $21.03 (-21.8%)  stop  0.2h
  Gem          $26.59 -> $11.84 (-55.5%)  stop  0.2h
  DOOMSDAY     $25.85 -> $0.16 (-99.4%)  stop  0.3h
  BAWK         $24.57 -> $20.52 (-16.5%)  stop  0.2h
  TRD          $24.37 -> $20.32 (-16.6%)  stop  0.2h
  tip          $24.17 -> $20.09 (-16.9%)  stop  1.2h
signals skipped by the sizer/risk rules: already_traded_token 45, daily_loss_limit 16

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $458.37 (-8.3%) | cash $458.37 | open 0 | max drawdown -13.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 11 | win 3/11 (27%) | avg net -15.4% | realized $-41.63 | expectancy $-3.78/trade
exits: stop 8, trail 3
  (n=11 < 100: noise, not evidence)
last trades:
  QUOTA        $25.05 -> $22.06 (-11.9%)  stop  0.3h
  BEANIE       $24.90 -> $25.48 (+2.3%)  trail  0.3h
  BROKBTC      $24.93 -> $21.77 (-12.7%)  stop  0.7h
  PNUT         $24.77 -> $21.36 (-13.8%)  stop  0.5h
  Gem          $24.60 -> $11.36 (-53.8%)  stop  0.2h
  AgenX        $23.94 -> $10.83 (-54.8%)  stop  0.2h
  tip          $23.28 -> $20.14 (-13.5%)  stop  0.2h
  Santa        $23.13 -> $18.98 (-18.0%)  stop  0.3h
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
equity $404.76 (-19.0%) | cash $384.52 | open 1 | max drawdown -21.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 24 | win 4/24 (17%) | avg net -17.3% | realized $-95.24 | expectancy $-3.97/trade
exits: stop 18, trail 6
  (n=24 < 100: noise, not evidence)
open:
  coal         cost $20.24  now $20.24 (+0.0%)  held 0.0h
last trades:
  MrBeast      $23.07 -> $0.43 (-98.1%)  stop  0.2h
  PEPEMAS      $21.94 -> $18.51 (-15.6%)  stop  0.8h
  MULTIPOOL    $21.77 -> $16.50 (-24.2%)  stop  0.2h
  BAWK         $21.51 -> $20.24 (-5.9%)  trail  0.3h
  KING         $21.44 -> $12.46 (-41.9%)  stop  0.8h
  RATTLESNAKE  $21.00 -> $17.49 (-16.7%)  stop  0.2h
  Q48          $20.74 -> $12.37 (-40.4%)  stop  0.2h
  WTP          $20.82 -> $17.56 (-15.7%)  stop  5.2h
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
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 45, cs_e:bundler_high 4, cs_e:unknown:lp_lock 1, cs_e:top10_high 1, cs_e:top10_concentrated 1

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $463.87 (-7.2%) | cash $439.06 | open 2 | max drawdown -9.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 10 | win 3/10 (30%) | avg net -30.9% | realized $-37.50 | expectancy $-3.75/trade
exits: stop 7, trail 3
  (n=10 < 100: noise, not evidence)
open:
  RATTLE       cost $11.86  now $13.23 (+11.6%)  held 1.9h
  CLAV         cost $11.58  now $11.58 (+0.0%)  held 0.0h
last trades:
  SI           $12.29 -> $13.59 (+10.6%)  trail  1.0h
  2SAKURAS     $12.32 -> $5.42 (-56.0%)  stop  0.3h
  USCIT        $12.15 -> $7.32 (-39.7%)  stop  0.7h
  Jesus        $12.02 -> $6.86 (-42.9%)  stop  0.2h
  ANGELS       $12.02 -> $9.24 (-23.1%)  stop  0.7h
  tip          $11.83 -> $16.13 (+36.3%)  trail  0.8h
  Santa        $11.93 -> $8.86 (-25.7%)  stop  1.7h
  SCLAUDE      $11.80 -> $0.03 (-99.7%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 62

================================================================
PAPER BOOK G: CoreSight Tier 1/5 clean (wide -25% stop, +50% trail)
  pricing: - | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
signals skipped by the sizer/risk rules: cs_g:tier_2_excluded 8, cs_g:liquidity_too_low 7, cs_g:tier_3_excluded 1

CORESIGHT ARCHIVE (805 calls archived, 804 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             805   804     1.47x    32%     7%
tier 1                   161   161     1.51x    37%     9%
tier 2                   437   436     1.45x    29%     6%
tier 3                   158   158     1.34x    34%     9%
tier 5                    49    49     1.60x    39%    10%
bundler 0%               167   167     1.50x    37%     8%
bundler >0-20%           158   158     1.47x    31%     4%
bundler >20%             480   479     1.44x    31%     8%
smart money 0            244   244     1.51x    34%     9%
smart money 1-4          257   256     1.40x    28%     5%
smart money 5+           304   304     1.51x    34%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
