# TrenchLab report

Updated: 2026-12-18 10:52 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           18058
passed SCOUT         32
  killed by SCORE    5
  killed by AUDIT    18
FINAL PASS           9

top kill reasons at first sighting (a pool can have several):
  too_young                    17612
  few_unique_buyers            17258
  liquidity_low                16619
  volume_below_liquidity       13195
  sells_dominate                5479
  wash_churn                    4867
  overheated                    1886
  missing                        766
  too_old                        319
  coresight_call                  28

OUTCOMES (median price change from first sighting / first pass; 1083 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    9   -15.3%   -47.5%   -99.2%   -87.7%    67%
SCOUT PASS, killed later     23   +10.5%    +7.8%   -32.1%   +12.3%    57%
KILLED (tracked)           1910    +0.8%    -0.5%   -12.2%    +2.3%    23%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      34    -26.6%       -       9%
coresight_call                 28     -2.7%       -       7%
wash_churn                     11    -70.8%       -      18%
too_old                         6     +0.3%    +23.8%     0%
overheated                      4       -         -       0%
volume_below_liquidity          4     -0.4%       -      50%
liquidity_low                   3    +44.6%       -       0%
sells_dominate                  2    -48.6%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        14    -93.5%       -      50%
70-79      12    -99.4%    -87.7%    83%
60-69       3    -28.8%    -55.9%     0%
<60         3    -18.8%     +5.1%    67%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      140     +0.7%     -9.7%     -0.9%    34%
<15%       76     +7.4%     +1.7%     -0.7%    16%
30%+        3     +1.1%    +14.0%       -      33%
bundled     n   +1h med   +4h med  +24h med   rug%
none      139     +0.4%     -1.7%     -0.9%    33%
<20%       70    +20.0%     +0.1%       -      20%
20%+       10    +26.2%    +31.4%       -       0%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      215     +2.0%     -1.4%     -0.9%    27%
20-40%      1   +257.5%       -         -       0%
40%+        3    -23.6%    -10.9%       -      33%
tokens analysed: 179 | helius credits today: 3039/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%    9    22%     -3.4%   -20.5%   -99.2%
   -6%     20%    9    22%     -3.4%   -20.5%   -99.2%
   -6%     30%    9    22%     -3.6%   -20.5%   -99.2%
  -10%     12%    9    22%     -2.6%   -20.5%   -99.2%
  -10%     20%    9    22%     -4.7%   -21.1%   -99.2%
  -10%     30%    9    22%     -4.9%   -21.1%   -99.2%
  -15%     12%    9    22%     -3.8%   -22.7%   -99.2%
  -15%     20%    9    22%     -5.9%   -22.7%   -99.2%
  -15%     30%    9    22%     -6.1%   -22.7%   -99.2%
  -25%     12%    9    22%    -15.9%   -32.9%   -99.3%
  -25%     20%    9    22%    -26.7%   -46.4%   -99.8%
  -25%     30%    9    22%    -26.9%   -46.4%   -99.8%
  best so far: stop -10%, trail from +12% -> avg -2.6% per trade over n=9
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10
equity                       $491.40       $465.66       $500.00       $467.93       $490.54
return                         -1.7%         -6.9%         +0.0%         -6.4%         -1.9%
closed trades                      9             9             0            14             3
win rate                         22%           33%             -           29%            0%
avg net / trade                -2.1%        -15.3%             -         -8.4%        -12.7%
expectancy $/trade            $-0.96        $-3.82             -        $-2.08        $-3.15
max drawdown                  -14.6%        -11.8%          0.0%        -11.3%         -3.2%
open now                           0             0             0             2             0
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
signals skipped by the sizer/risk rules: already_traded_token 37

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
signals skipped by the sizer/risk rules: setup_rejected:few_buyers_now 34, setup_rejected:b_fresh 10, setup_rejected:lp_not_locked 7, setup_rejected:volume_dried_up 6, setup_rejected:sellers_dominate_now 6, setup_rejected:dumping_now 6, setup_rejected:top10_concentrated 3, setup_rejected:unknown:lp_lock 1, daily_loss_limit 1, cooldown_after_loss 1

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
equity $467.93 (-6.4%) | cash $423.86 | open 2 | max drawdown -11.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 14 | win 4/14 (29%) | avg net -8.4% | realized $-29.12 | expectancy $-2.08/trade
exits: stop 9, trail 5
  (n=14 < 100: noise, not evidence)
open:
  豆豆           cost $23.54  now $20.59 (-12.5%)  held 0.4h
  PEERSWAP     cost $23.48  now $23.48 (+0.0%)  held 0.0h
last trades:
  OpenNeon     $25.00 -> $17.04 (-31.8%)  stop  0.3h
  HandsOn      $24.60 -> $16.27 (-33.9%)  stop  0.1h
  REVV         $24.19 -> $19.76 (-18.3%)  stop  0.2h
  PQC          $23.97 -> $20.27 (-15.4%)  stop  0.3h
  HASHBROWN    $23.79 -> $17.01 (-28.5%)  stop  0.5h
  Binu         $23.31 -> $17.90 (-23.2%)  stop  0.2h
  Favela       $23.78 -> $19.90 (-16.3%)  stop  8.3h
  AssCoin      $22.98 -> $34.31 (+49.3%)  trail  0.4h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 23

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
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 32, cs_e:bundler_high 2, cs_e:unknown:lp_lock 1, cs_e:top10_concentrated 1

CORESIGHT ARCHIVE (787 calls archived, 785 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             787   785     1.48x    32%     7%
tier 1                   154   154     1.58x    38%     9%
tier 2                   429   429     1.45x    29%     6%
tier 3                   156   155     1.34x    33%     8%
tier 5                    48    47     1.67x    40%    11%
bundler 0%               160   160     1.55x    38%     9%
bundler >0-20%           157   157     1.46x    31%     4%
bundler >20%             470   468     1.44x    31%     7%
smart money 0            231   231     1.51x    35%    10%
smart money 1-4          252   250     1.40x    28%     5%
smart money 5+           304   304     1.51x    34%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
