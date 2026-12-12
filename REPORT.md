# TrenchLab report

Updated: 2026-12-12 07:12 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           4230
passed SCOUT         14
  killed by SCORE    0
  killed by AUDIT    5
FINAL PASS           9

top kill reasons at first sighting (a pool can have several):
  too_young                     4073
  few_unique_buyers             3944
  liquidity_low                 3921
  volume_below_liquidity        3078
  sells_dominate                1298
  wash_churn                    1101
  overheated                     418
  too_old                        114
  missing                         90
  coresight_call                  14

OUTCOMES (median price change from first sighting / first pass; 172 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    9    +5.5%   -15.5%   -62.3%      -      44%
SCOUT PASS, killed later      5    +8.8%   -15.0%   -59.1%      -      60%
KILLED (tracked)            460    +0.2%    -0.7%   -11.8%      -      24%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      22    -99.5%       -      14%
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
80+         3     -7.1%       -      33%
70-79       8    -99.6%       -      50%
60-69       3    -40.9%       -      67%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none       61     +0.2%    -19.5%       -      23%
<15%       43    +18.5%     -0.1%       -       9%
15-30%      2     +4.6%    +13.1%       -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none       67     +0.2%     -0.5%       -      21%
<20%       38    +22.7%    +10.8%       -      11%
20%+        1     +8.7%    +24.3%       -       0%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      106     +0.7%     -0.2%       -      17%
tokens analysed: 90 | helius credits today: 3101/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%    9    33%    -25.4%   -18.1%   -99.8%
   -6%     20%    9    33%    -28.9%   -21.0%   -99.8%
   -6%     30%    9    33%    -28.9%   -21.0%   -99.8%
  -10%     12%    9    33%    -25.4%   -18.1%   -99.8%
  -10%     20%    9    33%    -28.9%   -21.0%   -99.8%
  -10%     30%    9    33%    -28.9%   -21.0%   -99.8%
  -15%     12%    9    33%    -25.3%   -17.0%   -99.8%
  -15%     20%    9    33%    -28.8%   -21.0%   -99.8%
  -15%     30%    9    33%    -28.8%   -21.0%   -99.8%
  -25%     12%    9    33%    -23.8%    -7.6%   -99.8%
  -25%     20%    9    44%    -24.1%   -17.0%   -99.8%
  -25%     30%    9    44%    -24.1%   -17.0%   -99.8%
  best so far: stop -25%, trail from +12% -> avg -23.8% per trade over n=9
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E
started                  12-11 17:30   12-11 17:30   12-11 17:30   12-11 17:30   12-11 17:30
equity                       $461.89       $501.95       $500.00       $461.27       $536.07
return                         -7.6%         +0.4%         +0.0%         -7.7%         +7.2%
closed trades                      5             3             0             6             1
win rate                         20%           67%             -           33%          100%
avg net / trade               -31.9%         +2.7%             -        -24.5%       +144.3%
expectancy $/trade            $-7.78        $+0.65             -        $-6.46       $+36.07
max drawdown                   -7.9%         -1.1%          0.0%        -16.5%         -2.9%
open now                           1             0             0             0             0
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
  QOGE         cost $24.65  now $25.43 (+3.2%)  held 3.9h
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
signals skipped by the sizer/risk rules: setup_rejected:sellers_dominate_now 3, setup_rejected:lp_not_locked 3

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
equity $461.27 (-7.7%) | cash $461.27 | open 0 | max drawdown -16.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 6 | win 2/6 (33%) | avg net -24.5% | realized $-38.73 | expectancy $-6.46/trade
exits: stop 4, trail 2
  (n=6 < 100: noise, not evidence)
last trades:
  XBOBOYCOTT   $25.00 -> $0.19 (-99.2%)  stop  0.3h
  BROS         $23.76 -> $13.23 (-44.3%)  stop  0.2h
  KEYSTONE     $23.23 -> $10.99 (-52.7%)  stop  0.2h
  FIPUNCH      $23.23 -> $0.38 (-98.4%)  stop  1.3h
  ASTRA        $21.48 -> $22.14 (+3.1%)  trail  0.8h
  BEAT         $21.51 -> $52.54 (+144.3%)  trail  1.2h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 9, daily_loss_limit 1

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
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 11, cs_e:bundler_high 3, cs_e:top10_high 1

CORESIGHT ARCHIVE (774 calls archived, 774 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             774   774     1.50x    34%     8%
tier 1                   121   121     1.75x    42%     9%
tier 2                   421   421     1.48x    32%     6%
tier 3                   187   187     1.41x    33%     9%
tier 5                    45    45     1.79x    40%    11%
bundler 0%               131   131     1.68x    40%     8%
bundler >0-20%           158   158     1.43x    31%     5%
bundler >20%             485   485     1.51x    34%     8%
smart money 0            156   156     1.59x    40%    10%
smart money 1-4          245   245     1.44x    30%     6%
smart money 5+           373   373     1.56x    35%     8%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
