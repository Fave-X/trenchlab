# TrenchLab report

Updated: 2026-12-18 04:42 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           16122
passed SCOUT         29
  killed by SCORE    4
  killed by AUDIT    16
FINAL PASS           9

top kill reasons at first sighting (a pool can have several):
  too_young                    15698
  few_unique_buyers            15432
  liquidity_low                14797
  volume_below_liquidity       11750
  sells_dominate                4919
  wash_churn                    4249
  overheated                    1665
  missing                        713
  too_old                        309
  coresight_call                  26

OUTCOMES (median price change from first sighting / first pass; 960 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    9   -12.1%   -26.8%   -54.2%   -87.7%    56%
SCOUT PASS, killed later     20   +10.5%    +7.4%   -32.1%   +12.3%    50%
KILLED (tracked)           1723    +0.5%    -1.0%   -10.3%    +2.3%    23%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
coresight_call                 26     -2.7%       -       8%
too_young                      26    -58.0%       -       8%
wash_churn                     11    -70.8%       -      18%
too_old                         6     +0.3%    +23.8%     0%
volume_below_liquidity          4     -0.4%       -      25%
liquidity_low                   3    +44.6%       -       0%
sells_dominate                  2    -48.6%       -      50%
overheated                      1       -         -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        11    -96.3%       -      45%
70-79      12    -99.4%    -87.7%    67%
60-69       3    -28.8%    -55.9%     0%
<60         3    -18.8%     +5.1%    67%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      120     -0.0%     -9.7%     -0.4%    34%
<15%       64     +7.3%     +1.3%     -0.7%    17%
30%+        1    +78.6%   +127.4%       -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      121     +0.1%     -1.4%     -0.5%    32%
<20%       58    +20.0%     -2.0%       -      22%
20%+        6    +29.9%       -         -       0%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      184     +0.9%     -1.5%     -0.5%    28%
40%+        1       -         -         -       0%
tokens analysed: 150 | helius credits today: 1249/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%    8    25%     +8.6%   -16.9%   -56.0%
   -6%     20%    8    25%     +8.6%   -16.9%   -56.0%
   -6%     30%    8    25%     +8.3%   -16.9%   -56.0%
  -10%     12%    8    25%     +9.5%   -18.2%   -56.0%
  -10%     20%    8    25%     +7.2%   -20.8%   -56.0%
  -10%     30%    8    25%     +6.9%   -20.8%   -56.0%
  -15%     12%    8    25%     +8.1%   -21.6%   -56.0%
  -15%     20%    8    25%     +5.8%   -21.9%   -56.0%
  -15%     30%    8    25%     +5.5%   -21.9%   -56.0%
  -25%     12%    8    25%     -5.4%   -30.4%   -99.3%
  -25%     20%    8    25%    -17.6%   -39.6%   -99.8%
  -25%     30%    8    25%    -17.9%   -39.6%   -99.8%
  best so far: stop -10%, trail from +12% -> avg +9.5% per trade over n=8
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10
equity                       $517.09       $465.66       $500.00       $470.88       $490.54
return                         +3.4%         -6.9%         +0.0%         -5.8%         -1.9%
closed trades                      8             9             0            14             3
win rate                         25%           33%             -           29%            0%
avg net / trade               +10.1%        -15.3%             -         -8.4%        -12.7%
expectancy $/trade            $+2.14        $-3.82             -        $-2.08        $-3.15
max drawdown                  -10.2%        -11.8%          0.0%        -11.3%         -3.2%
open now                           1             0             0             0             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $517.09 (+3.4%) | cash $491.24 | open 1 | max drawdown -10.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 8 | win 2/8 (25%) | avg net +10.1% | realized $+17.09 | expectancy $+2.14/trade
exits: stop 6, trail 2
  (n=8 < 100: noise, not evidence)
open:
  DOOMSDAY     cost $25.85  now $25.85 (+0.0%)  held 0.0h
last trades:
  Anthropig    $25.00 -> $22.20 (-11.2%)  stop  0.3h
  DMR          $24.86 -> $27.60 (+11.0%)  trail  1.3h
  BitBalls     $24.86 -> $78.66 (+216.4%)  trail  1.2h
  Achi         $27.69 -> $24.36 (-12.0%)  stop  0.2h
  PUMPDOG      $27.52 -> $22.17 (-19.4%)  stop  0.2h
  BEANIE       $27.25 -> $19.87 (-27.1%)  stop  0.1h
  SI           $26.88 -> $21.03 (-21.8%)  stop  0.2h
  Gem          $26.59 -> $11.84 (-55.5%)  stop  0.2h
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
signals skipped by the sizer/risk rules: cs:liquidity_too_low 22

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
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 30, cs_e:unknown:lp_lock 1, cs_e:top10_concentrated 1, cs_e:bundler_high 1

CORESIGHT ARCHIVE (784 calls archived, 784 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             784   784     1.48x    32%     7%
tier 1                   154   154     1.58x    38%     9%
tier 2                   428   428     1.45x    29%     6%
tier 3                   155   155     1.34x    33%     8%
tier 5                    47    47     1.67x    40%    11%
bundler 0%               160   160     1.55x    38%     9%
bundler >0-20%           157   157     1.46x    31%     4%
bundler >20%             467   467     1.44x    31%     7%
smart money 0            230   230     1.51x    35%    10%
smart money 1-4          250   250     1.40x    28%     5%
smart money 5+           304   304     1.51x    34%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
