# Pinnacle historical odds: opening and closing lines since 2007

A free season of Pinnacle's odds as CSV: **20,401 games in 38 leagues** with the opening price, the closing price and the result. NBA, NFL, MLB, NHL, ATP and WTA tennis and 32 soccer leagues, season 2024-25 (2025 where a season is a calendar year).

**[data/pinnacle_closing_odds_2024_25.csv](data/pinnacle_closing_odds_2024_25.csv)** · the other seasons, 340,421 games with spreads and totals: **[minmaxxxer.dev/gh-pinhist](https://minmaxxxer.dev/gh-pinhist)** (paid)

Pinnacle closed its API to the public in July 2025. This is the history of its prices, not a live feed.

📈 **[What 18 years of these odds say](study/README.md):** in the same 23 leagues the opening margin on soccer rose from 2.66% in 2017 to 6.23% in 2025, and the last price before the start beat the first one in every sport. The same comparison on the free season runs in your browser as a [Kaggle notebook](https://www.kaggle.com/code/minmaxer/are-closing-odds-better-than-opening-odds).

| date | league | home | away | result | open 1 | open X | open 2 | close 1 | close X | close 2 |
|---|---|---|---|---|---:|---:|---:|---:|---:|---:|
| 2025-06-05 | NBA | Oklahoma City Thunder | Indiana Pacers | away | 1.27 |  | 4.15 | 1.21 |  | 4.94 |
| 2025-02-09 | NFL | Philadelphia Eagles | Kansas City Chiefs | home | 2.08 |  | 1.83 | 2.0 |  | 1.91 |
| 2024-08-16 | Premier League | Manchester Utd | Fulham | home | 1.59 | 4.34 | 4.78 | 1.65 | 4.23 | 5.28 |
| 2025-07-13 | ATP | Sinner J. | Alcaraz C. | home | 2.12 |  | 1.79 | 1.85 |  | 2.07 |

```python
import pandas as pd
df = pd.read_csv("https://raw.githubusercontent.com/minmaxxxer/pinnacle-historical-odds/main/data/pinnacle_closing_odds_2024_25.csv")
df.groupby("league").favorite_won.mean().sort_values()      # how often Pinnacle's favourite won
```

## Do closing odds come true?

`python examples/calibration.py` takes the margin out of every closing price and compares it with the results. No packages needed.

```
Soccer
 closing probability   priced  happened   prices
               0-10%     7.4%      5.3%      861
              10-20%    15.9%     15.0%    4,030
              20-30%    25.7%     24.8%   11,566
              30-40%    34.0%     34.0%    5,954
              40-50%    44.7%     46.3%    3,565
              50-60%    54.7%     56.6%    2,459
              60-70%    64.6%     65.1%    1,294
              70-80%    74.4%     78.0%      717
              80-90%    84.0%     86.6%      268

Tennis
 closing probability   priced  happened   prices
               0-10%     6.8%      4.8%      209
              10-20%    15.5%     16.3%      557
              20-30%    25.3%     26.0%    1,025
              30-40%    35.3%     33.9%    1,420
              40-50%    44.6%     44.0%    1,471
              50-60%    55.2%     55.7%    1,489
              60-70%    64.6%     66.0%    1,429
              70-80%    74.7%     74.1%    1,030
              80-90%    84.5%     83.8%      556
             90-100%    93.2%     94.8%      210

US sports
 closing probability   priced  happened   prices
              10-20%    15.5%     12.1%      265
              20-30%    26.0%     25.2%      615
              30-40%    35.7%     35.7%    1,597
              40-50%    45.0%     46.1%    2,917
              50-60%    54.9%     53.8%    2,981
              60-70%    64.3%     64.3%    1,597
              70-80%    73.9%     74.9%      613
              80-90%    84.5%     87.6%      267
```

## What the market learns before the start

`python examples/opening_vs_closing.py`: the Brier score of the first and the last price, lower is better.

```
                       games   opening   closing
American football        285    0.4048    0.4025
Baseball               2,458    0.4840    0.4828
Basketball             1,321    0.4089    0.4017
Ice hockey             1,396    0.4681    0.4639
Soccer                10,243    0.5905    0.5837
Tennis                 4,698    0.4137    0.4105
```

## Columns

| column | meaning |
|---|---|
| `match_id` | Flashscore match ID, stable. Join on this string. |
| `sport` | Soccer, Basketball, American football, Baseball, Ice hockey or Tennis. |
| `league` | Competition name. |
| `season` | 2024-2025, or 2025 where a season is a calendar year. |
| `date` | Local calendar date of the league (UTC for tennis). |
| `start_time_utc` | ISO 8601 start time in UTC. |
| `home` | Home team. In tennis player 1, in source order. |
| `away` | Away team. In tennis player 2. |
| `home_score` | Final score of the home side. Soccer: 90 minutes. Tennis: sets. |
| `away_score` | Final score of the away side. Soccer: 90 minutes. Tennis: sets. |
| `result` | home, draw or away. US leagues include overtime. |
| `open_home` | Pinnacle's opening decimal odds, home win. |
| `open_draw` | Pinnacle's opening decimal odds, draw (soccer only). |
| `open_away` | Pinnacle's opening decimal odds, away win. |
| `close_home` | Pinnacle's last pre-match decimal odds, home win. |
| `close_draw` | Pinnacle's last pre-match decimal odds, draw (soccer only). |
| `close_away` | Pinnacle's last pre-match decimal odds, away win. |
| `open_prob_home` | Opening home probability without the margin. |
| `close_prob_home` | Closing home probability without the margin. |
| `close_prob_draw` | Closing draw probability without the margin (soccer only). |
| `close_prob_away` | Closing away probability without the margin. |
| `margin_pct` | Closing margin (overround) in percent. |
| `prob_move_pts` | Closing minus opening home probability, in percentage points. |
| `favorite` | Side with the highest closing probability. Empty when two are equal. |
| `favorite_won` | True or false. |

## All seasons

| League | Games with Pinnacle | From | To |
|---|---:|---|---|
| NBA | 20,358 | Oct 2009 | Oct 2025 |
| NFL | 4,457 | Sep 2009 | Oct 2025 |
| MLB | 39,897 | Apr 2009 | Oct 2025 |
| NHL | 21,090 | Oct 2009 | Jan 2026 |
| ATP Tour, singles | 41,918 | Jan 2009 | Jan 2026 |
| WTA Tour, singles | 38,889 | Jan 2009 | Jan 2026 |
| 32 soccer leagues | 173,812 | Aug 2007 | Jan 2026 |

They come as CSV and JSONL packages, one-time from $29, as an API with a season per request (`examples/season_from_api.py`) or by the match. Prices, the number of games in every league and how accurate the odds were over 18 years: **[minmaxxxer.dev/gh-pinhist](https://minmaxxxer.dev/gh-pinhist)**.

## How we checked them

8,891 of 8,892 of these closing prices in eight seasons of the Premier League and LaLiga are the same in the files of football-data.co.uk. Opening means the first price Pinnacle showed for the game and closing the last one before it started; there is nothing in between, and we do not know at what hour an opening price was set.

## License

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code: MIT.
