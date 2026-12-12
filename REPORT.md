# TrenchLab report

Updated: 2026-12-12 06:41 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           4089
passed SCOUT         14
  killed by SCORE    0
  killed by AUDIT    5
FINAL PASS           9

top kill reasons at first sighting (a pool can have several):
  too_young                     3932
  few_unique_buyers             3815
  liquidity_low                 3786
  volume_below_liquidity        2976
  sells_dominate                1258
  wash_churn                    1066
  overheated                     406
  too_old                        114
  missing                         89
  coresight_call                  14

OUTCOMES (median price change from first sighting / first pass; 166 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    9    +5.5%   -25.8%   -42.9%      -      44%
SCOUT PASS, killed later      5    +8.8%   -56.9%   -19.5%      -      60%
KILLED (tracked)            447    +0.2%    -0.7%   -10.7%      -      23%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      19    -99.5%       -      16%
coresight_call                 13    -74.6%       -      23%
wash_churn                      7    -77.3%       -      29%
too_old                         4    -15.2%       -       0%
liquidity_low                   2     -7.3%       -       0%
volume_below_liquidity          2    +41.4%       -       0%
sells_dominate                  1       -         -       0%
overheated                      1       -         -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         3    +84.7%       -      33%
70-79       8    -61.6%       -      50%
60-69       3    -40.9%       -      67%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none       57     -0.2%     -2.8%       -      25%
<15%       40    +20.6%     +0.1%       -      10%
15-30%      2     +4.6%    +13.1%       -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none       64     -0.0%     -0.2%       -      22%
<20%       34    +22.7%    +14.8%       -      12%
20%+        1     +8.7%    +24.3%       -       0%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%       99     +0.5%     -0.1%       -      18%
tokens analysed: 83 | helius credits today: 2769/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%    9    33%    -26.4%   -18.1%   -99.8%
   -6%     20%    9    33%    -30.0%   -21.0%   -99.8%
   -6%     30%    9    33%    -30.0%   -21.0%   -99.8%
  -10%     12%    9    33%    -26.4%   -18.1%   -99.8%
  -10%     20%    9    33%    -30.0%   -21.0%   -99.8%
  -10%     30%    9    33%    -30.0%   -21.0%   -99.8%
  -15%     12%    9    33%    -26.3%   -17.0%   -99.8%
  -15%     20%    9    33%    -29.9%   -21.0%   -99.8%
  -15%     30%    9    33%    -29.9%   -21.0%   -99.8%
  -25%     12%    9    33%    -24.8%    -7.6%   -99.8%
  -25%     20%    9    44%    -25.2%   -17.0%   -99.8%
  -25%     30%    9    44%    -25.2%   -17.0%   -99.8%
  best so far: stop -25%, trail from +12% -> avg -24.8% per trade over n=9
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E
started                  12-11 17:30   12-11 17:30   12-11 17:30   12-11 17:30   12-11 17:30
equity                       $461.89       $501.95       $500.00       $473.40       $550.17
return                         -7.6%         +0.4%         +0.0%         -5.3%        +10.0%
closed trades                      5             3             0             5             0
win rate                         20%           67%             -           20%             -
avg net / trade               -31.9%         +2.7%             -        -58.3%             -
expectancy $/trade            $-7.78        $+0.65             -       $-13.95             -
max drawdown                   -7.9%         -1.1%          0.0%        -16.5%         -0.4%
open now                           1             0             0             1             1
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-11 17:30 UTC
================================================================
equity $461.89 (-7.6%) | cash $436.45 | open 1 | max drawdown -7.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 5 | win 1/5 (20%) | avg net -31.9% | realized $-38.90 | expectancy $-7.78/trade
exits: stop 4, trail 1
  (n=5 < 100: noise, not evidence)
open:
  QOGE         cost $24.65  now $25.43 (+3.2%)  held 3.4h
last trades:
  PUNCH        $25.00 -> $15.46 (-38.2%)  stop  0.3h
  CALYPSO      $24.52 -> $19.65 (-19.9%)  stop  0.2h
  TA           $24.28 -> $27.87 (+14.8%)  trail  0.5h
  Calypsius    $24.46 -> $16.14 (-34.0%)  stop  0.4h
  MoonPepe     $24.08 -> $4.33 (-82.0%)  stop  0.8h
signals skipped by the sizer/risk rules: already_traded_token 29, daily_loss_limit 6, cooldown_after_loss 2, max_open_positions 1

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
equity $473.40 (-5.3%) | cash $408.72 | open 1 | max drawdown -16.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 5 | win 1/5 (20%) | avg net -58.3% | realized $-69.77 | expectancy $-13.95/trade
exits: stop 4, trail 1
  (n=5 < 100: noise, not evidence)
open:
  BEAT         cost $21.51  now $64.68 (+200.7%)  held 1.0h
last trades:
  XBOBOYCOTT   $25.00 -> $0.19 (-99.2%)  stop  0.3h
  BROS         $23.76 -> $13.23 (-44.3%)  stop  0.2h
  KEYSTONE     $23.23 -> $10.99 (-52.7%)  stop  0.2h
  FIPUNCH      $23.23 -> $0.38 (-98.4%)  stop  1.3h
  ASTRA        $21.48 -> $22.14 (+3.1%)  trail  0.8h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 9, daily_loss_limit 1

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: model | start $500.00 on 2026-12-11 17:30 UTC
================================================================
equity $550.17 (+10.0%) | cash $475.00 | open 1 | max drawdown -0.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
open:
  BEAT         cost $25.00  now $75.17 (+200.7%)  held 1.0h
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 11, cs_e:bundler_high 3, cs_e:top10_high 1

CORESIGHT ARCHIVE (774 calls archived, 773 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             774   773     1.50x    34%     8%
tier 1                   121   120     1.73x    42%     8%
tier 2                   421   421     1.48x    32%     6%
tier 3                   187   187     1.41x    33%     9%
tier 5                    45    45     1.79x    40%    11%
bundler 0%               131   130     1.66x    40%     8%
bundler >0-20%           158   158     1.43x    31%     5%
bundler >20%             485   485     1.51x    34%     8%
smart money 0            156   155     1.58x    39%     9%
smart money 1-4          245   245     1.44x    30%     6%
smart money 5+           373   373     1.56x    35%     8%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
