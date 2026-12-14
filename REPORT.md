# TrenchLab report

Updated: 2026-12-14 00:11 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           847
passed SCOUT         1
  killed by SCORE    0
  killed by AUDIT    0
FINAL PASS           1

top kill reasons at first sighting (a pool can have several):
  few_unique_buyers              776
  too_young                      761
  liquidity_low                  750
  volume_below_liquidity         649
  sells_dominate                 276
  wash_churn                     193
  overheated                      86
  too_old                         70
  missing                         18
  coresight_call                   4

OUTCOMES (median price change from first sighting / first pass; 12 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    1   +12.2%   +16.1%      -        -       0%
KILLED (tracked)            118    -0.0%    +0.1%      -        -       5%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
coresight_call                  4       -         -       0%
too_old                         2       -         -       0%
wash_churn                      2       -         -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
60-69       1       -         -       0%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none       13     +1.3%       -         -       0%
<15%        3     +8.6%       -         -      33%
bundled     n   +1h med   +4h med  +24h med   rug%
none       15     +2.5%       -         -       0%
<20%        1    -99.1%       -         -     100%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%       16     +1.9%       -         -       6%
tokens analysed: 10 | helius credits today: 0/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%    1   100%     +8.3%    +8.3%    +8.3%
   -6%     20%    1   100%     +8.3%    +8.3%    +8.3%
   -6%     30%    1   100%     +2.7%    +2.7%    +2.7%
  -10%     12%    1   100%     +8.3%    +8.3%    +8.3%
  -10%     20%    1   100%     +8.3%    +8.3%    +8.3%
  -10%     30%    1   100%     +2.7%    +2.7%    +2.7%
  -15%     12%    1   100%     +8.3%    +8.3%    +8.3%
  -15%     20%    1   100%     +8.3%    +8.3%    +8.3%
  -15%     30%    1   100%     +2.7%    +2.7%    +2.7%
  -25%     12%    1   100%     +8.3%    +8.3%    +8.3%
  -25%     20%    1   100%     +8.3%    +8.3%    +8.3%
  -25%     30%    1   100%     +2.7%    +2.7%    +2.7%
  best so far: stop -6%, trail from +12% -> avg +8.3% per trade over n=1
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E
started                  12-13 22:00   12-13 22:00   12-13 22:00   12-13 22:00   12-13 22:00
equity                       $502.45       $500.00       $500.00       $494.02       $494.02
return                         +0.5%         +0.0%         +0.0%         -1.2%         -1.2%
closed trades                      1             0             0             1             1
win rate                        100%             -             -            0%            0%
avg net / trade                +9.8%             -             -        -23.9%        -23.9%
expectancy $/trade            $+2.45             -             -        $-5.98        $-5.98
max drawdown                   -0.8%          0.0%          0.0%         -1.2%         -1.2%
open now                           0             0             0             1             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-13 22:00 UTC
================================================================
equity $502.45 (+0.5%) | cash $502.45 | open 0 | max drawdown -0.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 1/1 (100%) | avg net +9.8% | realized $+2.45 | expectancy $+2.45/trade
exits: trail 1
  (n=1 < 100: noise, not evidence)
last trades:
  ORDILINK     $25.00 -> $27.45 (+9.8%)  trail  1.3h

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: - | start $500.00 on 2026-12-13 22:00 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
signals skipped by the sizer/risk rules: setup_rejected:dumping_now 1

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
equity $494.02 (-1.2%) | cash $469.32 | open 1 | max drawdown -1.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 0/1 (0%) | avg net -23.9% | realized $-5.98 | expectancy $-5.98/trade
exits: stop 1
  (n=1 < 100: noise, not evidence)
open:
  GIN          cost $24.70  now $24.70 (+0.0%)  held 0.0h
last trades:
  DREAMOOR     $25.00 -> $19.02 (-23.9%)  stop  0.2h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 3

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: model | start $500.00 on 2026-12-13 22:00 UTC
================================================================
equity $494.02 (-1.2%) | cash $494.02 | open 0 | max drawdown -1.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 0/1 (0%) | avg net -23.9% | realized $-5.98 | expectancy $-5.98/trade
exits: stop 1
  (n=1 < 100: noise, not evidence)
last trades:
  DREAMOOR     $25.00 -> $19.02 (-23.9%)  stop  0.2h
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 4

CORESIGHT ARCHIVE (754 calls archived, 752 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             754   752     1.48x    33%     7%
tier 1                   133   133     1.69x    41%     8%
tier 2                   411   410     1.45x    30%     5%
tier 3                   164   163     1.36x    34%     9%
tier 5                    46    46     1.87x    43%    13%
bundler 0%               142   142     1.58x    39%     8%
bundler >0-20%           147   146     1.42x    32%     5%
bundler >20%             465   464     1.46x    32%     7%
smart money 0            188   186     1.54x    37%     9%
smart money 1-4          233   233     1.41x    28%     5%
smart money 5+           333   333     1.56x    35%     8%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
