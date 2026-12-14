# TrenchLab report

Updated: 2026-12-14 03:21 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           1793
passed SCOUT         3
  killed by SCORE    0
  killed by AUDIT    0
FINAL PASS           3

top kill reasons at first sighting (a pool can have several):
  too_young                     1686
  few_unique_buyers             1678
  liquidity_low                 1631
  volume_below_liquidity        1337
  sells_dominate                 581
  wash_churn                     416
  overheated                     189
  too_old                         86
  missing                         44
  coresight_call                   6

OUTCOMES (median price change from first sighting / first pass; 41 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    3   -43.6%   -41.6%   +37.2%      -      33%
KILLED (tracked)            207    +0.2%    -0.3%    -0.5%      -      15%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
coresight_call                  6     -5.1%       -       0%
too_old                         2    -26.0%       -       0%
wash_churn                      2  +3785.8%       -       0%
too_young                       2       -         -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
70-79       1       -         -     100%
60-69       2    +37.2%       -       0%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none       22     +1.9%     -1.2%       -       9%
<15%        7    +12.4%    +20.1%       -      14%
bundled     n   +1h med   +4h med  +24h med   rug%
none       23     +2.5%     -0.8%       -       9%
<20%        6    +25.7%    -99.1%       -      17%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%       29     +2.7%     -1.1%       -      10%
tokens analysed: 23 | helius credits today: 638/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%    3    67%     -6.0%    +3.2%   -29.5%
   -6%     20%    3    67%     -6.0%    +3.2%   -29.5%
   -6%     30%    3    33%    -14.5%   -17.2%   -29.5%
  -10%     12%    3    67%     -6.0%    +3.2%   -29.5%
  -10%     20%    3    67%     -6.0%    +3.2%   -29.5%
  -10%     30%    3    33%    -14.5%   -17.2%   -29.5%
  -15%     12%    3    67%     -6.0%    +3.2%   -29.5%
  -15%     20%    3    67%     -6.0%    +3.2%   -29.5%
  -15%     30%    3    67%     -3.2%    +3.2%   -29.5%
  -25%     12%    3    67%     -6.0%    +3.2%   -29.5%
  -25%     20%    3    67%     -6.0%    +3.2%   -29.5%
  -25%     30%    3    67%     -3.2%    +3.2%   -29.5%
  best so far: stop -15%, trail from +30% -> avg -3.2% per trade over n=3
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E
started                  12-13 22:00   12-13 22:00   12-13 22:00   12-13 22:00   12-13 22:00
equity                       $496.38       $526.69       $500.00       $475.17       $494.02
return                         -0.7%         +5.3%         +0.0%         -5.0%         -1.2%
closed trades                      2             0             0             4             1
win rate                         50%             -             -            0%            0%
avg net / trade                -9.4%             -             -        -43.3%        -23.9%
expectancy $/trade            $-2.38             -             -       $-10.49        $-5.98
max drawdown                   -2.2%          0.0%          0.0%         -8.6%         -1.2%
open now                           1             1             0             2             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-13 22:00 UTC
================================================================
equity $496.38 (-0.7%) | cash $470.48 | open 1 | max drawdown -2.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 2 | win 1/2 (50%) | avg net -9.4% | realized $-4.76 | expectancy $-2.38/trade
exits: trail 1, stop 1
  (n=2 < 100: noise, not evidence)
open:
  Dogeball     cost $24.76  now $25.89 (+4.6%)  held 0.2h
last trades:
  ORDILINK     $25.00 -> $27.45 (+9.8%)  trail  1.3h
  BitDog       $25.12 -> $17.92 (-28.7%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 1

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-13 22:00 UTC
================================================================
equity $526.69 (+5.3%) | cash $475.00 | open 1 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
open:
  SI-01        cost $25.00  now $51.69 (+106.8%)  held 0.5h
signals skipped by the sizer/risk rules: setup_rejected:dumping_now 2, setup_rejected:lp_not_locked 1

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
equity $475.17 (-5.0%) | cash $410.48 | open 2 | max drawdown -8.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 4 | win 0/4 (0%) | avg net -43.3% | realized $-41.97 | expectancy $-10.49/trade
exits: stop 4
  (n=4 < 100: noise, not evidence)
open:
  BUDDY        cost $23.90  now $22.32 (-6.6%)  held 1.5h
  CHESHIRE     cost $23.65  now $42.37 (+79.1%)  held 0.4h
last trades:
  DREAMOOR     $25.00 -> $19.02 (-23.9%)  stop  0.2h
  GIN          $24.70 -> $8.74 (-64.6%)  stop  0.2h
  BCAT         $23.90 -> $19.88 (-16.8%)  stop  0.2h
  vVAULT       $23.65 -> $7.64 (-67.7%)  stop  0.2h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 4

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
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 6, cs_e:bundler_high 3

CORESIGHT ARCHIVE (759 calls archived, 759 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             759   759     1.48x    33%     7%
tier 1                   134   134     1.67x    40%     8%
tier 2                   413   413     1.45x    30%     5%
tier 3                   166   166     1.36x    34%     9%
tier 5                    46    46     1.87x    43%    13%
bundler 0%               143   143     1.58x    38%     8%
bundler >0-20%           147   147     1.42x    31%     5%
bundler >20%             469   469     1.45x    32%     7%
smart money 0            190   190     1.54x    37%     9%
smart money 1-4          236   236     1.41x    28%     5%
smart money 5+           333   333     1.56x    35%     8%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
