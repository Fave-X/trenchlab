# TrenchLab report

Updated: 2026-12-12 13:32 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           6104
passed SCOUT         18
  killed by SCORE    0
  killed by AUDIT    7
FINAL PASS           11

top kill reasons at first sighting (a pool can have several):
  too_young                     5915
  liquidity_low                 5690
  few_unique_buyers             5686
  volume_below_liquidity        4431
  sells_dominate                1842
  wash_churn                    1578
  overheated                     619
  too_old                        134
  missing                        106
  coresight_call                  19

OUTCOMES (median price change from first sighting / first pass; 281 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   11    +3.9%   -12.6%   -42.9%      -      36%
SCOUT PASS, killed later      7    +8.8%   +11.6%   -12.4%      -      43%
KILLED (tracked)            674    +0.1%    -1.8%   -27.5%      -      27%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      33    -48.5%       -      12%
coresight_call                 18    -63.1%       -      17%
wash_churn                      8    -77.3%       -      38%
too_old                         4    -15.2%       -       0%
liquidity_low                   2     -7.3%       -       0%
volume_below_liquidity          2    +41.4%       -       0%
overheated                      2    -99.9%       -     100%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         3     -7.1%       -      33%
70-79      10    -14.5%       -      40%
60-69       5    -40.9%       -      40%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none       82     +0.4%     -5.3%       -      24%
<15%       59    +21.3%     +0.8%       -      12%
15-30%      2     +4.2%     +1.9%       -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none       85     +0.3%     -0.2%       -      21%
<20%       53    +22.4%    +10.8%       -      13%
20%+        5    -44.5%    -42.4%       -      40%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      143     +3.0%     -0.1%       -      19%
tokens analysed: 125 | helius credits today: 5532/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   10    40%     -0.7%   -10.5%   -99.8%
   -6%     20%   10    40%     -3.9%   -19.5%   -99.8%
   -6%     30%   10    40%     -3.9%   -19.5%   -99.8%
  -10%     12%   10    40%     -0.7%   -10.5%   -99.8%
  -10%     20%   10    40%     -3.9%   -19.5%   -99.8%
  -10%     30%   10    40%     -3.9%   -19.5%   -99.8%
  -15%     12%   10    40%     -0.6%   -10.0%   -99.8%
  -15%     20%   10    40%     -3.8%   -19.0%   -99.8%
  -15%     30%   10    40%     -3.8%   -19.0%   -99.8%
  -25%     12%   10    40%     +0.7%    -5.3%   -99.8%
  -25%     20%   10    50%     +0.4%    -7.6%   -99.8%
  -25%     30%   10    50%     +0.4%    -7.6%   -99.8%
  best so far: stop -25%, trail from +12% -> avg +0.7% per trade over n=10
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E
started                  12-11 17:30   12-11 17:30   12-11 17:30   12-11 17:30   12-11 17:30
equity                       $461.89       $503.98       $500.00       $448.58       $536.07
return                         -7.6%         +0.8%         +0.0%        -10.3%         +7.2%
closed trades                      5             6             0             8             1
win rate                         20%           67%             -           25%          100%
avg net / trade               -31.9%         +2.7%             -        -24.2%       +144.3%
expectancy $/trade            $-7.78        $+0.66             -        $-6.17       $+36.07
max drawdown                   -7.9%         -1.6%          0.0%        -16.5%         -2.9%
open now                           1             0             0             1             0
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
  QOGE         cost $24.65  now $25.43 (+3.2%)  held 10.2h
last trades:
  PUNCH        $25.00 -> $15.46 (-38.2%)  stop  0.3h
  CALYPSO      $24.52 -> $19.65 (-19.9%)  stop  0.2h
  TA           $24.28 -> $27.87 (+14.8%)  trail  0.5h
  Calypsius    $24.46 -> $16.14 (-34.0%)  stop  0.4h
  MoonPepe     $24.08 -> $4.33 (-82.0%)  stop  0.8h
signals skipped by the sizer/risk rules: already_traded_token 29, daily_loss_limit 24, cooldown_after_loss 2, max_open_positions 1

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-11 17:30 UTC
================================================================
equity $503.98 (+0.8%) | cash $503.98 | open 0 | max drawdown -1.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 6 | win 4/6 (67%) | avg net +2.7% | realized $+3.98 | expectancy $+0.66/trade
exits: trail 4, stop 2
  (n=6 < 100: noise, not evidence)
last trades:
  TRUMP        $25.00 -> $20.98 (-16.1%)  stop  0.2h
  TA           $24.80 -> $25.59 (+3.2%)  trail  0.8h
  Calypsius    $24.84 -> $30.03 (+20.9%)  trail  1.0h
  BEAT         $25.10 -> $26.22 (+4.5%)  trail  1.2h
  CALYPSO      $25.39 -> $29.76 (+17.2%)  trail  1.5h
  ASTRA        $25.37 -> $21.90 (-13.7%)  stop  0.2h
signals skipped by the sizer/risk rules: setup_rejected:sellers_dominate_now 8, setup_rejected:lp_not_locked 3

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
equity $448.58 (-10.3%) | cash $428.14 | open 1 | max drawdown -16.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 8 | win 2/8 (25%) | avg net -24.2% | realized $-49.33 | expectancy $-6.17/trade
exits: stop 6, trail 2
  (n=8 < 100: noise, not evidence)
open:
  WIPEOUT      cost $22.53  now $20.44 (-9.3%)  held 0.2h
last trades:
  XBOBOYCOTT   $25.00 -> $0.19 (-99.2%)  stop  0.3h
  BROS         $23.76 -> $13.23 (-44.3%)  stop  0.2h
  KEYSTONE     $23.23 -> $10.99 (-52.7%)  stop  0.2h
  FIPUNCH      $23.23 -> $0.38 (-98.4%)  stop  1.3h
  ASTRA        $21.48 -> $22.14 (+3.1%)  trail  0.8h
  BEAT         $21.51 -> $52.54 (+144.3%)  trail  1.2h
  MM           $23.06 -> $16.29 (-29.4%)  stop  0.2h
  ignite       $22.72 -> $18.90 (-16.8%)  stop  0.7h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 13, daily_loss_limit 1

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: model | start $500.00 on 2026-12-11 17:30 UTC
================================================================
equity $536.07 (+7.2%) | cash $536.07 | open 0 | max drawdown -2.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 1/1 (100%) | avg net +144.3% | realized $+36.07 | expectancy $+36.07/trade
exits: trail 1
  (n=1 < 100: noise, not evidence)
last trades:
  BEAT         $25.00 -> $61.07 (+144.3%)  trail  1.2h
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 18, cs_e:bundler_high 3, cs_e:top10_high 1

CORESIGHT ARCHIVE (783 calls archived, 780 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             783   780     1.50x    34%     8%
tier 1                   122   121     1.75x    42%     9%
tier 2                   428   426     1.48x    32%     6%
tier 3                   187   187     1.41x    33%     9%
tier 5                    46    46     1.73x    39%    11%
bundler 0%               132   131     1.68x    40%     8%
bundler >0-20%           159   159     1.42x    31%     5%
bundler >20%             492   490     1.50x    33%     8%
smart money 0            162   159     1.58x    39%     9%
smart money 1-4          248   248     1.43x    29%     6%
smart money 5+           373   373     1.56x    35%     8%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
