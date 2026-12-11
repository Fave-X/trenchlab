# TrenchLab report

Updated: 2026-12-11 15:32 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           44550
passed SCOUT         97
  killed by SCORE    6
  killed by AUDIT    50
FINAL PASS           41

top kill reasons at first sighting (a pool can have several):
  too_young                    43686
  few_unique_buyers            42051
  liquidity_low                41428
  volume_below_liquidity       31277
  sells_dominate               12922
  wash_churn                   10808
  overheated                    4258
  missing                       1311
  too_old                        588
  copy_trade                      30

OUTCOMES (median price change from first sighting / first pass; 2508 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   41    -0.5%    -6.3%   -12.7%   -99.3%    59%
SCOUT PASS, killed later     56   +14.6%   +29.3%    +4.0%   -89.0%    30%
KILLED (tracked)           4901    +4.3%    -0.3%   -59.9%    +5.1%    28%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                     187    -99.0%       -      21%
wash_churn                     51     +2.7%       -      20%
copy_trade                     30    -20.2%    -54.5%     0%
liquidity_low                  15    -42.6%       -      53%
too_old                        13     -2.1%     +4.8%    15%
volume_below_liquidity          8    +12.0%       -      88%
overheated                      7    -46.7%       -      29%
coresight_call                  2       -         -       0%
sells_dominate                  1    +37.6%       -     100%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        36    +44.6%    -81.6%    25%
70-79      43    -31.1%    -99.4%    49%
60-69      14    -26.4%    -99.6%    57%
<60         4    +12.0%    -89.0%    75%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      356    +15.1%     -2.0%    -68.5%    26%
<15%      311    +26.5%     +1.5%     +4.4%    18%
15-30%      3     -0.2%     -0.0%     +1.5%    33%
30%+       25     +0.2%     -0.4%       -      16%
bundled     n   +1h med   +4h med  +24h med   rug%
none      350     +2.4%     -0.5%    -16.7%    25%
<20%      321    +29.4%     +0.7%    -79.8%    19%
20%+       24    +22.8%    -99.1%       -      25%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      687    +21.8%     -0.4%    -29.8%    22%
20-40%      5    -99.6%    -99.6%       -      80%
40%+        3    +39.6%       -         -       0%
tokens analysed: 657 | helius credits today: 4989/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   41    22%     -7.6%   -12.1%   -66.8%
   -6%     20%   41    22%     -9.6%   -12.4%   -85.4%
   -6%     30%   41    22%     -9.5%   -12.4%   -85.4%
  -10%     12%   41    27%    -10.9%   -15.5%   -66.8%
  -10%     20%   41    29%    -13.1%   -15.9%   -85.4%
  -10%     30%   41    24%    -14.0%   -16.0%   -85.4%
  -15%     12%   41    41%     -3.3%    -9.7%   -66.8%
  -15%     20%   41    44%     -5.5%   -18.8%   -85.4%
  -15%     30%   41    39%     -6.8%   -20.0%   -85.4%
  -25%     12%   41    44%     +2.8%    -6.4%   -66.8%
  -25%     20%   41    46%     +0.4%    -9.3%   -85.4%
  -25%     30%   41    46%     +1.4%   -28.0%   -85.4%
  best so far: stop -25%, trail from +12% -> avg +2.8% per trade over n=41
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E
started                  12-05 12:40   12-05 12:40   12-05 12:40   12-11 11:40   12-11 11:40
equity                       $440.10       $447.93       $402.50       $496.01       $500.00
return                        -12.0%        -10.4%        -19.5%         -0.8%         +0.0%
closed trades                     34            30            33             1             0
win rate                         26%           23%           18%            0%             -
avg net / trade                -7.2%         -7.3%        -12.9%        -15.9%             -
expectancy $/trade            $-1.76        $-1.74        $-2.95        $-3.99             -
max drawdown                  -18.9%        -11.1%        -19.5%         -0.8%          0.0%
open now                           0             1             0             1             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $440.10 (-12.0%) | cash $440.10 | open 0 | max drawdown -18.9%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 34 | win 9/34 (26%) | avg net -7.2% | realized $-59.90 | expectancy $-1.76/trade
exits: stop 25, trail 9
  (n=34 < 100: noise, not evidence)
last trades:
  SC           $20.58 -> $17.49 (-15.0%)  stop  0.3h
  BITPE        $20.64 -> $29.13 (+41.2%)  trail  0.5h
  QLAUDIA      $20.43 -> $44.75 (+119.0%)  trail  1.0h
  bob          $22.36 -> $26.27 (+17.5%)  trail  0.4h
  MOONCAT      $22.26 -> $19.03 (-14.5%)  stop  0.2h
  Minechy      $22.76 -> $16.02 (-29.6%)  stop  0.2h
  QWOJAK       $22.26 -> $29.59 (+32.9%)  trail  3.0h
  パンチ          $22.13 -> $19.64 (-11.3%)  stop  0.3h
signals skipped by the sizer/risk rules: already_traded_token 239, daily_loss_limit 39, max_open_positions 6, cooldown_after_loss 5

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $447.93 (-10.4%) | cash $425.49 | open 1 | max drawdown -11.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 30 | win 7/30 (23%) | avg net -7.3% | realized $-52.12 | expectancy $-1.74/trade
exits: stop 23, trail 7
  (n=30 < 100: noise, not evidence)
open:
  QLAUDIA      cost $22.39  now $22.44 (+0.2%)  held 1.0h
last trades:
  SHRINCS      $22.41 -> $33.85 (+51.0%)  trail  1.5h
  bob          $22.98 -> $25.83 (+12.4%)  trail  1.2h
  PQC          $23.12 -> $17.10 (-26.0%)  stop  0.2h
  BITPE        $22.82 -> $19.61 (-14.0%)  stop  0.8h
  PUMPCHAN     $22.66 -> $19.27 (-15.0%)  stop  1.0h
  MOONCAT      $22.49 -> $18.82 (-16.3%)  stop  0.2h
  Minechy      $22.31 -> $26.42 (+18.4%)  trail  1.3h
  パンチ          $22.51 -> $20.17 (-10.4%)  stop  0.5h
signals skipped by the sizer/risk rules: setup_rejected:few_buyers_now 70, setup_rejected:lp_not_locked 25, setup_rejected:dumping_now 20, setup_rejected:top10_concentrated 17, setup_rejected:volume_dried_up 16, setup_rejected:sellers_dominate_now 9, cooldown_after_loss 9, setup_rejected:rc_danger:Low Liquidity 3, setup_rejected:b_bundled 2, max_open_positions 2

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
equity $496.01 (-0.8%) | cash $471.21 | open 1 | max drawdown -0.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 1 | win 0/1 (0%) | avg net -15.9% | realized $-3.99 | expectancy $-3.99/trade
exits: stop 1
  (n=1 < 100: noise, not evidence)
open:
  PO           cost $24.80  now $24.80 (+0.0%)  held 0.0h
last trades:
  Koji         $25.00 -> $21.01 (-15.9%)  stop  0.3h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 3

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: - | start $500.00 on 2026-12-11 11:40 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 3, cs_e:bundler_high 2

CORESIGHT ARCHIVE (762 calls archived, 760 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             762   760     1.50x    34%     7%
tier 1                   118   117     1.75x    42%     7%
tier 2                   411   411     1.48x    32%     6%
tier 3                   188   187     1.42x    34%    10%
tier 5                    45    45     1.67x    38%    11%
bundler 0%               128   127     1.65x    40%     6%
bundler >0-20%           157   157     1.43x    31%     6%
bundler >20%             477   476     1.51x    33%     8%
smart money 0            145   143     1.58x    39%     7%
smart money 1-4          242   242     1.44x    30%     6%
smart money 5+           375   375     1.57x    35%     8%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
