# TrenchLab report

Updated: 2026-12-19 00:02 UTC

```
================================================================
TRENCHLAB REPORT
================================================================
pools seen           22177
passed SCOUT         43
  killed by SCORE    6
  killed by AUDIT    25
FINAL PASS           12

top kill reasons at first sighting (a pool can have several):
  too_young                    21668
  few_unique_buyers            21136
  liquidity_low                20452
  volume_below_liquidity       16196
  sells_dominate                6615
  wash_churn                    6023
  overheated                    2313
  missing                        917
  too_old                        353
  coresight_call                  34

OUTCOMES (median price change from first sighting / first pass; 1344 pools had zero-liquidity/frozen-price data gaps, ignored)
group                         n     +15m      +1h      +4h     +24h   rug%
FINAL PASS                   12    -3.9%   -26.9%   -71.8%   -87.7%    50%
SCOUT PASS, killed later     31   +11.3%   +22.5%   -18.8%   +12.3%    55%
KILLED (tracked)           2351    +0.7%    -0.5%   -21.7%    +2.2%    24%

NEAR MISSES: pools killed by exactly ONE rule
(if these do as well as FINAL PASS, that rule may be killing winners)
rule                            n   +4h med  +24h med   rug%
too_young                      48     +1.1%       -       8%
coresight_call                 33     -3.6%       -       9%
wash_churn                     13    -70.8%       -      15%
too_old                         8     -1.7%    +23.8%     0%
overheated                      6    -67.5%       -      17%
liquidity_low                   4     -0.6%    -69.7%     0%
volume_below_liquidity          4     -0.4%       -      50%
sells_dominate                  2    -48.6%       -      50%

SCORE CHECK: scout passers by score (higher buckets should do better;
if they don't, the score is decoration - change it)
score       n   +4h med  +24h med   rug%
80+        19    -20.1%       -      53%
70-79      18    -85.5%    -87.7%    61%
60-69       3    -28.8%    -55.9%     0%
<60         3    -18.8%     +5.1%    67%

CABAL CHECK: tracked pools by largest linked-wallet cluster (% of supply)
(bigger clusters should rug more / do worse; if not, the cluster rule is noise)
cluster     n   +1h med   +4h med  +24h med   rug%
none      172     +0.8%    -18.5%     -1.5%    34%
<15%       93    +18.9%     +2.0%     -0.1%    14%
15-30%      1    -31.3%    +76.0%       -       0%
30%+        5    +12.8%    +64.2%       -       0%
bundled     n   +1h med   +4h med  +24h med   rug%
none      165     +0.7%     -3.4%     -0.5%    33%
<20%       90    +22.6%     +0.1%    -99.4%    18%
20%+       16    +21.0%    +31.4%       -       0%
fresh       n   +1h med   +4h med  +24h med   rug%
<20%      267     +4.4%     -1.1%     -0.9%    27%
20-40%      2   +257.5%   +257.5%       -       0%
40%+        2     +0.0%       -         -       0%
tokens analysed: 229 | helius credits today: 0/25000

EXIT GRID on FINAL PASS entries (round-trip cost 4.0%, trail distance 10%)
  stop  trail@    n   win%   avg net   median    worst
   -6%     12%   12    17%     -5.6%   -17.5%   -99.2%
   -6%     20%   12    17%     -5.6%   -17.5%   -99.2%
   -6%     30%   12    17%     -6.9%   -17.5%   -99.2%
  -10%     12%   12    17%     -5.0%   -18.0%   -99.2%
  -10%     20%   12    17%     -6.5%   -20.4%   -99.2%
  -10%     30%   12    17%     -7.8%   -20.4%   -99.2%
  -15%     12%   12    17%     -6.5%   -21.4%   -99.2%
  -15%     20%   12    17%     -8.1%   -21.7%   -99.2%
  -15%     30%   12    17%    -11.3%   -22.5%   -99.2%
  -25%     12%   12    25%    -15.1%   -30.4%   -99.3%
  -25%     20%   12    25%    -23.2%   -39.6%   -99.8%
  -25%     30%   12    25%    -26.4%   -42.3%   -99.8%
  best so far: stop -10%, trail from +12% -> avg -5.0% per trade over n=12
  WARNING: n < 100. This is noise, not evidence. Do not trade on it.

================================================================
PAPER BOOKS COMPARED (A and B: same sizing/exits, only the entry differs;
C copies watched wallets with a 30s delay and mirror exits)
================================================================
                                   A             B             C             D             E             F             G
started                  12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-16 00:10   12-18 14:50   12-18 14:50
equity                       $491.40       $465.66       $500.00       $428.85       $490.48       $480.98       $500.00
return                         -1.7%         -6.9%         +0.0%        -14.2%         -1.9%         -3.8%         +0.0%
closed trades                      9             9             0            20             3             5             0
win rate                         22%           33%             -           20%            0%           40%             -
avg net / trade                -2.1%        -15.3%             -        -15.1%        -12.7%        -30.8%             -
expectancy $/trade            $-0.96        $-3.82             -        $-3.56        $-3.15        $-3.80             -
max drawdown                  -14.6%        -11.8%          0.0%        -17.2%         -3.2%         -6.1%          0.0%
open now                           1             0             0             1             1             0             0
Judge on expectancy after >=100 trades each, not on win rate or a few days.

================================================================
PAPER BOOK A: momentum (thread filters)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $491.40 (-1.7%) | cash $466.83 | open 1 | max drawdown -14.6%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 9 | win 2/9 (22%) | avg net -2.1% | realized $-8.60 | expectancy $-0.96/trade
exits: stop 7, trail 2
  (n=9 < 100: noise, not evidence)
open:
  BAWK         cost $24.57  now $24.57 (+0.0%)  held 0.0h
last trades:
  DMR          $24.86 -> $27.60 (+11.0%)  trail  1.3h
  BitBalls     $24.86 -> $78.66 (+216.4%)  trail  1.2h
  Achi         $27.69 -> $24.36 (-12.0%)  stop  0.2h
  PUMPDOG      $27.52 -> $22.17 (-19.4%)  stop  0.2h
  BEANIE       $27.25 -> $19.87 (-27.1%)  stop  0.1h
  SI           $26.88 -> $21.03 (-21.8%)  stop  0.2h
  Gem          $26.59 -> $11.84 (-55.5%)  stop  0.2h
  DOOMSDAY     $25.85 -> $0.16 (-99.4%)  stop  0.3h
signals skipped by the sizer/risk rules: already_traded_token 37, daily_loss_limit 16

================================================================
PAPER BOOK B: pullback (safety-first, buy the dip)
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $465.66 (-6.9%) | cash $465.66 | open 0 | max drawdown -11.8%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 9 | win 3/9 (33%) | avg net -15.3% | realized $-34.34 | expectancy $-3.82/trade
exits: stop 6, trail 3
  (n=9 < 100: noise, not evidence)
last trades:
  DMR          $25.75 -> $32.01 (+24.3%)  trail  0.7h
  rock         $26.07 -> $5.74 (-78.0%)  stop  0.2h
  QUOTA        $25.05 -> $22.06 (-11.9%)  stop  0.3h
  BEANIE       $24.90 -> $25.48 (+2.3%)  trail  0.3h
  BROKBTC      $24.93 -> $21.77 (-12.7%)  stop  0.7h
  PNUT         $24.77 -> $21.36 (-13.8%)  stop  0.5h
  Gem          $24.60 -> $11.36 (-53.8%)  stop  0.2h
  AgenX        $23.94 -> $10.83 (-54.8%)  stop  0.2h
signals skipped by the sizer/risk rules: setup_rejected:few_buyers_now 34, setup_rejected:sellers_dominate_now 12, setup_rejected:b_fresh 10, setup_rejected:top10_concentrated 9, setup_rejected:dumping_now 8, setup_rejected:lp_not_locked 7, daily_loss_limit 7, setup_rejected:volume_dried_up 6, setup_rejected:unknown:lp_lock 1, cooldown_after_loss 1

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
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $428.85 (-14.2%) | cash $407.45 | open 1 | max drawdown -17.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 20 | win 4/20 (20%) | avg net -15.1% | realized $-71.11 | expectancy $-3.56/trade
exits: stop 14, trail 6
  (n=20 < 100: noise, not evidence)
open:
  KING         cost $21.44  now $21.40 (-0.2%)  held 0.2h
last trades:
  Favela       $23.78 -> $19.90 (-16.3%)  stop  8.3h
  AssCoin      $22.98 -> $34.31 (+49.3%)  trail  0.4h
  豆豆           $23.54 -> $18.01 (-23.5%)  stop  0.5h
  PEERSWAP     $23.48 -> $19.63 (-16.4%)  stop  0.3h
  MrBeast      $23.07 -> $0.43 (-98.1%)  stop  0.2h
  PEPEMAS      $21.94 -> $18.51 (-15.6%)  stop  0.8h
  MULTIPOOL    $21.77 -> $16.50 (-24.2%)  stop  0.2h
  BAWK         $21.51 -> $20.24 (-5.9%)  trail  0.3h
signals skipped by the sizer/risk rules: cs:liquidity_too_low 28

================================================================
PAPER BOOK E: CoreSight alerts + anti-rug/cabal filter
  pricing: model | start $500.00 on 2026-12-16 00:10 UTC
================================================================
equity $490.48 (-1.9%) | cash $466.01 | open 1 | max drawdown -3.2%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 3 | win 0/3 (0%) | avg net -12.7% | realized $-9.46 | expectancy $-3.15/trade
exits: stop 2, trail 1
  (n=3 < 100: noise, not evidence)
open:
  KING         cost $24.53  now $24.47 (-0.2%)  held 0.2h
last trades:
  PUSHUP98     $25.00 -> $23.92 (-4.3%)  trail  0.3h
  REVV         $24.95 -> $20.38 (-18.3%)  stop  0.2h
  PQC          $24.72 -> $20.91 (-15.4%)  stop  0.3h
signals skipped by the sizer/risk rules: cs_e:liquidity_too_low 38, cs_e:bundler_high 4, cs_e:unknown:lp_lock 1, cs_e:top10_high 1, cs_e:top10_concentrated 1

================================================================
PAPER BOOK F: Velocity breakout (2x vol/liq, 1.5x buy skew, wide exits)
  pricing: model | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $480.98 (-3.8%) | cash $480.98 | open 0 | max drawdown -6.1%
ledger reconciles: YES (cash + open cost = start + realized P&L)
closed 5 | win 2/5 (40%) | avg net -30.8% | realized $-19.02 | expectancy $-3.80/trade
exits: stop 3, trail 2
  (n=5 < 100: noise, not evidence)
last trades:
  ABTC         $12.50 -> $13.21 (+5.7%)  trail  0.6h
  CHADMAS      $12.52 -> $3.21 (-74.3%)  stop  0.2h
  SI           $12.29 -> $13.59 (+10.6%)  trail  1.0h
  2SAKURAS     $12.32 -> $5.42 (-56.0%)  stop  0.3h
  USCIT        $12.15 -> $7.32 (-39.7%)  stop  0.7h
signals skipped by the sizer/risk rules: already_traded_token 31

================================================================
PAPER BOOK G: CoreSight Tier 1/5 clean (wide -25% stop, +50% trail)
  pricing: - | start $500.00 on 2026-12-18 14:50 UTC
================================================================
equity $500.00 (+0.0%) | cash $500.00 | open 0 | max drawdown 0.0%
ledger reconciles: YES (cash + open cost = start + realized P&L)
signals skipped by the sizer/risk rules: cs_g:tier_2_excluded 5, cs_g:liquidity_too_low 3, cs_g:tier_3_excluded 1

CORESIGHT ARCHIVE (798 calls archived, 796 measured)
group                      n  meas  med peak  >=2x%  >=5x%
all archived             798   796     1.47x    32%     7%
tier 1                   157   155     1.58x    38%     9%
tier 2                   434   434     1.45x    29%     6%
tier 3                   158   158     1.34x    34%     9%
tier 5                    49    49     1.60x    39%    10%
bundler 0%               163   161     1.52x    37%     9%
bundler >0-20%           158   158     1.47x    31%     4%
bundler >20%             477   477     1.42x    31%     8%
smart money 0            238   236     1.51x    35%    10%
smart money 1-4          256   256     1.40x    28%     5%
smart money 5+           304   304     1.51x    34%     7%

Sampling is every scan cycle (~10 min), so intra-candle wicks are missed.
Not financial advice. Paper results overstate live results.
```
