# Trend strategy

Final project, LINC STEM Python Continuation.
**By** Enar Browall

## Idea

Assets that have gone up often keep going up for a while and the same goes for falling prices. The strategy follows the trend, using the `trend()` function from workshop 2:

1. Check if each price has gone up (+1) or down (-1) over the last 20, 50, 100 and 200 days.
2. Take the average of the four signals.
3. Divide by volatility, so that calm and wild assets get a similar risk.

I use the average of four windows because picking the single best one would mostly be luck.

## Run

Put the two data files in this folder and run `strategy.py`. The packages needed are in `requirements.txt`.

## How I tested it

The tests are in `testing.ipynb`. I made all choices on train and then ran the final strategy on open validation. I did not change the idea or the numbers in it afterwards.

| Sharpe after costs | Train (2015 to 2022) | Validation (2023) |
|---|---|---|
| Trend strategy | 0.52 | -0.56 |
| Buy and hold | 0.35 | 0.72 |

On train I also tried mean reversion, but it lost money for every lookback. 

The strategy lost money in 2023. One year is a short test, so this does not prove that the idea is wrong, but it shows that the result is uncertain. 


## When it might fail

- When prices move back and forth without a clear trend.
- When a trend turns quickly, because the long windows react slowly.
