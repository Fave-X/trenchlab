# TrenchLab report

Updated: 2026-12-08 21:12 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           24660
passed SCOUT         47
  killed by SCORE    4
  killed by AUDIT    23
FINAL PASS           20

top kill reasons at first sighting (a pool can have several):
  too_young                    24090
  few_unique_buyers            23228
  liquidity_low                23000
  volume_below_liquidity       17465
  sells_dominate                7248
  wash_churn                    5775
  overheated                    2305
  missing                        548
  too_old                        438
  copy_trade                      22

OUTCOMES (median price change from first sighting / first pass; 1438 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   20    -1.6%   -21.0%   -26.0%   -93.9%    75%
SCOUT PASS, killed later     27   +11.6%   +31.5%    +5.7%   -99.9%    26%
KILLED (tracked)           2906    +2.9%    -0.2%   -14.1%    +7.9%    24%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      89    -99.6%       -      25%
wash_churn                     32    -49.1%       -      12%
copy_trade                     22    -38.2%    -45.9%     0%
too_old                        11     -2.1%    -31.0%     9%
liquidity_low                   9    -52.6%       -      67%
volume_below_liquidity          4    +12.2%       -      75%
overheated                      3   -100.0%       -      33%
sells_dominate                  1    +37.6%       -     100%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        18     +4.0%    -83.5%    28%
70-79      17    -31.2%    -77.0%    47%
60-69       9    -26.0%    -99.8%    78%
<60         3    +38.4%    -99.9%    67%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      209    +11.5%     -2.6%    -16.7%    25%
<15%      144    +27.1%     +0.6%     +4.9%    18%
15-30%      3     -0.2%     -0.0%     +1.5%    33%
30%+       15     +0.0%     -0.2%       -      13%
bundled     n   +1h med   +4h med  +24h med   rug%
none      202     +0.8%     -0.9%     +1.8%    25%
<20%      155    +30.0%    -71.4%    -83.6%    19%
20%+       14    +22.3%    -98.9%       -      21%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      365    +20.4%     -1.0%     +1.6%    21%
20-40%      5    -99.6%    -99.6%       -      80%
40%+        1    +39.8%       -         -       0%
tokens analysed: 349 | helius credits today: 5948/25000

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
equity                       $430.10       $465.88       $443.88
return                        -14.0%         -6.8%        -11.2%
closed trades                     14            18            23
win rate                         14%           22%           26%
avg net / trade               -21.2%         -8.4%        -10.1%
expectancy $/trade            $-4.99        $-2.04        $-2.44
max drawdown                  -14.6%         -7.7%        -11.7%
open now                           0             1             0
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
equity $465.88 (-6.8%) | cash $440.04 | open 1 | max drawdown -7.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 18 | win 4/18 (22%) | avg net -8.4% | realized $-36.80 | expectancy $-2.04/trade
exits: stop 14, trail 4
  (n=18 < 100: noise, not evidence)
open:
  URANUS       cost $23.16  now $25.84 (+11.6%)  held 0.5h
last trades:
  Poppy        $24.18 -> $25.18 (+4.1%)  trail  0.5h
  SANTAHAT     $24.23 -> $18.10 (-25.3%)  stop  0.3h
  BTC          $23.93 -> $19.75 (-17.5%)  stop  0.2h
  SOLCAT       $23.72 -> $20.78 (-12.4%)  stop  0.8h
  BitJesus     $23.57 -> $18.99 (-19.4%)  stop  0.2h
  MIM          $23.24 -> $19.94 (-14.2%)  stop  0.2h
  GRINDOOR     $23.34 -> $25.86 (+10.8%)  trail  1.7h
  Flokimas     $23.30 -> $20.45 (-12.2%)  stop  0.3h
signals skipped by the sizer/risk rules: setup_rejected:few_buyers_now 13, setup_rejected:dumping_now 13, cooldown_after_loss 9, setup_rejected:sellers_dominate_now 4, setup_rejected:top10_concentrated 3, setup_rejected:volume_dried_up 2, setup_rejected:lp_not_locked 2, setup_rejected:b_bundled 2, max_open_positions 2

================================================================
PAPER BOOK C: copy-trading watched wallets (30s delay, mirror exits)
  pricing: model | start $500.00 on 2026-12-05 12:40 UTC
================================================================
equity $443.88 (-11.2%) | cash $443.88 | open 0 | max drawdown -11.7%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 23 | win 6/23 (26%) | avg net -10.1% | realized $-56.12 | expectancy $-2.44/trade
exits: mirror_sell 23
  (n=23 < 100: noise, not evidence)
last trades:
  ROACH        $22.08 -> $32.37 (+46.6%)  mirror_sell  0.2h
  CRYPTO       $22.60 -> $35.39 (+56.6%)  mirror_sell  0.2h
  Dede         $23.24 -> $16.93 (-27.2%)  mirror_sell  0.0h
  CATMAS       $22.92 -> $20.57 (-10.2%)  mirror_sell  0.7h
  BONSAI       $22.81 -> $17.59 (-22.9%)  mirror_sell  1.3h
  z0           $22.54 -> $19.45 (-13.7%)  mirror_sell  0.2h
  Tamtry       $22.39 -> $28.20 (+26.0%)  mirror_sell  0.0h
  FREEBTC      $22.68 -> $12.94 (-43.0%)  mirror_sell  0.0h
signals skipped by the sizer/risk rules: copy:no_price_at_delay 3, copy:no_pool 1

BOOK C per wallet  (watching 3 wallets, 98 wallet trades seen)
wallet        label          closed  open  win%  avg net    P&L $
CdF2qk…TyLu   v2-pass             3     0   33%    -7.7%    -6.15
HSq83t…YPbW   v2-near-hold4      20     0   25%   -10.4%   -49.98
Drop wallets with negative expectancy after ~20 copied trades each.

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
