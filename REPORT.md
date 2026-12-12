# TrenchLab report

Updated: 2026-12-12 05:22 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           3673
passed SCOUT         12
  killed by SCORE    0
  killed by AUDIT    4
FINAL PASS           8

top kill reasons at first sighting (a pool can have several):
  too_young                     3526
  few_unique_buyers             3432
  liquidity_low                 3394
  volume_below_liquidity        2689
  sells_dominate                1155
  wash_churn                     919
  overheated                     355
  too_old                        106
  missing                         88
  coresight_call                  14

OUTCOMES (median price change from first sighting / first pass; 143 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    8    +5.5%   -12.6%   -62.3%      -      12%
SCOUT PASS, killed later      4    +1.3%   -56.9%   -19.5%      -      50%
KILLED (tracked)            401    +0.1%    -0.6%   -10.3%      -      24%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      16    -99.4%       -      19%
coresight_call                 13    -74.6%       -      23%
wash_churn                      7    -77.3%       -      29%
too_old                         4    -29.8%       -       0%
liquidity_low                   2     -7.3%       -       0%
volume_below_liquidity          2     +6.8%       -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         2    +84.7%       -      50%
70-79       7    -99.6%       -      29%
60-69       3    -40.9%       -       0%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none       49     +0.2%     -2.8%       -      20%
<15%       35    +16.3%     +0.1%       -      11%
15-30%      2     +4.6%     +1.9%       -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none       55     +0.1%     -0.1%       -      18%
<20%       30    +22.6%    +10.8%       -      13%
20%+        1     +8.7%       -         -       0%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%       86     +0.5%     -0.1%       -      16%
tokens analysed: 71 | helius credits today: 2095/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%    7    43%     -8.0%    -3.0%   -38.9%
   -6%     20%    7    43%    -12.6%   -18.1%   -38.9%
   -6%     30%    7    43%    -12.6%   -18.1%   -38.9%
  -10%     12%    7    43%     -8.0%    -3.0%   -38.9%
  -10%     20%    7    43%    -12.6%   -18.1%   -38.9%
  -10%     30%    7    43%    -12.6%   -18.1%   -38.9%
  -15%     12%    7    43%     -7.9%    -3.0%   -38.9%
  -15%     20%    7    43%    -12.4%   -17.0%   -38.9%
  -15%     30%    7    43%    -12.4%   -17.0%   -38.9%
  -25%     12%    7    43%     -6.0%    -3.0%   -38.9%
  -25%     20%    7    57%     -6.4%    +1.9%   -38.9%
  -25%     30%    7    57%     -6.4%    +1.9%   -38.9%
  best so far: stop -25%, trail from +12% -> avg -6.0% per trade over n=7
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E
started                  12-11 17:30   12-11 17:30   12-11 17:30   12-11 17:30   12-11 17:30
equity                       $484.33       $501.95       $500.00       $440.12       $500.00
return                         -3.1%         +0.4%         +0.0%        -12.0%         +0.0%
closed trades                      4             3             0             4             0
win rate                         25%           67%             -            0%             -
avg net / trade               -19.3%         +2.7%             -        -73.7%             -
expectancy $/trade            $-4.79        $+0.65             -       $-17.61             -
max drawdown                   -4.2%         -1.1%          0.0%        -16.5%          0.0%
open now                           2             0             0             1             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-11 17:30 UTC
================================================================
equity $484.33 (-3.1%) | cash $432.12 | open 2 | max drawdown -4.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 4 | win 1/4 (25%) | avg net -19.3% | realized $-19.15 | expectancy $-4.79/trade
exits: stop 3, trail 1
  (n=4 < 100: noise, not evidence)
open:
  QOGE         cost $24.65  now $25.43 (+3.2%)  held 2.0h
  MoonPepe     cost $24.08  now $26.77 (+11.2%)  held 0.7h
last trades:
  PUNCH        $25.00 -> $15.46 (-38.2%)  stop  0.3h
  CALYPSO      $24.52 -> $19.65 (-19.9%)  stop  0.2h
  TA           $24.28 -> $27.87 (+14.8%)  trail  0.5h
  Calypsius    $24.46 -> $16.14 (-34.0%)  stop  0.4h
signals skipped by the sizer/risk rules: already_traded_token 27, cooldown_after_loss 2, max_open_positions 1

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-11 17:30 UTC
================================================================
equity $501.95 (+0.4%) | cash $501.95 | open 0 | max drawdown -1.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 3 | win 2/3 (67%) | avg net +2.7% | realized $+1.95 | expectancy $+0.65/trade
exits: trail 2, stop 1
  (n=3 < 100: noise, not evidence)
last trades:
  TRUMP        $25.00 -> $20.98 (-16.1%)  stop  0.2h
  TA           $24.80 -> $25.59 (+3.2%)  trail  0.8h
  Calypsius    $24.84 -> $30.03 (+20.9%)  trail  1.0h
signals skipped by the sizer/risk rules: setup_rejected:lp_not_locked 3, setup_rejected:sellers_dominate_now 1

================================================================
PAPER BOOK C: copy-trading watched wallets (30s delay, mirror exits)
  pricing: - | start $500.00 on 2026-12-11 17:30 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)

BOOK C per wallet  (watching 3 wallets, 0 wallet trades seen)
  no copied trades yet

================================================================
PAPER BOOK D: CoreSight alerts (raw, 15m Starter delay)
  pricing: model | start $500.00 on 2026-12-11 17:30 UTC
================================================================
equity $440.12 (-12.0%) | cash $408.09 | open 1 | max drawdown -16.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 4 | win 0/4 (0%) | avg net -73.7% | realized $-70.43 | expectancy $-17.61/trade
exits: stop 4
  (n=4 < 100: noise, not evidence)
open:
  ASTRA        cost $21.48  now $32.03 (+49.1%)  held 0.7h
last trades:
  XBOBOYCOTT   $25.00 -> $0.19 (-99.2%)  stop  0.3h
  BROS         $23.76 -> $13.23 (-44.3%)  stop  0.2h
  KEYSTONE     $23.23 -> $10.99 (-52.7%)  stop  0.2h
  FIPUNCH      $23.23 -> $0.38 (-98.4%)  stop  1.3h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 9, daily_loss_limit 1

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: - | start $500.00 on 2026-12-11 17:30 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 11, cs_e:bundler_high 3, cs_e:top10_high 1

CORESIGHT ARCHIVE (773 calls archived, 773 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             773   773     1.50x    34%     8%
tier 1                   120   120     1.73x    42%     8%
tier 2                   421   421     1.48x    32%     6%
tier 3                   187   187     1.41x    33%     9%
tier 5                    45    45     1.79x    40%    11%
bundler 0%               130   130     1.66x    40%     8%
bundler >0-20%           158   158     1.43x    31%     5%
bundler >20%             485   485     1.51x    34%     8%
smart money 0            155   155     1.58x    39%     9%
smart money 1-4          245   245     1.44x    30%     6%
smart money 5+           373   373     1.56x    35%     8%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
