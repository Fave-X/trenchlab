# TrenchLab report

Updated: 2026-12-20 03:52 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           30802
passed SCOUT         63
  killed by SCORE    7
  killed by AUDIT    32
FINAL PASS           24

top kill reasons at first sighting (a pool can have several):
  too_young                    30204
  few_unique_buyers            29212
  liquidity_low                28535
  volume_below_liquidity       22514
  sells_dominate                9228
  wash_churn                    8458
  overheated                    3313
  missing                       1133
  too_old                        402
  coresight_call                  43

OUTCOMES (median price change from first sighting / first pass; 1872 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   24    -8.2%   -12.0%   -54.2%   -75.9%    46%
SCOUT PASS, killed later     39   +13.0%   +29.7%   -18.8%   -20.6%    56%
KILLED (tracked)           3378    +1.6%    -0.9%   -55.0%    +1.0%    24%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      90    -26.6%       -       9%
coresight_call                 42     -3.6%   +478.4%     7%
wash_churn                     13    -51.0%       -      15%
too_old                        11     -0.9%    +23.8%     0%
overheated                      8    -67.5%       -      12%
volume_below_liquidity          7     +7.6%    -99.8%    57%
liquidity_low                   6    +15.4%    -69.7%     0%
sells_dominate                  2    -48.6%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        27    -54.2%    -99.3%    56%
70-79      25    -68.2%    -75.8%    64%
60-69       7    +15.8%    -55.9%     0%
<60         4     -7.9%     +5.1%    50%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      276     +6.9%    -26.6%    -24.7%    34%
<15%      146    +22.8%     +1.3%     -0.1%    14%
15-30%      1    -31.3%    +76.0%    -44.7%     0%
30%+        5    +12.8%     +1.1%       -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      249     +1.2%     -8.6%    -17.7%    34%
<20%      159    +24.2%     -5.2%    -75.9%    19%
20%+       20    +21.0%    +16.3%       -       0%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      424    +11.5%     -7.9%    -21.0%    27%
20-40%      2   +257.5%   +257.5%       -       0%
40%+        2     +0.0%     +0.0%       -       0%
tokens analysed: 379 | helius credits today: 1397/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   23    22%     -9.0%   -14.8%   -99.2%
   -6%     20%   23    22%     -9.0%   -14.8%   -99.2%
   -6%     30%   23    17%    -10.5%   -17.7%   -99.2%
  -10%     12%   23    22%     -9.4%   -17.7%   -99.2%
  -10%     20%   23    22%    -10.7%   -20.0%   -99.2%
  -10%     30%   23    17%    -12.1%   -20.0%   -99.2%
  -15%     12%   23    22%    -10.8%   -20.5%   -99.2%
  -15%     20%   23    22%    -12.0%   -21.1%   -99.2%
  -15%     30%   23    17%    -14.9%   -22.3%   -99.2%
  -25%     12%   23    26%    -17.6%   -29.4%   -99.3%
  -25%     20%   23    26%    -23.1%   -30.3%   -99.8%
  -25%     30%   23    22%    -29.1%   -32.9%   -99.8%
  best so far: stop -6%, trail from +12% -> avg -9.0% per trade over n=23
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-18 14:50   12-18 14:50
equity                       $468.77       $447.86       $500.00       $401.78       $480.26       $468.12       $500.00
return                         -6.2%        -10.4%         +0.0%        -19.6%         -3.9%         -6.4%         +0.0%
closed trades                     15            13             0            29             4            22             0
win rate                         13%           23%             -           21%            0%           27%             -
avg net / trade                -7.5%        -18.7%             -        -14.7%        -20.0%        -10.8%             -
expectancy $/trade            $-2.08        $-4.49             -        $-3.36        $-4.94        $-1.43             -
max drawdown                  -18.6%        -16.6%          0.0%        -22.5%         -5.2%        -11.5%          0.0%
open now                           1             2             0             1             0             1             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $468.77 (-6.2%) | cash $445.33 | open 1 | max drawdown -18.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 15 | win 2/15 (13%) | avg net -7.5% | realized $-31.23 | expectancy $-2.08/trade
exits: stop 13, trail 2
  (n=15 < 100: noise, not evidence)
open:
  Claudn't     cost $23.44  now $23.44 (+0.0%)  held 0.0h
last trades:
  Gem          $26.59 -> $11.84 (-55.5%)  stop  0.2h
  DOOMSDAY     $25.85 -> $0.16 (-99.4%)  stop  0.3h
  BAWK         $24.57 -> $20.52 (-16.5%)  stop  0.2h
  TRD          $24.37 -> $20.32 (-16.6%)  stop  0.2h
  tip          $24.17 -> $20.09 (-16.9%)  stop  1.2h
  RATTLE       $23.96 -> $20.30 (-15.3%)  stop  0.9h
  OSTR         $23.78 -> $19.50 (-18.0%)  stop  0.3h
  INSTAR       $23.78 -> $21.27 (-10.6%)  stop  0.8h
signals skipped by the sizer/risk rules: already_traded_token 54, daily_loss_limit 34, cooldown_after_loss 4, max_open_positions 2

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $447.86 (-10.4%) | cash $397.37 | open 2 | max drawdown -16.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 13 | win 3/13 (23%) | avg net -18.7% | realized $-58.34 | expectancy $-4.49/trade
exits: stop 10, trail 3
  (n=13 < 100: noise, not evidence)
open:
  INUTILITY    cost $22.21  now $29.61 (+33.3%)  held 3.5h
  SANTABALLS   cost $22.08  now $20.89 (-5.4%)  held 0.9h
last trades:
  BROKBTC      $24.93 -> $21.77 (-12.7%)  stop  0.7h
  PNUT         $24.77 -> $21.36 (-13.8%)  stop  0.5h
  Gem          $24.60 -> $11.36 (-53.8%)  stop  0.2h
  AgenX        $23.94 -> $10.83 (-54.8%)  stop  0.2h
  tip          $23.28 -> $20.14 (-13.5%)  stop  0.2h
  Santa        $23.13 -> $18.98 (-18.0%)  stop  0.3h
  CLAV         $22.92 -> $8.98 (-60.8%)  stop  0.2h
  SixM         $22.22 -> $19.45 (-12.5%)  stop  0.3h
signals skipped by the sizer/risk rules: setup_rejected:few_buyers_now 34, daily_loss_limit 24, setup_rejected:sellers_dominate_now 12, setup_rejected:lp_not_locked 11, setup_rejected:dumping_now 10, setup_rejected:b_fresh 10, setup_rejected:top10_concentrated 9, setup_rejected:volume_dried_up 6, setup_rejected:unknown:lp_lock 1, cooldown_after_loss 1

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
equity $401.78 (-19.6%) | cash $382.46 | open 1 | max drawdown -22.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 29 | win 6/29 (21%) | avg net -14.7% | realized $-97.41 | expectancy $-3.36/trade
exits: stop 21, trail 8
  (n=29 < 100: noise, not evidence)
open:
  NIKUMARU     cost $20.13  now $19.32 (-4.0%)  held 1.0h
last trades:
  RATTLESNAKE  $21.00 -> $17.49 (-16.7%)  stop  0.2h
  Q48          $20.74 -> $12.37 (-40.4%)  stop  0.2h
  WTP          $20.82 -> $17.56 (-15.7%)  stop  5.2h
  coal         $20.24 -> $22.17 (+9.5%)  trail  1.0h
  CATEMAS      $20.33 -> $16.52 (-18.7%)  stop  0.3h
  PIKACHU      $20.36 -> $15.80 (-22.4%)  stop  0.5h
  RATTLE       $20.14 -> $29.82 (+48.1%)  trail  1.7h
  Pincer1      $20.40 -> $14.99 (-26.5%)  stop  0.1h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 38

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
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 56, cs_e:bundler_high 5, cs_e:unknown:lp_lock 1, cs_e:top10_high 1, cs_e:top10_concentrated 1

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $468.12 (-6.4%) | cash $456.53 | open 1 | max drawdown -11.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 22 | win 6/22 (27%) | avg net -10.8% | realized $-31.36 | expectancy $-1.43/trade
exits: stop 16, trail 6
  (n=22 < 100: noise, not evidence)
open:
  SANTABALLS   cost $12.11  now $11.59 (-4.3%)  held 3.5h
last trades:
  PUMPTRACK    $11.33 -> $45.45 (+301.2%)  trail  1.2h
  LAMPORT      $11.55 -> $20.82 (+80.3%)  trail  1.5h
  DECLAUDE     $12.11 -> $9.46 (-21.8%)  stop  0.7h
  INSTAR       $12.06 -> $14.40 (+19.4%)  trail  1.3h
  BOOBILLIONS  $12.10 -> $8.70 (-28.1%)  stop  0.3h
  OSTR         $12.12 -> $9.38 (-22.6%)  stop  1.3h
  funny        $11.96 -> $7.74 (-35.3%)  stop  0.2h
  Claudn't     $11.96 -> $6.79 (-43.2%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 128, cooldown_after_loss 5

================================================================
PAPER BOOK G: CoreSight Tier 1/5 clean (wide -25% stop, +50% trail)
  pricing: - | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
signals skipped by the sizer/risk rules: cs_g:tier_2_excluded 13, cs_g:liquidity_too_low 13, cs_g:tier_3_excluded 2

CORESIGHT ARCHIVE (818 calls archived, 818 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             818   818     1.45x    32%     7%
tier 1                   167   167     1.50x    36%     8%
tier 2                   442   442     1.45x    29%     6%
tier 3                   159   159     1.34x    34%     9%
tier 5                    50    50     1.56x    38%    10%
bundler 0%               173   173     1.49x    35%     8%
bundler >0-20%           159   159     1.46x    31%     4%
bundler >20%             486   486     1.42x    31%     8%
smart money 0            251   251     1.50x    33%    10%
smart money 1-4          263   263     1.40x    28%     5%
smart money 5+           304   304     1.51x    34%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
