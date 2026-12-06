# TrenchLab report

Updated: 2026-12-06 05:32 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           5371
passed SCOUT         5
  killed by SCORE    0
  killed by AUDIT    1
FINAL PASS           4

top kill reasons at first sighting (a pool can have several):
  too_young                     5119
  few_unique_buyers             5094
  liquidity_low                 4876
  volume_below_liquidity        3737
  sells_dominate                1578
  wash_churn                    1436
  overheated                     499
  too_old                        219
  missing                        203
  copy_trade                       2

OUTCOMES (median price change from first sighting / first pass; 283 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                    4    -6.1%   +16.6%   +34.9%      -       0%
SCOUT PASS, killed later      1   +13.1%   +42.5%      -        -       0%
KILLED (tracked)            669    +0.2%    -0.0%    -0.1%      -      20%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      16    -99.6%       -      31%
wash_churn                     12    -11.5%       -       8%
too_old                         4     -7.0%       -       0%
liquidity_low                   2    -25.0%       -     100%
copy_trade                      2    -56.2%       -       0%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+         1       -         -       0%
70-79       2    +34.9%       -       0%
60-69       2       -         -       0%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none       50     +9.8%    -13.5%       -      20%
<15%       26    +16.6%     +5.8%       -       8%
bundled     n   +1h med   +4h med  +24h med   rug%
none       53     +3.3%     -0.3%       -      15%
<20%       23    +33.4%    -69.1%       -      17%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%       72    +16.6%     -0.1%       -      11%
20-40%      4    -99.6%    -99.6%       -     100%
tokens analysed: 67 | helius credits today: 1275/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%    4    25%     -7.2%    -9.7%   -12.1%
   -6%     20%    4    25%     -7.2%    -9.7%   -12.1%
   -6%     30%    4    25%     -1.3%    -9.7%   -12.1%
  -10%     12%    4    50%     -4.2%    -3.4%   -14.6%
  -10%     20%    4    50%     -4.2%    -3.4%   -14.6%
  -10%     30%    4    50%     +1.7%    -2.6%   -14.6%
  -15%     12%    4    50%     -9.6%    -3.4%   -36.3%
  -15%     20%    4    50%     -9.6%    -3.4%   -36.3%
  -15%     30%    4    50%     -3.8%    -2.6%   -36.3%
  -25%     12%    4    50%     -9.6%    -3.4%   -36.3%
  -25%     20%    4    50%     -9.6%    -3.4%   -36.3%
  -25%     30%    4    50%     -3.8%    -2.6%   -36.3%
  best so far: stop -10%, trail from +30% -> avg +1.7% per trade over n=4
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C
started                  12-05 12:40   12-05 12:40   12-05 12:40
equity                       $497.75       $490.47       $473.63
return                         -0.5%         -1.9%         -5.3%
closed trades                      2             3             2
win rate                         50%            0%            0%
avg net / trade                -3.3%        -12.8%        -53.4%
expectancy $/trade            $-0.83        $-3.18       $-13.19
max drawdown                   -1.3%         -2.3%         -5.3%
open now                           2             0             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $497.75 (-0.5%) | cash $448.49 | open 2 | max drawdown -1.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 2 | win 1/2 (50%) | avg net -3.3% | realized $-1.67 | expectancy $-0.83/trade
exits: stop 1, trail 1
  (n=2 < 100: noise, not evidence)
open:
  qrBTC        cost $24.92  now $26.43 (+6.1%)  held 1.2h
  PMC          cost $24.92  now $22.82 (-8.4%)  held 0.4h
last trades:
  MEMESTONK    $25.00 -> $22.29 (-10.8%)  stop  0.2h
  Blep         $24.86 -> $25.90 (+4.2%)  trail  0.5h
signals skipped by the sizer/risk rules: already_traded_token 11

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $490.47 (-1.9%) | cash $490.47 | open 0 | max drawdown -2.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 3 | win 0/3 (0%) | avg net -12.8% | realized $-9.53 | expectancy $-3.18/trade
exits: stop 3
  (n=3 < 100: noise, not evidence)
last trades:
  QBTC         $25.00 -> $21.57 (-13.7%)  stop  0.3h
  QAURA        $24.83 -> $22.17 (-10.7%)  stop  0.5h
  P=NIS        $24.70 -> $21.26 (-13.9%)  stop  0.7h
signals skipped by the sizer/risk rules: setup_rejected:dumping_now 3, cooldown_after_loss 1

================================================================
PAPER BOOK C: copy-trading watched wallets (30s delay, mirror exits)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $473.63 (-5.3%) | cash $473.63 | open 0 | max drawdown -5.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 2 | win 0/2 (0%) | avg net -53.4% | realized $-26.37 | expectancy $-13.19/trade
exits: mirror_sell 2
  (n=2 < 100: noise, not evidence)
last trades:
  Trev         $25.00 -> $16.13 (-35.5%)  mirror_sell  0.0h
  DICKBUTT     $24.56 -> $7.06 (-71.3%)  mirror_sell  0.2h

BOOK C per wallet  (watching 3 wallets, 4 wallet trades seen)
wallet        label          closed  open  win%  avg net    P&L $
CdF2qk…TyLu   v2-pass             1     0    0%   -35.5%    -8.87
HSq83t…YPbW   v2-near-hold4       1     0    0%   -71.3%   -17.50
Drop wallets with negative expectancy after ~20 copied trades each.

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
