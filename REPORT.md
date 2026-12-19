# TrenchLab report

Updated: 2026-12-19 15:12 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           26787
passed SCOUT         51
  killed by SCORE    6
  killed by AUDIT    28
FINAL PASS           17

top kill reasons at first sighting (a pool can have several):
  too_young                    26227
  few_unique_buyers            25451
  liquidity_low                24773
  volume_below_liquidity       19602
  sells_dominate                7994
  wash_churn                    7402
  overheated                    2846
  missing                       1017
  too_old                        381
  coresight_call                  38

OUTCOMES (median price change from first sighting / first pass; 1678 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   17    -4.9%    -6.9%   -68.2%   -87.7%    53%
SCOUT PASS, killed later     34   +11.7%   +24.0%   -23.8%   -20.6%    65%
KILLED (tracked)           2942    +1.1%    -0.9%   -49.8%    +1.6%    24%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      78    -26.6%       -       9%
coresight_call                 37     -7.6%       -       8%
wash_churn                     13    -51.0%       -      15%
too_old                         9     +0.1%    +23.8%     0%
volume_below_liquidity          7     +7.6%    -99.8%    43%
liquidity_low                   6    +30.7%    -69.7%     0%
overheated                      6    -67.5%       -      17%
sells_dominate                  2    -48.6%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        23    -68.2%    -98.9%    65%
70-79      20    -85.4%    -87.7%    70%
60-69       5     -6.5%    -55.9%     0%
<60         3    -18.8%     +5.1%    67%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      234     +6.1%    -21.7%    -21.0%    32%
<15%      128    +22.2%     +1.0%     +1.7%    15%
15-30%      1    -31.3%    +76.0%       -       0%
30%+        5    +12.8%     +1.1%       -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      218     +1.2%     -4.0%     -1.3%    33%
<20%      130    +23.6%     -1.1%    -99.4%    18%
20%+       20    +21.0%    +16.3%       -       0%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      364     +9.7%     -3.9%     -1.7%    26%
20-40%      2   +257.5%   +257.5%       -       0%
40%+        2     +0.0%     +0.0%       -       0%
tokens analysed: 320 | helius credits today: 6055/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   17    24%     -5.4%   -13.3%   -99.2%
   -6%     20%   17    24%     -5.4%   -13.3%   -99.2%
   -6%     30%   17    18%     -7.3%   -14.8%   -99.2%
  -10%     12%   17    24%     -5.3%   -15.8%   -99.2%
  -10%     20%   17    24%     -6.9%   -17.7%   -99.2%
  -10%     30%   17    18%     -8.9%   -18.0%   -99.2%
  -15%     12%   17    24%     -7.1%   -20.5%   -99.2%
  -15%     20%   17    24%     -8.8%   -21.1%   -99.2%
  -15%     30%   17    18%    -12.6%   -22.3%   -99.2%
  -25%     12%   17    29%    -14.3%   -28.0%   -99.3%
  -25%     20%   17    29%    -21.7%   -32.9%   -99.8%
  -25%     30%   17    24%    -29.9%   -38.2%   -99.8%
  best so far: stop -10%, trail from +12% -> avg -5.3% per trade over n=17
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-18 14:50   12-18 14:50
equity                       $475.55       $444.43       $500.00       $403.93       $480.26       $453.26       $500.00
return                         -4.9%        -11.1%         +0.0%        -19.2%         -3.9%         -9.3%         +0.0%
closed trades                     13            12             0            26             4            13             0
win rate                         15%           25%             -           19%            0%           23%             -
avg net / trade                -6.5%        -19.2%             -        -16.3%        -20.0%        -29.9%             -
expectancy $/trade            $-1.88        $-4.63             -        $-3.74        $-4.94        $-3.60             -
max drawdown                  -17.4%        -15.8%          0.0%        -22.3%         -5.2%        -11.5%          0.0%
open now                           0             0             0             2             0             0             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $475.55 (-4.9%) | cash $475.55 | open 0 | max drawdown -17.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 13 | win 2/13 (15%) | avg net -6.5% | realized $-24.45 | expectancy $-1.88/trade
exits: stop 11, trail 2
  (n=13 < 100: noise, not evidence)
last trades:
  BEANIE       $27.25 -> $19.87 (-27.1%)  stop  0.1h
  SI           $26.88 -> $21.03 (-21.8%)  stop  0.2h
  Gem          $26.59 -> $11.84 (-55.5%)  stop  0.2h
  DOOMSDAY     $25.85 -> $0.16 (-99.4%)  stop  0.3h
  BAWK         $24.57 -> $20.52 (-16.5%)  stop  0.2h
  TRD          $24.37 -> $20.32 (-16.6%)  stop  0.2h
  tip          $24.17 -> $20.09 (-16.9%)  stop  1.2h
  RATTLE       $23.96 -> $20.30 (-15.3%)  stop  0.9h
signals skipped by the sizer/risk rules: already_traded_token 45, daily_loss_limit 19

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $444.43 (-11.1%) | cash $444.43 | open 0 | max drawdown -15.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 12 | win 3/12 (25%) | avg net -19.2% | realized $-55.57 | expectancy $-4.63/trade
exits: stop 9, trail 3
  (n=12 < 100: noise, not evidence)
last trades:
  BEANIE       $24.90 -> $25.48 (+2.3%)  trail  0.3h
  BROKBTC      $24.93 -> $21.77 (-12.7%)  stop  0.7h
  PNUT         $24.77 -> $21.36 (-13.8%)  stop  0.5h
  Gem          $24.60 -> $11.36 (-53.8%)  stop  0.2h
  AgenX        $23.94 -> $10.83 (-54.8%)  stop  0.2h
  tip          $23.28 -> $20.14 (-13.5%)  stop  0.2h
  Santa        $23.13 -> $18.98 (-18.0%)  stop  0.3h
  CLAV         $22.92 -> $8.98 (-60.8%)  stop  0.2h
signals skipped by the sizer/risk rules: setup_rejected:few_buyers_now 34, setup_rejected:sellers_dominate_now 12, daily_loss_limit 11, setup_rejected:b_fresh 10, setup_rejected:top10_concentrated 9, setup_rejected:lp_not_locked 8, setup_rejected:dumping_now 8, setup_rejected:volume_dried_up 6, setup_rejected:unknown:lp_lock 1, cooldown_after_loss 1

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
equity $403.93 (-19.2%) | cash $362.39 | open 2 | max drawdown -22.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 26 | win 5/26 (19%) | avg net -16.3% | realized $-97.11 | expectancy $-3.74/trade
exits: stop 19, trail 7
  (n=26 < 100: noise, not evidence)
open:
  RATTLE       cost $20.14  now $22.17 (+10.1%)  held 0.9h
  PIKACHU      cost $20.36  now $19.38 (-4.8%)  held 0.2h
last trades:
  MULTIPOOL    $21.77 -> $16.50 (-24.2%)  stop  0.2h
  BAWK         $21.51 -> $20.24 (-5.9%)  trail  0.3h
  KING         $21.44 -> $12.46 (-41.9%)  stop  0.8h
  RATTLESNAKE  $21.00 -> $17.49 (-16.7%)  stop  0.2h
  Q48          $20.74 -> $12.37 (-40.4%)  stop  0.2h
  WTP          $20.82 -> $17.56 (-15.7%)  stop  5.2h
  coal         $20.24 -> $22.17 (+9.5%)  trail  1.0h
  CATEMAS      $20.33 -> $16.52 (-18.7%)  stop  0.3h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 32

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
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 49, cs_e:bundler_high 4, cs_e:unknown:lp_lock 1, cs_e:top10_high 1, cs_e:top10_concentrated 1

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $453.26 (-9.3%) | cash $453.26 | open 0 | max drawdown -11.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 13 | win 3/13 (23%) | avg net -29.9% | realized $-46.74 | expectancy $-3.60/trade
exits: stop 10, trail 3
  (n=13 < 100: noise, not evidence)
last trades:
  Jesus        $12.02 -> $6.86 (-42.9%)  stop  0.2h
  ANGELS       $12.02 -> $9.24 (-23.1%)  stop  0.7h
  tip          $11.83 -> $16.13 (+36.3%)  trail  0.8h
  Santa        $11.93 -> $8.86 (-25.7%)  stop  1.7h
  SCLAUDE      $11.80 -> $0.03 (-99.7%)  stop  0.2h
  CLAV         $11.58 -> $8.24 (-28.9%)  stop  0.2h
  RATTLE       $11.86 -> $8.28 (-30.2%)  stop  4.5h
  SANTAMUS     $11.50 -> $9.19 (-20.1%)  stop  2.0h
signals skipped by the sizer/risk rules: already_traded_token 79, cooldown_after_loss 3

================================================================
PAPER BOOK G: CoreSight Tier 1/5 clean (wide -25% stop, +50% trail)
  pricing: - | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
signals skipped by the sizer/risk rules: cs_g:tier_2_excluded 11, cs_g:liquidity_too_low 7, cs_g:tier_3_excluded 2

CORESIGHT ARCHIVE (809 calls archived, 807 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             809   807     1.46x    32%     7%
tier 1                   161   161     1.51x    37%     9%
tier 2                   440   438     1.45x    29%     5%
tier 3                   159   159     1.34x    34%     9%
tier 5                    49    49     1.60x    39%    10%
bundler 0%               167   167     1.50x    37%     8%
bundler >0-20%           159   159     1.48x    31%     4%
bundler >20%             483   481     1.42x    31%     7%
smart money 0            245   245     1.51x    34%     9%
smart money 1-4          260   258     1.40x    28%     5%
smart money 5+           304   304     1.51x    34%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
