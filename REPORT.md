# TrenchLab report

Updated: 2026-12-15 19:12 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           13840
passed SCOUT         25
  killed by SCORE    4
  killed by AUDIT    12
FINAL PASS           9

top kill reasons at first sighting (a pool can have several):
  too_young                    13427
  few_unique_buyers            13087
  liquidity_low                13063
  volume_below_liquidity       10290
  sells_dominate                4198
  wash_churn                    3526
  overheated                    1419
  too_old                        296
  missing                        226
  coresight_call                  27

OUTCOMES (median price change from first sighting / first pass; 684 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    9    -7.4%    -7.6%    -8.5%   -87.7%    56%
SCOUT PASS, killed later     16   +16.3%   +31.9%   +20.7%   +17.6%    38%
KILLED (tracked)           1426    +1.2%    -0.5%   -16.2%    -2.1%    27%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      32    -67.1%       -      12%
coresight_call                 26     -3.5%       -       8%
wash_churn                     11    -59.7%       -      27%
too_old                         7     -1.6%    -24.9%     0%
overheated                      6    -77.8%       -      83%
liquidity_low                   6     -0.1%       -      17%
volume_below_liquidity          5    +10.4%    +78.6%     0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         7     -2.8%       -      57%
70-79      10     -7.6%    -99.6%    50%
60-69       5     +6.8%    -62.6%    20%
<60         3    +16.3%    +17.6%    33%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      114     +7.8%     -8.5%     -3.7%    32%
<15%       74     +4.3%     -1.0%     -6.2%    15%
15-30%      1     -0.4%     -0.4%     -0.4%     0%
30%+        4     -0.0%    -33.1%       -      75%
bundled     n   +1h med   +4h med  +24h med   rug%
none      127     +1.5%     -1.4%     -3.9%    26%
<20%       59    +22.5%    -57.1%    +78.6%    27%
20%+        7    +31.2%  +4164.5%       -      14%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      192     +3.4%     -2.8%     -0.4%    26%
20-40%      1+915184.8%+915184.8%       -     100%
tokens analysed: 168 | helius credits today: 4354/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%    9    33%     -5.5%   -11.6%   -29.5%
   -6%     20%    9    33%     -5.5%   -11.6%   -29.5%
   -6%     30%    9    22%     -4.5%   -12.7%   -29.5%
  -10%     12%    9    33%     -6.5%   -15.0%   -29.5%
  -10%     20%    9    44%     -3.8%   -15.0%   -29.5%
  -10%     30%    9    33%     -2.8%   -17.2%   -29.5%
  -15%     12%    9    44%     -1.9%    -3.9%   -29.5%
  -15%     20%    9    56%     +0.8%    +0.1%   -29.5%
  -15%     30%    9    56%     +5.6%   +16.8%   -29.5%
  -25%     12%    9    56%     +4.0%    +0.1%   -45.5%
  -25%     20%    9    67%     +6.8%    +8.3%   -45.5%
  -25%     30%    9    67%    +11.5%   +20.7%   -45.5%
  best so far: stop -25%, trail from +30% -> avg +11.5% per trade over n=9
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E
started                  12-13 22:00   12-13 22:00   12-13 22:00   12-13 22:00   12-13 22:00
equity                       $506.99       $540.65       $500.00       $445.45       $489.53
return                         +1.4%         +8.1%         +0.0%        -10.9%         -2.1%
closed trades                      9             9             0            15             3
win rate                         44%           33%             -           20%            0%
avg net / trade                +3.2%        +18.1%             -        -18.1%        -23.3%
expectancy $/trade            $+0.78        $+4.52             -        $-4.27        $-5.75
max drawdown                   -3.8%         -7.3%          0.0%        -24.8%        -21.6%
open now                           0             0             0             3             1
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-13 22:00 UTC
================================================================
equity $506.99 (+1.4%) | cash $506.99 | open 0 | max drawdown -3.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 9 | win 4/9 (44%) | avg net +3.2% | realized $+6.99 | expectancy $+0.78/trade
exits: stop 5, trail 4
  (n=9 < 100: noise, not evidence)
last trades:
  BitDog       $25.12 -> $17.92 (-28.7%)  stop  0.2h
  Dogeball     $24.76 -> $35.96 (+45.2%)  trail  0.5h
  WEIGHTS      $25.32 -> $30.97 (+22.3%)  trail  2.0h
  SI-01        $25.60 -> $20.56 (-19.7%)  stop  0.2h
  BDOG         $25.35 -> $21.84 (-13.8%)  stop  0.3h
  BEIGHTS      $25.18 -> $22.26 (-11.6%)  stop  0.2h
  ORDYNALS     $25.18 -> $22.53 (-10.5%)  stop  0.3h
  2HEARTS      $24.90 -> $33.92 (+36.2%)  trail  1.3h
signals skipped by the sizer/risk rules: already_traded_token 58

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-13 22:00 UTC
================================================================
equity $540.65 (+8.1%) | cash $540.65 | open 0 | max drawdown -7.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 9 | win 3/9 (33%) | avg net +18.1% | realized $+40.65 | expectancy $+4.52/trade
exits: stop 5, trail 4
  (n=9 < 100: noise, not evidence)
last trades:
  Dogeball     $26.54 -> $25.70 (-3.2%)  trail  0.7h
  ORDILINK     $26.52 -> $22.90 (-13.6%)  stop  2.0h
  BDOG         $26.30 -> $20.24 (-23.0%)  stop  0.7h
  BEIGHTS      $25.99 -> $22.23 (-14.5%)  stop  0.3h
  WEIGHTS      $25.99 -> $27.08 (+4.2%)  trail  1.8h
  2HEARTS      $26.68 -> $23.76 (-10.9%)  stop  0.2h
  illusion     $25.86 -> $55.32 (+113.9%)  trail  1.0h
  HAMX         $27.19 -> $24.10 (-11.4%)  stop  0.2h
signals skipped by the sizer/risk rules: setup_rejected:lp_not_locked 65, setup_rejected:sellers_dominate_now 14, setup_rejected:dumping_now 12, max_open_positions 3, cooldown_after_loss 1

================================================================
PAPER BOOK C: copy-trading watched wallets (30s delay, mirror exits)
  pricing: - | start $500.00 on 2026-12-13 22:00 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)

