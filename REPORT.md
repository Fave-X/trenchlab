# TrenchLab report

Updated: 2026-12-17 21:43 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           13818
passed SCOUT         25
  killed by SCORE    4
  killed by AUDIT    14
FINAL PASS           7

top kill reasons at first sighting (a pool can have several):
  too_young                    13421
  few_unique_buyers            13225
  liquidity_low                12671
  volume_below_liquidity       10012
  sells_dominate                4178
  wash_churn                    3594
  overheated                    1410
  missing                        606
  too_old                        293
  coresight_call                  25

OUTCOMES (median price change from first sighting / first pass; 834 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    7    -8.9%    -6.0%   -54.2%   -87.7%    57%
SCOUT PASS, killed later     18   +11.3%    +7.4%   -23.8%   +12.3%    44%
KILLED (tracked)           1510    +0.4%    -0.7%    -7.8%    +2.3%    22%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
coresight_call                 25     -8.9%       -       8%
too_young                      22    -58.0%       -       9%
wash_churn                      9    -70.8%       -      22%
too_old                         6     +0.3%    +23.8%     0%
liquidity_low                   3    +44.6%       -       0%
sells_dominate                  1     +2.0%       -       0%
overheated                      1       -         -       0%
volume_below_liquidity          1     -8.4%       -     100%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        10    -96.3%       -      50%
70-79       9    -40.4%    -87.7%    67%
60-69       3    -28.8%    -55.9%     0%
<60         3    -18.8%     +5.1%    33%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      109     +0.1%     -5.7%     -0.4%    32%
<15%       50     +2.9%     +1.3%     -0.7%    20%
30%+        1    +78.6%   +127.4%       -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      110     +0.1%     -0.5%     -0.5%    30%
<20%       44    +20.0%     -2.0%       -      27%
20%+        6    +29.9%       -         -       0%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      159     +0.9%     -0.9%     -0.5%    28%
40%+        1       -         -         -       0%
tokens analysed: 128 | helius credits today: 3983/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%    7    29%    +17.8%   -13.3%   -28.0%
   -6%     20%    7    29%    +17.8%   -13.3%   -28.0%
   -6%     30%    7    29%    +17.5%   -13.3%   -28.0%
  -10%     12%    7    29%    +18.9%   -15.8%   -28.0%
  -10%     20%    7    29%    +16.2%   -20.5%   -28.0%
  -10%     30%    7    29%    +15.9%   -20.5%   -28.0%
  -15%     12%    7    29%    +17.3%   -20.5%   -28.0%
  -15%     20%    7    29%    +14.6%   -21.1%   -28.0%
  -15%     30%    7    29%    +14.3%   -21.1%   -28.0%
  -25%     12%    7    29%     +1.8%   -28.0%   -99.3%
  -25%     20%    7    29%    -12.1%   -32.9%   -99.8%
  -25%     30%    7    29%    -12.4%   -32.9%   -99.8%
  best so far: stop -10%, trail from +12% -> avg +18.9% per trade over n=7
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10
equity                       $531.83       $492.01       $500.00       $470.88       $490.54
return                         +6.4%         -1.6%         +0.0%         -5.8%         -1.9%
closed trades                      7             7             0            14             3
win rate                         29%           43%             -           29%            0%
avg net / trade               +19.4%         -4.2%             -         -8.4%        -12.7%
expectancy $/trade            $+4.55        $-1.14             -        $-2.08        $-3.15
max drawdown                   -7.6%         -6.8%          0.0%        -11.3%         -3.2%
open now                           0             0             0             0             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $531.83 (+6.4%) | cash $531.83 | open 0 | max drawdown -7.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 7 | win 2/7 (29%) | avg net +19.4% | realized $+31.83 | expectancy $+4.55/trade
exits: stop 5, trail 2
  (n=7 < 100: noise, not evidence)
last trades:
  Anthropig    $25.00 -> $22.20 (-11.2%)  stop  0.3h
  DMR          $24.86 -> $27.60 (+11.0%)  trail  1.3h
  BitBalls     $24.86 -> $78.66 (+216.4%)  trail  1.2h
  Achi         $27.69 -> $24.36 (-12.0%)  stop  0.2h
  PUMPDOG      $27.52 -> $22.17 (-19.4%)  stop  0.2h
  BEANIE       $27.25 -> $19.87 (-27.1%)  stop  0.1h
  SI           $26.88 -> $21.03 (-21.8%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 36

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $492.01 (-1.6%) | cash $492.01 | open 0 | max drawdown -6.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 7 | win 3/7 (43%) | avg net -4.2% | realized $-7.99 | expectancy $-1.14/trade
exits: stop 4, trail 3
  (n=7 < 100: noise, not evidence)
last trades:
  BitBalls     $25.00 -> $40.07 (+60.3%)  trail  2.2h
  DMR          $25.75 -> $32.01 (+24.3%)  trail  0.7h
  rock         $26.07 -> $5.74 (-78.0%)  stop  0.2h
  QUOTA        $25.05 -> $22.06 (-11.9%)  stop  0.3h
  BEANIE       $24.90 -> $25.48 (+2.3%)  trail  0.3h
  BROKBTC      $24.93 -> $21.77 (-12.7%)  stop  0.7h
  PNUT         $24.77 -> $21.36 (-13.8%)  stop  0.5h
signals skipped by the sizer/risk rules: setup_rejected:few_buyers_now 34, setup_rejected:b_fresh 10, setup_rejected:lp_not_locked 7, setup_rejected:volume_dried_up 6, setup_rejected:sellers_dominate_now 6, setup_rejected:dumping_now 5, setup_rejected:top10_concentrated 3, setup_rejected:unknown:lp_lock 1, cooldown_after_loss 1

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
equity $470.88 (-5.8%) | cash $470.88 | open 0 | max drawdown -11.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 14 | win 4/14 (29%) | avg net -8.4% | realized $-29.12 | expectancy $-2.08/trade
exits: stop 9, trail 5
  (n=14 < 100: noise, not evidence)
last trades:
  OpenNeon     $25.00 -> $17.04 (-31.8%)  stop  0.3h
  HandsOn      $24.60 -> $16.27 (-33.9%)  stop  0.1h
  REVV         $24.19 -> $19.76 (-18.3%)  stop  0.2h
  PQC          $23.97 -> $20.27 (-15.4%)  stop  0.3h
  HASHBROWN    $23.79 -> $17.01 (-28.5%)  stop  0.5h
  Binu         $23.31 -> $17.90 (-23.2%)  stop  0.2h
  Favela       $23.78 -> $19.90 (-16.3%)  stop  8.3h
  AssCoin      $22.98 -> $34.31 (+49.3%)  trail  0.4h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 21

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
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 29, cs_e:unknown:lp_lock 1, cs_e:top10_concentrated 1, cs_e:bundler_high 1

CORESIGHT ARCHIVE (780 calls archived, 780 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             780   780     1.48x    33%     7%
tier 1                   152   152     1.60x    39%    10%
tier 2                   427   427     1.45x    29%     6%
tier 3                   154   154     1.33x    33%     7%
tier 5                    47    47     1.67x    40%    11%
bundler 0%               158   158     1.59x    39%     9%
bundler >0-20%           156   156     1.46x    31%     4%
bundler >20%             466   466     1.43x    31%     7%
smart money 0            228   228     1.55x    36%    10%
smart money 1-4          248   248     1.40x    28%     5%
smart money 5+           304   304     1.51x    34%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
