# TrenchLab report

Updated: 2026-12-08 13:02 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           22176
passed SCOUT         41
  killed by SCORE    2
  killed by AUDIT    19
FINAL PASS           20

top kill reasons at first sighting (a pool can have several):
  too_young                    21651
  few_unique_buyers            20866
  liquidity_low                20671
  volume_below_liquidity       15612
  sells_dominate                6519
  wash_churn                    5212
  overheated                    2100
  missing                        497
  too_old                        404
  copy_trade                      18

OUTCOMES (median price change from first sighting / first pass; 1307 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   20    -1.6%   -21.0%   -26.0%   -94.0%    60%
SCOUT PASS, killed later     21   +10.1%   +31.5%   +38.4%   -99.9%    24%
KILLED (tracked)           2648    +2.5%    -0.2%   -17.5%    +7.9%    24%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      80    -99.6%       -      24%
wash_churn                     30     +1.0%       -      13%
copy_trade                     18    -38.2%    -45.9%     0%
too_old                        11     -2.1%    -31.0%     0%
liquidity_low                   9    -52.6%       -      67%
volume_below_liquidity          4    +12.2%       -      75%
overheated                      3       -         -      33%
sells_dominate                  1    +37.6%       -     100%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        16    +30.2%    -83.5%    25%
70-79      15     -3.1%    -94.0%    40%
60-69       8    -26.0%    -99.8%    62%
<60         2    +95.7%    -99.9%   100%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      193    +11.5%     -2.7%     -4.7%    25%
<15%      125    +27.6%     +2.0%     +4.9%    16%
15-30%      3     -0.1%     +0.4%     +1.5%    33%
30%+       14     +0.0%     +0.0%       -      14%
bundled     n   +1h med   +4h med  +24h med   rug%
none      187     +0.8%     -1.0%     +2.2%    24%
<20%      135    +30.1%    -67.5%    -83.6%    17%
20%+       13    +22.3%    -99.2%       -      23%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      330    +19.3%     -1.0%     +1.8%    20%
20-40%      4    -99.6%    -99.6%       -     100%
40%+        1    +39.8%       -         -       0%
tokens analysed: 316 | helius credits today: 4098/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   20    20%    -13.6%   -11.8%   -66.8%
   -6%     20%   20    20%    -17.7%   -12.0%   -85.4%
   -6%     30%   20    20%    -17.2%   -12.0%   -85.4%
  -10%     12%   20    25%    -18.6%   -15.4%   -66.8%
  -10%     20%   20    25%    -23.4%   -20.6%   -85.4%
  -10%     30%   20    20%    -23.8%   -20.6%   -85.4%
  -15%     12%   20    35%    -17.6%   -20.6%   -66.8%
  -15%     20%   20    35%    -22.4%   -23.4%   -85.4%
  -15%     30%   20    30%    -23.0%   -23.4%   -85.4%
  -25%     12%   20    35%    -20.2%   -29.0%   -66.8%
  -25%     20%   20    35%    -25.6%   -30.1%   -85.4%
  -25%     30%   20    30%    -26.8%   -30.9%   -85.4%
  best so far: stop -6%, trail from +12% -> avg -13.6% per trade over n=20
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C
started                  12-05 12:40   12-05 12:40   12-05 12:40
equity                       $430.10       $466.05       $456.76
return                        -14.0%         -6.8%         -8.6%
closed trades                     14            17            18
win rate                         14%           24%           28%
avg net / trade               -21.2%         -8.2%         -9.3%
expectancy $/trade            $-4.99        $-2.00        $-2.31
max drawdown                  -14.6%         -7.4%        -11.7%
open now                           0             1             1
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $430.10 (-14.0%) | cash $430.10 | open 0 | max drawdown -14.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 14 | win 2/14 (14%) | avg net -21.2% | realized $-69.90 | expectancy $-4.99/trade
exits: stop 12, trail 2
  (n=14 < 100: noise, not evidence)
last trades:
  WBTC         $24.02 -> $13.76 (-42.7%)  stop  0.2h
  BITCOINER    $23.51 -> $19.35 (-17.7%)  stop  0.2h
  SATINU       $23.30 -> $24.10 (+3.4%)  trail  1.3h
  BI           $23.34 -> $3.40 (-85.4%)  stop  0.7h
  Squirrel     $22.41 -> $14.28 (-36.3%)  stop  0.8h
  Poppy        $22.34 -> $20.01 (-10.4%)  stop  2.5h
  Flokimas     $21.82 -> $19.56 (-10.4%)  stop  1.0h
  SANTAHAT     $21.84 -> $17.83 (-18.3%)  stop  0.3h
signals skipped by the sizer/risk rules: already_traded_token 62, daily_loss_limit 39

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $466.05 (-6.8%) | cash $442.75 | open 1 | max drawdown -7.4%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 17 | win 4/17 (24%) | avg net -8.2% | realized $-33.95 | expectancy $-2.00/trade
exits: stop 13, trail 4
  (n=17 < 100: noise, not evidence)
open:
  Flokimas     cost $23.30  now $23.30 (+0.0%)  held 0.0h
last trades:
  MEME         $23.75 -> $32.44 (+36.6%)  trail  1.2h
  Poppy        $24.18 -> $25.18 (+4.1%)  trail  0.5h
  SANTAHAT     $24.23 -> $18.10 (-25.3%)  stop  0.3h
  BTC          $23.93 -> $19.75 (-17.5%)  stop  0.2h
  SOLCAT       $23.72 -> $20.78 (-12.4%)  stop  0.8h
  BitJesus     $23.57 -> $18.99 (-19.4%)  stop  0.2h
  MIM          $23.24 -> $19.94 (-14.2%)  stop  0.2h
  GRINDOOR     $23.34 -> $25.86 (+10.8%)  trail  1.7h
signals skipped by the sizer/risk rules: setup_rejected:few_buyers_now 13, setup_rejected:dumping_now 12, cooldown_after_loss 9, setup_rejected:sellers_dominate_now 4, setup_rejected:volume_dried_up 2, setup_rejected:lp_not_locked 2, setup_rejected:b_bundled 2, max_open_positions 2

================================================================
PAPER BOOK C: copy-trading watched wallets (30s delay, mirror exits)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $456.76 (-8.6%) | cash $435.54 | open 1 | max drawdown -11.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 18 | win 5/18 (28%) | avg net -9.3% | realized $-41.54 | expectancy $-2.31/trade
exits: mirror_sell 18
  (n=18 < 100: noise, not evidence)
open:
  CATMAS       cost $22.92  now $21.22 (-7.4%)  held 0.5h
last trades:
  GOD          $23.31 -> $18.49 (-20.7%)  mirror_sell  0.0h
  FOMOMISS     $23.07 -> $21.16 (-8.3%)  mirror_sell  1.0h
  Pumpmas      $22.97 -> $17.41 (-24.2%)  mirror_sell  0.0h
  QS           $22.69 -> $15.04 (-33.7%)  mirror_sell  0.2h
  BACKPAY      $22.31 -> $17.78 (-20.3%)  mirror_sell  0.0h
  ROACH        $22.08 -> $32.37 (+46.6%)  mirror_sell  0.2h
  CRYPTO       $22.60 -> $35.39 (+56.6%)  mirror_sell  0.2h
  Dede         $23.24 -> $16.93 (-27.2%)  mirror_sell  0.0h
signals skipped by the sizer/risk rules: copy:no_price_at_delay 3

BOOK C per wallet  (watching 3 wallets, 77 wallet trades seen)
wallet        label          closed  open  win%  avg net    P&L $
CdF2qk…TyLu   v2-pass             1     0    0%   -35.5%    -8.87
HSq83t…YPbW   v2-near-hold4      17     1   29%    -7.8%   -32.67
Drop wallets with negative expectancy after ~20 copied trades each.

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