BOOK C per wallet  (watching 3 wallets, 0 wallet trades seen)
  no copied trades yet

================================================================
PAPER BOOK D: CoreSight alerts (raw, 15m Starter delay)
  pricing: model | start $500.00 on 2026-12-13 22:00 UTC
================================================================
equity $445.45 (-10.9%) | cash $370.59 | open 3 | max drawdown -24.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 15 | win 3/15 (20%) | avg net -18.1% | realized $-64.01 | expectancy $-4.27/trade
exits: stop 12, trail 3
  (n=15 < 100: noise, not evidence)
open:
  VIBESCHOOL   cost $21.80  now $27.93 (+28.1%)  held 0.4h
  AVENGERS     cost $21.80  now $25.16 (+15.4%)  held 0.2h
  SKLTN        cost $21.80  now $21.77 (-0.1%)  held 0.2h
last trades:
  BOB          $22.97 -> $24.41 (+6.3%)  trail  1.0h
  NORMALFIT    $23.22 -> $19.14 (-17.6%)  stop  0.5h
  DAUNTLESS    $22.94 -> $17.85 (-22.2%)  stop  0.8h
  FAUCAT       $22.97 -> $29.64 (+29.0%)  trail  3.5h
  BTCSEAL      $23.35 -> $19.50 (-16.5%)  stop  2.5h
  i will win   $22.73 -> $15.75 (-30.7%)  stop  0.2h
  XTC          $22.38 -> $15.32 (-31.6%)  stop  0.2h
  Dogimus      $22.02 -> $17.53 (-20.4%)  stop  0.3h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 20, daily_loss_limit 2

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: model | start $500.00 on 2026-12-13 22:00 UTC
================================================================
equity $489.53 (-2.1%) | cash $458.60 | open 1 | max drawdown -21.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 3 | win 0/3 (0%) | avg net -23.3% | realized $-17.26 | expectancy $-5.75/trade
exits: stop 3
  (n=3 < 100: noise, not evidence)
open:
  VIBESCHOOL   cost $24.14  now $30.93 (+28.1%)  held 0.4h
last trades:
  DREAMOOR     $25.00 -> $19.02 (-23.9%)  stop  0.2h
  NORMALFIT    $24.70 -> $20.36 (-17.6%)  stop  0.5h
  Win          $24.48 -> $17.54 (-28.3%)  stop  0.2h
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 29, cs_e:bundler_high 4, cs_e:top10_high 3

CORESIGHT ARCHIVE (793 calls archived, 793 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             793   793     1.48x    33%     7%
tier 1                   141   141     1.65x    40%     9%
tier 2                   437   437     1.42x    29%     5%
tier 3                   167   167     1.36x    34%     9%
tier 5                    48    48     1.82x    42%    12%
bundler 0%               150   150     1.59x    38%     8%
bundler >0-20%           157   157     1.42x    30%     4%
bundler >20%             486   486     1.44x    32%     8%
smart money 0            212   212     1.50x    35%     9%
smart money 1-4          247   247     1.40x    27%     5%
smart money 5+           334   334     1.56x    35%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
