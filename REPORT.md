# TrenchLab report

Updated: 2026-12-11 17:22 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           45120
passed SCOUT         102
  killed by SCORE    6
  killed by AUDIT    53
FINAL PASS           43

top kill reasons at first sighting (a pool can have several):
  too_young                    44254
  few_unique_buyers            42597
  liquidity_low                41978
  volume_below_liquidity       31700
  sells_dominate               13094
  wash_churn                   10962
  overheated                    4324
  missing                       1318
  too_old                        588
  copy_trade                      30

OUTCOMES (median price change from first sighting / first pass; 2528 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   43    -0.5%    -6.3%   -12.7%   -99.3%    56%
SCOUT PASS, killed later     59   +14.1%   +29.3%    +4.0%   -89.0%    31%
KILLED (tracked)           4947    +4.3%    -0.3%   -60.9%    +5.1%    28%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     188    -99.0%       -      22%
wash_churn                     52     +2.7%       -      19%
copy_trade                     30    -20.2%    -54.5%     0%
liquidity_low                  14    -47.6%       -      57%
too_old                        13     -2.1%     +4.8%    15%
volume_below_liquidity          8    -44.0%       -      88%
overheated                      7    -46.7%       -      29%
coresight_call                  2       -         -       0%
sells_dominate                  1    +37.6%       -     100%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        38    +44.6%    -81.6%    24%
70-79      44    -31.1%    -99.4%    50%
60-69      16    -26.4%    -99.6%    50%
<60         4    +12.0%    -89.0%    75%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      358    +15.1%     -2.0%    -68.5%    26%
<15%      318    +26.6%     +1.1%     +4.4%    19%
15-30%      3     -0.2%     -0.0%     +1.5%    33%
30%+       25     +0.2%     -0.4%       -      16%
bundled     n   +1h med   +4h med  +24h med   rug%
none      353     +3.1%     -0.4%    -16.7%    25%
<20%      326    +29.2%    -11.2%    -79.8%    20%
20%+       25    +22.8%    -99.1%       -      24%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      696    +21.8%     -0.5%    -29.8%    22%
20-40%      5    -99.6%    -99.6%       -      80%
40%+        3    +39.6%       -         -       0%
tokens analysed: 666 | helius credits today: 5738/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   43    21%     -7.7%   -12.1%   -66.8%
   -6%     20%   43    21%     -9.6%   -12.4%   -85.4%
   -6%     30%   43    21%     -9.5%   -12.4%   -85.4%
  -10%     12%   43    26%    -10.8%   -15.5%   -66.8%
  -10%     20%   43    28%    -12.9%   -15.9%   -85.4%
  -10%     30%   43    23%    -13.7%   -16.0%   -85.4%
  -15%     12%   43    40%     -4.0%    -9.7%   -66.8%
  -15%     20%   43    42%     -6.0%   -18.8%   -85.4%
  -15%     30%   43    37%     -7.2%   -20.0%   -85.4%
  -25%     12%   43    42%     +1.9%    -6.4%   -66.8%
  -25%     20%   43    44%     -0.4%    -9.3%   -85.4%
  -25%     30%   43    44%     +0.6%   -28.0%   -85.4%
  best so far: stop -25%, trail from +12% -> avg +1.9% per trade over n=43
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E
started                  12-05 12:40   12-05 12:40   12-05 12:40   12-11 11:40   12-11 11:40
equity                       $436.56       $445.29       $402.50       $510.45       $520.76
return                        -12.7%        -10.9%        -19.5%         +2.1%         +4.2%
closed trades                     35            31            33             3             1
win rate                         26%           23%           18%           33%          100%
avg net / trade                -7.4%         -7.4%        -12.9%        +14.4%        +83.1%
expectancy $/trade            $-1.81        $-1.76        $-2.95        $+3.48       $+20.76
max drawdown                  -18.9%        -11.3%        -19.5%         -2.0%         -1.6%
open now                           1             0             0             0             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $436.56 (-12.7%) | cash $414.73 | open 1 | max drawdown -18.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 35 | win 9/35 (26%) | avg net -7.4% | realized $-63.44 | expectancy $-1.81/trade
exits: stop 26, trail 9
  (n=35 < 100: noise, not evidence)
open:
  PUNCH        cost $21.83  now $21.83 (+0.0%)  held 0.0h
last trades:
  BITPE        $20.64 -> $29.13 (+41.2%)  trail  0.5h
  QLAUDIA      $20.43 -> $44.75 (+119.0%)  trail  1.0h
  bob          $22.36 -> $26.27 (+17.5%)  trail  0.4h
  MOONCAT      $22.26 -> $19.03 (-14.5%)  stop  0.2h
  Minechy      $22.76 -> $16.02 (-29.6%)  stop  0.2h
  QWOJAK       $22.26 -> $29.59 (+32.9%)  trail  3.0h
  パンチ          $22.13 -> $19.64 (-11.3%)  stop  0.3h
  Punch        $22.01 -> $18.47 (-16.1%)  stop  0.2h
signals skipped by the sizer/risk rules: already_traded_token 242, daily_loss_limit 39, max_open_positions 6, cooldown_after_loss 6

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $445.29 (-10.9%) | cash $445.29 | open 0 | max drawdown -11.3%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 31 | win 7/31 (23%) | avg net -7.4% | realized $-54.71 | expectancy $-1.76/trade
exits: stop 24, trail 7
  (n=31 < 100: noise, not evidence)
last trades:
  bob          $22.98 -> $25.83 (+12.4%)  trail  1.2h
  PQC          $23.12 -> $17.10 (-26.0%)  stop  0.2h
  BITPE        $22.82 -> $19.61 (-14.0%)  stop  0.8h
  PUMPCHAN     $22.66 -> $19.27 (-15.0%)  stop  1.0h
  MOONCAT      $22.49 -> $18.82 (-16.3%)  stop  0.2h
  Minechy      $22.31 -> $26.42 (+18.4%)  trail  1.3h
  パンチ          $22.51 -> $20.17 (-10.4%)  stop  0.5h
  QLAUDIA      $22.39 -> $19.79 (-11.6%)  stop  2.5h
signals skipped by the sizer/risk rules: setup_rejected:few_buyers_now 70, setup_rejected:lp_not_locked 25, setup_rejected:dumping_now 20, setup_rejected:top10_concentrated 17, setup_rejected:volume_dried_up 16, setup_rejected:sellers_dominate_now 10, cooldown_after_loss 9, setup_rejected:rc_danger:Low Liquidity 3, setup_rejected:b_bundled 2, max_open_positions 2

================================================================
PAPER BOOK C: copy-trading watched wallets (30s delay, mirror exits)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $402.50 (-19.5%) | cash $402.50 | open 0 | max drawdown -19.5%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 33 | win 6/33 (18%) | avg net -12.9% | realized $-97.50 | expectancy $-2.95/trade
exits: mirror_sell 33
  (n=33 < 100: noise, not evidence)
last trades:
  FOG          $21.86 -> $15.74 (-28.0%)  mirror_sell  0.0h
  CIG          $21.55 -> $17.05 (-20.9%)  mirror_sell  0.0h
  BitKing      $21.33 -> $20.58 (-3.5%)  mirror_sell  1.2h
  PLUG         $21.29 -> $13.79 (-35.2%)  mirror_sell  0.0h
  Ola          $20.91 -> $18.62 (-11.0%)  mirror_sell  0.0h
  TAP          $20.80 -> $19.00 (-8.6%)  mirror_sell  0.0h
  BITTY        $20.80 -> $19.89 (-4.4%)  mirror_sell  1.8h
  SHRINCSnet   $20.69 -> $9.94 (-52.0%)  mirror_sell  0.0h
signals skipped by the sizer/risk rules: copy:no_price_at_delay 4, copy:no_pool 1, copy:liquidity_too_low 1

BOOK C per wallet  (watching 3 wallets, 123 wallet trades seen)
wallet        label          closed  open  win%  avg net    P&L $
CdF2qk…TyLu   v2-pass             3     0   33%    -7.7%    -6.15
HSq83t…YPbW   v2-near-hold4      30     0   17%   -13.4%   -91.36
Drop wallets with negative expectancy after ~20 copied trades each.

================================================================
PAPER BOOK D: CoreSight alerts (raw, 15m Starter delay)
  pricing: model | start $500.00 on 2026-12-11 11:40 UTC
================================================================
equity $510.45 (+2.1%) | cash $510.45 | open 0 | max drawdown -2.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 3 | win 1/3 (33%) | avg net +14.4% | realized $+10.45 | expectancy $+3.48/trade
exits: stop 2, trail 1
  (n=3 < 100: noise, not evidence)
last trades:
  Koji         $25.00 -> $21.01 (-15.9%)  stop  0.3h
  PO           $24.80 -> $18.88 (-23.9%)  stop  0.2h
  FOOL         $24.50 -> $44.85 (+83.1%)  trail  0.7h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 3

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: model | start $500.00 on 2026-12-11 11:40 UTC
================================================================
equity $520.76 (+4.2%) | cash $520.76 | open 0 | max drawdown -1.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 1/1 (100%) | avg net +83.1% | realized $+20.76 | expectancy $+20.76/trade
exits: trail 1
  (n=1 < 100: noise, not evidence)
last trades:
  FOOL         $25.00 -> $45.76 (+83.1%)  trail  0.7h
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 3, cs_e:bundler_high 2

CORESIGHT ARCHIVE (763 calls archived, 762 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             763   762     1.50x    34%     7%
tier 1                   119   119     1.69x    41%     7%
tier 2                   411   411     1.48x    32%     6%
tier 3                   188   187     1.42x    34%    10%
tier 5                    45    45     1.67x    38%    11%
bundler 0%               129   129     1.58x    40%     6%
bundler >0-20%           157   157     1.43x    31%     6%
bundler >20%             477   476     1.51x    33%     8%
smart money 0            146   145     1.55x    39%     7%
smart money 1-4          242   242     1.44x    30%     6%
smart money 5+           375   375     1.57x    35%     8%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
