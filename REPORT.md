# TrenchLab report

Updated: 2026-12-12 03:22 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           3083
passed SCOUT         10
  killed by SCORE    0
  killed by AUDIT    4
FINAL PASS           6

top kill reasons at first sighting (a pool can have several):
  too_young                     2954
  few_unique_buyers             2883
  liquidity_low                 2841
  volume_below_liquidity        2262
  sells_dominate                 986
  wash_churn                     744
  overheated                     295
  too_old                         93
  missing                         83
  coresight_call                  10

OUTCOMES (median price change from first sighting / first pass; 113 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    6    +0.9%   -23.0%   -62.3%      -      17%
SCOUT PASS, killed later      4    +1.3%   -15.0%   -19.5%      -      25%
KILLED (tracked)            331    +0.0%    -1.2%   -10.1%      -      23%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      12    -99.4%       -      25%
coresight_call                 10    -74.6%       -      20%
wash_churn                      7    -77.3%       -      29%
too_old                         4    -29.8%       -       0%
liquidity_low                   2     -7.3%       -       0%
volume_below_liquidity          2     +6.8%       -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         2    +84.7%       -       0%
70-79       5    -99.6%       -      40%
60-69       3    -40.9%       -       0%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none       40     +0.2%     -0.8%       -      18%
<15%       30     +1.1%     -0.1%       -      10%
15-30%      1     +0.4%     +1.9%       -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none       45     -0.0%     -0.1%       -      16%
<20%       26    +22.4%     +6.8%       -      12%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%       71     +0.4%     -0.1%       -      14%
tokens analysed: 57 | helius credits today: 1051/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%    5    20%    -13.6%   -18.1%   -38.9%
   -6%     20%    5    20%    -13.6%   -18.1%   -38.9%
   -6%     30%    5    20%    -13.6%   -18.1%   -38.9%
  -10%     12%    5    20%    -13.6%   -18.1%   -38.9%
  -10%     20%    5    20%    -13.6%   -18.1%   -38.9%
  -10%     30%    5    20%    -13.6%   -18.1%   -38.9%
  -15%     12%    5    20%    -13.3%   -17.0%   -38.9%
  -15%     20%    5    20%    -13.3%   -17.0%   -38.9%
  -15%     30%    5    20%    -13.3%   -17.0%   -38.9%
  -25%     12%    5    20%    -10.7%    -7.6%   -38.9%
  -25%     20%    5    40%     -4.9%    -3.0%   -38.9%
  -25%     30%    5    40%     -4.9%    -3.0%   -38.9%
  best so far: stop -25%, trail from +20% -> avg -4.9% per trade over n=5
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E
started                  12-11 17:30   12-11 17:30   12-11 17:30   12-11 17:30   12-11 17:30
equity                       $488.76       $496.77       $500.00       $429.57       $500.00
return                         -2.2%         -0.6%         +0.0%        -14.1%         +0.0%
closed trades                      3             2             0             4             0
win rate                         33%           50%             -            0%             -
avg net / trade               -14.4%         -6.5%             -        -73.7%             -
expectancy $/trade            $-3.61        $-1.62             -       $-17.61             -
max drawdown                   -3.2%         -1.1%          0.0%        -16.5%          0.0%
open now                           2             0             0             0             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-11 17:30 UTC
================================================================
equity $488.76 (-2.2%) | cash $440.07 | open 2 | max drawdown -3.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 3 | win 1/3 (33%) | avg net -14.4% | realized $-10.82 | expectancy $-3.61/trade
exits: stop 2, trail 1
  (n=3 < 100: noise, not evidence)
open:
  Calypsius    cost $24.46  now $24.04 (-1.7%)  held 0.4h
  QOGE         cost $24.65  now $24.65 (+0.0%)  held 0.0h
last trades:
  PUNCH        $25.00 -> $15.46 (-38.2%)  stop  0.3h
  CALYPSO      $24.52 -> $19.65 (-19.9%)  stop  0.2h
  TA           $24.28 -> $27.87 (+14.8%)  trail  0.5h
signals skipped by the sizer/risk rules: already_traded_token 16, cooldown_after_loss 2

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-11 17:30 UTC
================================================================
equity $496.77 (-0.6%) | cash $496.77 | open 0 | max drawdown -1.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 2 | win 1/2 (50%) | avg net -6.5% | realized $-3.23 | expectancy $-1.62/trade
exits: stop 1, trail 1
  (n=2 < 100: noise, not evidence)
last trades:
  TRUMP        $25.00 -> $20.98 (-16.1%)  stop  0.2h
  TA           $24.80 -> $25.59 (+3.2%)  trail  0.8h
signals skipped by the sizer/risk rules: setup_rejected:lp_not_locked 3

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
equity $429.57 (-14.1%) | cash $429.57 | open 0 | max drawdown -16.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 4 | win 0/4 (0%) | avg net -73.7% | realized $-70.43 | expectancy $-17.61/trade
exits: stop 4
  (n=4 < 100: noise, not evidence)
last trades:
  XBOBOYCOTT   $25.00 -> $0.19 (-99.2%)  stop  0.3h
  BROS         $23.76 -> $13.23 (-44.3%)  stop  0.2h
  KEYSTONE     $23.23 -> $10.99 (-52.7%)  stop  0.2h
  FIPUNCH      $23.23 -> $0.38 (-98.4%)  stop  1.3h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 5, daily_loss_limit 1

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: - | start $500.00 on 2026-12-11 17:30 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 7, cs_e:bundler_high 2, cs_e:top10_high 1

CORESIGHT ARCHIVE (768 calls archived, 768 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             768   768     1.50x    34%     7%
tier 1                   118   118     1.75x    42%     8%
tier 2                   419   419     1.48x    32%     6%
tier 3                   186   186     1.41x    33%     9%
tier 5                    45    45     1.79x    40%    11%
bundler 0%               128   128     1.66x    41%     8%
bundler >0-20%           157   157     1.43x    31%     5%
bundler >20%             483   483     1.51x    34%     8%
smart money 0            152   152     1.58x    39%     9%
smart money 1-4          243   243     1.44x    30%     6%
smart money 5+           373   373     1.56x    35%     8%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
