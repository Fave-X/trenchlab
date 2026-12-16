# TrenchLab report

Updated: 2026-12-16 02:01 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           621
passed SCOUT         6
  killed by SCORE    1
  killed by AUDIT    2
FINAL PASS           3

top kill reasons at first sighting (a pool can have several):
  few_unique_buyers              570
  too_young                      554
  liquidity_low                  540
  volume_below_liquidity         443
  sells_dominate                 205
  wash_churn                     171
  overheated                      65
  too_old                         54
  missing                         21
  coresight_call                   2

OUTCOMES (median price change from first sighting / first pass; 20 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    3    +2.9%    -6.0%      -        -      33%
SCOUT PASS, killed later      3    -2.3%    -1.2%      -        -       0%
KILLED (tracked)             99    +0.2%    -0.0%      -        -       7%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_old                         2       -         -       0%
coresight_call                  2       -         -       0%
too_young                       2       -         -       0%
liquidity_low                   1       -         -       0%
overheated                      1       -         -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         1       -         -       0%
70-79       3       -         -      33%
60-69       1       -         -       0%
<60         1       -         -       0%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none       19     +0.2%       -         -      11%
bundled     n   +1h med   +4h med  +24h med   rug%
none       17     +0.2%       -         -      12%
<20%        1       -         -         -       0%
20%+        1       -         -         -       0%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%       19     +0.2%       -         -      11%
tokens analysed: 15 | helius credits today: 1044/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%    3    67%    +64.7%    +4.8%   -12.4%
   -6%     20%    3    67%    +64.7%    +4.8%   -12.4%
   -6%     30%    3    67%    +64.7%    +4.8%   -12.4%
  -10%     12%    3    67%    +68.0%    +4.8%    -2.4%
  -10%     20%    3    67%    +61.8%    +4.8%   -21.1%
  -10%     30%    3    67%    +61.8%    +4.8%   -21.1%
  -15%     12%    3    67%    +68.0%    +4.8%    -2.4%
  -15%     20%    3    67%    +61.8%    +4.8%   -21.1%
  -15%     30%    3    67%    +61.8%    +4.8%   -21.1%
  -25%     12%    3    67%    +68.0%    +4.8%    -2.4%
  -25%     20%    3    67%    +35.6%    +4.8%   -99.8%
  -25%     30%    3    67%    +35.6%    +4.8%   -99.8%
  best so far: stop -10%, trail from +12% -> avg +68.0% per trade over n=3
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10
equity                       $549.97       $500.00       $500.00       $500.00       $500.00
return                        +10.0%         +0.0%         +0.0%         +0.0%         +0.0%
closed trades                      1             0             0             0             0
win rate                          0%             -             -             -             -
avg net / trade               -11.2%             -             -             -             -
expectancy $/trade            $-2.80             -             -             -             -
max drawdown                   -1.0%          0.0%          0.0%          0.0%          0.0%
open now                           2             0             0             0             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $549.97 (+10.0%) | cash $447.48 | open 2 | max drawdown -1.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 0/1 (0%) | avg net -11.2% | realized $-2.80 | expectancy $-2.80/trade
exits: stop 1
  (n=1 < 100: noise, not evidence)
open:
  DMR          cost $24.86  now $26.43 (+6.3%)  held 0.9h
  BitBalls     cost $24.86  now $76.06 (+206.0%)  held 0.4h
last trades:
  Anthropig    $25.00 -> $22.20 (-11.2%)  stop  0.3h
signals skipped by the sizer/risk rules: already_traded_token 6

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: - | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)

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
  pricing: - | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
signals skipped by the sizer/risk rules: cs:liquidity_too_low 2

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: - | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 2

CORESIGHT ARCHIVE (743 calls archived, 743 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             743   743     1.48x    33%     7%
tier 1                   138   138     1.69x    41%    10%
tier 2                   409   409     1.44x    29%     6%
tier 3                   150   150     1.33x    33%     7%
tier 5                    46    46     1.73x    41%    11%
bundler 0%               144   144     1.65x    40%    10%
bundler >0-20%           146   146     1.46x    31%     4%
bundler >20%             453   453     1.42x    31%     7%
smart money 0            203   203     1.58x    37%    11%
smart money 1-4          239   239     1.40x    27%     5%
smart money 5+           301   301     1.51x    34%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
