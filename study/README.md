# What 18 years of Pinnacle closing odds tell us

Pinnacle’s first price on a soccer match carries a much bigger margin than it used to. In 2017 that margin averaged 2.66 [2.63, 2.70] percent, in 2025 6.23 [6.16, 6.30]. It rose in all 23 leagues with at least 200 matches in both years, so a changing mix of leagues does not explain it. The closing margin moved less, from 2.43 [2.40, 2.47] to 3.61 [3.56, 3.66].

![Mean opening and closing soccer overround by year, every league we have](margin.svg)

We found this in prices for 343,029 of 374,624 archived matches across 38 leagues and tours, from August 2007 to January 2026. The last price before the start gave a better forecast than the first one in every sport on average, though one season of the NFL or MLB is too short to show it. And when favourites won more often than their prices suggested, part of the difference came from our own arithmetic.

## Two forecasts for the same game

Decimal odds carry a margin. Take the reciprocal of each price and the numbers usually add up to more than a whole. We divided each reciprocal by the sum to get probabilities. In soccer we kept the draw as a possible result at the end of regulation. US scores include overtime. The tennis sample uses the recorded winner even after a retirement.

We could compare 342,986 results with valid prices for every outcome at both ends. We left out ties in two-way markets and decimal prices of one or less. Log loss measures how much probability the forecast gave the eventual outcome. A confident mistake costs a lot on this scale. The Brier score adds the squared errors across all outcomes. Lower is better for both.

![Opening minus closing log loss by sport](learning.svg)

The estimated drop in NFL log loss was 0.0040 [-0.0046, 0.0121] in the free season and 0.0057 [0.0030, 0.0086] in the archive. Only the first interval includes zero. The full NFL Brier score fell by 0.0049 [0.0025, 0.0075]. Even the small drop in MLB log loss, 0.0018 [0.0012, 0.0023], held up over the longer sample.

Brackets show 95% confidence intervals. We drew whole UTC dates with replacement 2,000 times, keeping both prices and all outcomes together. A busy Sunday still contributes more games than a quiet Thursday. Each interval describes one comparison. Patterns across many years and price bands deserve more caution.

## How much did the forecast miss by?

For each soccer match with a unique shortest price we compared the favourite’s closing probability with its actual win rate. In percent, the forecast averaged 50.67 [50.60, 50.75] and the win rate was 51.29 [51.06, 51.54]. The table shows actual minus expected in percentage points.

Try a second way to remove the margin. Raise every reciprocal in a match to the same power, choosing the exponent that makes the sum equal one. This generally shifts more probability towards the favourite. Only in soccer does the interval for the proportional gap exclude zero. Switching methods brings that interval across zero.

| Favourite | Proportional | Power |
|---|---|---|
| Soccer | 0.62 [0.39, 0.85] | 0.06 [-0.17, 0.29] |
| Tennis | 0.21 [-0.10, 0.51] | -0.50 [-0.81, -0.20] |
| NBA | -0.10 [-0.72, 0.51] | -0.84 [-1.46, -0.23] |
| NFL | 0.10 [-1.27, 1.36] | -0.58 [-1.94, 0.69] |
| MLB | 0.02 [-0.45, 0.51] | -0.21 [-0.67, 0.28] |
| NHL | 0.50 [-0.19, 1.14] | 0.18 [-0.51, 0.82] |

![Observed minus expected frequencies for soccer outcomes by closing decimal price](calibration.svg)

At decimal prices of 5.00 and above, the 70,946 soccer quotes included teams and draws. Actual minus expected was -0.82 [-1.07, -0.59] points with the proportional method and -0.19 [-0.44, 0.04] with power. The broad pattern depends on how we assign the margin. Some differences remain at the longest prices.

## What changed in the price?

The excess over one in the reciprocal sum is called the overround. It measures the margin in the posted prices. These records tell us nothing about money changing hands.

The first chart follows it in every soccer league we have. In 2025 the opening average was 6.41 [6.32, 6.52] percent, the closing one 3.84 [3.74, 3.96]. We have no timestamps for the opening quotes, so an opening price could have had hours or days to move.

## When the stands emptied

Compare the year starting in April 2020 with the year starting in April 2019. Soccer home wins fell. The change in percentage points was -3.89 [-5.37, -2.45] on the pitch and -3.10 [-3.62, -2.60] in the closing forecasts. The difference between those changes was -0.79 [-2.13, 0.52], consistent with the prices keeping pace.

![Change in the home win rate and its forecast during pandemic restrictions](home.svg)

These are the designated home teams. The data lack crowd counts and venue changes. Fixtures, travel and schedules changed too. We cannot isolate the effect of spectators. In the NFL even the direction of the change in results is uncertain.

## How far does a score miss a good line?

Add the signed home spread to the home team’s final winning margin, allowing for a negative margin in a loss. For a total, subtract the line from the combined score. Taking absolute values stops big misses in opposite directions from cancelling out.

![Average absolute distance from the closing spread and total by season](misses.svg)

In the NBA the average miss was 9.74 [9.64, 9.85] points for the spread and 13.93 [13.78, 14.08] for the total. The signed spread error had a standard deviation of 12.52 [12.38, 12.65] points. A small improvement in forecasting the winner leaves plenty of uncertainty about the final score.

Each line needs a score and two valid closing prices. We show groups with at least 200 matches. Early coverage is thinner, and the NBA, NFL and MLB records end in October 2025. Read the last season in each sport as a snapshot.

[Pinnacle historical odds](https://minmaxxxer.dev/gh-pinhist)
