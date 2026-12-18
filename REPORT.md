# TrenchLab report

Updated: 2026-12-18 19:42 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           20786
passed SCOUT         37
  killed by SCORE    5
  killed by AUDIT    22
FINAL PASS           10

top kill reasons at first sighting (a pool can have several):
  too_young                    20294
  few_unique_buyers            19826
  liquidity_low                19125
  volume_below_liquidity       15139
  sells_dominate                6216
  wash_churn                    5620
  overheated                    2183
  missing                        891
  too_old                        346
  coresight_call                  32

OUTCOMES (median price change from first sighting / first pass; 1257 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   10   -12.1%   -26.8%   -99.2%   -87.7%    60%
SCOUT PASS, killed later     27   +10.5%   +16.1%   -32.1%   +12.3%    52%
KILLED (tracked)           2213    +0.8%    -0.5%   -13.4%    +1.6%    23%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      43     +1.1%       -       7%
coresight_call                 31     -3.6%       -      10%
wash_churn                     12    -70.8%       -      17%
too_old                         8     +0.1%    +23.8%     0%
overheated                      6       -         -      17%
liquidity_low                   4    +44.6%    -69.7%     0%
volume_below_liquidity          4     -0.4%       -      50%
sells_dominate                  2    -48.6%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        17    -80.8%       -      47%
70-79      14    -99.4%    -87.7%    71%
60-69       3    -28.8%    -55.9%     0%
<60         3    -18.8%     +5.1%    67%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      157     +0.5%    -18.1%     -1.5%    33%
<15%       88    +17.2%     +1.9%     -0.7%    14%
15-30%      1    -31.3%    +76.0%       -       0%
30%+        4    +24.6%    +64.2%       -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      154     +0.7%     -2.0%     -0.9%    32%
<20%       82    +21.4%     +0.1%    -99.4%    17%
20%+       14    +22.8%    +16.3%       -       0%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      247     +4.2%     -1.1%     -1.1%    26%
20-40%      2   +257.5%   +257.5%       -       0%
40%+        1       -         -         -       0%
tokens analysed: 210 | helius credits today: 5212/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   10    20%     -5.1%   -20.4%   -99.2%
   -6%     20%   10    20%     -5.1%   -20.4%   -99.2%
   -6%     30%   10    20%     -5.3%   -20.4%   -99.2%
  -10%     12%   10    20%     -4.3%   -20.4%   -99.2%
  -10%     20%   10    20%     -6.2%   -20.8%   -99.2%
  -10%     30%   10    20%     -6.4%   -20.8%   -99.2%
  -15%     12%   10    20%     -5.5%   -21.6%   -99.2%
  -15%     20%   10    20%     -7.3%   -21.9%   -99.2%
  -15%     30%   10    20%     -7.5%   -21.9%   -99.2%
  -25%     12%   10    30%    -13.1%   -30.4%   -99.3%
  -25%     20%   10    30%    -22.8%   -39.6%   -99.8%
  -25%     30%   10    30%    -23.0%   -39.6%   -99.8%
  best so far: stop -10%, trail from +12% -> avg -4.3% per trade over n=10
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-18 14:50   12-18 14:50
equity                       $491.40       $465.66       $500.00       $430.16       $490.54       $492.71       $500.00
return                         -1.7%         -6.9%         +0.0%        -14.0%         -1.9%         -1.5%         +0.0%
closed trades                      9             9             0            19             3             3             0
win rate                         22%           33%             -           21%            0%           67%             -
avg net / trade                -2.1%        -15.3%             -        -15.5%        -12.7%        -19.3%             -
expectancy $/trade            $-0.96        $-3.82             -        $-3.68        $-3.15        $-2.43             -
max drawdown                  -14.6%        -11.8%          0.0%        -17.0%         -3.2%         -4.3%          0.0%
open now                           0             0             0             0             0             1             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $491.40 (-1.7%) | cash $491.40 | open 0 | max drawdown -14.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 9 | win 2/9 (22%) | avg net -2.1% | realized $-8.60 | expectancy $-0.96/trade
exits: stop 7, trail 2
  (n=9 < 100: noise, not evidence)
last trades:
  DMR          $24.86 -> $27.60 (+11.0%)  trail  1.3h
  BitBalls     $24.86 -> $78.66 (+216.4%)  trail  1.2h
  Achi         $27.69 -> $24.36 (-12.0%)  stop  0.2h
  PUMPDOG      $27.52 -> $22.17 (-19.4%)  stop  0.2h
  BEANIE       $27.25 -> $19.87 (-27.1%)  stop  0.1h
  SI           $26.88 -> $21.03 (-21.8%)  stop  0.2h
  Gem          $26.59 -> $11.84 (-55.5%)  stop  0.2h
  DOOMSDAY     $25.85 -> $0.16 (-99.4%)  stop  0.3h
signals skipped by the sizer/risk rules: already_traded_token 37, daily_loss_limit 5

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $465.66 (-6.9%) | cash $465.66 | open 0 | max drawdown -11.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 9 | win 3/9 (33%) | avg net -15.3% | realized $-34.34 | expectancy $-3.82/trade
exits: stop 6, trail 3
  (n=9 < 100: noise, not evidence)
last trades:
  DMR          $25.75 -> $32.01 (+24.3%)  trail  0.7h
  rock         $26.07 -> $5.74 (-78.0%)  stop  0.2h
  QUOTA        $25.05 -> $22.06 (-11.9%)  stop  0.3h
  BEANIE       $24.90 -> $25.48 (+2.3%)  trail  0.3h
  BROKBTC      $24.93 -> $21.77 (-12.7%)  stop  0.7h
  PNUT         $24.77 -> $21.36 (-13.8%)  stop  0.5h
  Gem          $24.60 -> $11.36 (-53.8%)  stop  0.2h
  AgenX        $23.94 -> $10.83 (-54.8%)  stop  0.2h
signals skipped by the sizer/risk rules: setup_rejected:few_buyers_now 34, setup_rejected:b_fresh 10, setup_rejected:top10_concentrated 9, setup_rejected:sellers_dominate_now 9, setup_rejected:lp_not_locked 7, setup_rejected:dumping_now 7, setup_rejected:volume_dried_up 6, daily_loss_limit 4, setup_rejected:unknown:lp_lock 1, cooldown_after_loss 1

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
equity $430.16 (-14.0%) | cash $430.16 | open 0 | max drawdown -17.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 19 | win 4/19 (21%) | avg net -15.5% | realized $-69.84 | expectancy $-3.68/trade
exits: stop 14, trail 5
  (n=19 < 100: noise, not evidence)
last trades:
  Binu         $23.31 -> $17.90 (-23.2%)  stop  0.2h
  Favela       $23.78 -> $19.90 (-16.3%)  stop  8.3h
  AssCoin      $22.98 -> $34.31 (+49.3%)  trail  0.4h
  豆豆           $23.54 -> $18.01 (-23.5%)  stop  0.5h
  PEERSWAP     $23.48 -> $19.63 (-16.4%)  stop  0.3h
  MrBeast      $23.07 -> $0.43 (-98.1%)  stop  0.2h
  PEPEMAS      $21.94 -> $18.51 (-15.6%)  stop  0.8h
  MULTIPOOL    $21.77 -> $16.50 (-24.2%)  stop  0.2h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 26

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $490.54 (-1.9%) | cash $490.54 | open 0 | max drawdown -3.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 3 | win 0/3 (0%) | avg net -12.7% | realized $-9.46 | expectancy $-3.15/trade
exits: stop 2, trail 1
  (n=3 < 100: noise, not evidence)
last trades:
  PUSHUP98     $25.00 -> $23.92 (-4.3%)  trail  0.3h
  REVV         $24.95 -> $20.38 (-18.3%)  stop  0.2h
  PQC          $24.72 -> $20.91 (-15.4%)  stop  0.3h
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 36, cs_e:bundler_high 3, cs_e:unknown:lp_lock 1, cs_e:top10_high 1, cs_e:top10_concentrated 1

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $492.71 (-1.5%) | cash $480.39 | open 1 | max drawdown -4.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 3 | win 2/3 (67%) | avg net -19.3% | realized $-7.29 | expectancy $-2.43/trade
exits: trail 2, stop 1
  (n=3 < 100: noise, not evidence)
open:
  2SAKURAS     cost $12.32  now $12.32 (+0.0%)  held 0.0h
last trades:
  ABTC         $12.50 -> $13.21 (+5.7%)  trail  0.6h
  CHADMAS      $12.52 -> $3.21 (-74.3%)  stop  0.2h
  SI           $12.29 -> $13.59 (+10.6%)  trail  1.0h
signals skipped by the sizer/risk rules: already_traded_token 16

================================================================
PAPER BOOK G: CoreSight Tier 1/5 clean (wide -25% stop, +50% trail)
  pricing: - | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
signals skipped by the sizer/risk rules: cs_g:tier_2_excluded 3, cs_g:tier_3_excluded 1, cs_g:liquidity_too_low 1

CORESIGHT ARCHIVE (794 calls archived, 792 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             794   792     1.47x    32%     7%
tier 1                   155   154     1.58x    38%     9%
tier 2                   432   431     1.45x    29%     6%
tier 3                   158   158     1.34x    34%     9%
tier 5                    49    49     1.60x    39%    10%
bundler 0%               161   160     1.55x    38%     9%
bundler >0-20%           158   158     1.47x    31%     4%
bundler >20%             475   474     1.42x    31%     8%
smart money 0            236   234     1.51x    35%    10%
smart money 1-4          254   254     1.40x    28%     6%
smart money 5+           304   304     1.51x    34%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
