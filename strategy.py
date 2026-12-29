

import numpy as np
import pandas as pd
import polars as pl

import evaluation as ev

DATE = ev.DATE 


def load_prices(path):
    bars = pl.read_csv(path, try_parse_dates=True)
    prices = bars.pivot(on="asset", index="date", values="close").rename({"date": DATE})
    return prices.with_columns(pl.col(DATE).cast(pl.Date)).sort(DATE)


def trend(ret, lookback):
    past_ret = ret.rolling(lookback).sum()
    return np.sign(past_ret)


def my_strategy(prices):
    prices = prices.to_pandas().set_index(DATE)
    ret = prices.diff()                               
    vol = ret.rolling(100, min_periods=20).std()      

    signals = [trend(ret, 20), trend(ret, 50), trend(ret, 100), trend(ret, 200)]
    signal = pd.concat(signals).groupby(level=0).mean()

    positions = (signal / vol).fillna(0)              
    positions = pl.from_pandas(positions.reset_index())   
    return positions.with_columns(pl.col(DATE).cast(pl.Date))


if __name__ == "__main__":
    train = load_prices("train.csv")
    val = load_prices("open_validation.csv")
    full = pl.concat([train, val])  
    val_start = val[DATE][0]

    print("Train:", ev.calc_key_figures(my_strategy(train), train))

    val_positions = my_strategy(full).filter(pl.col(DATE) >= val_start)
    print("Open validation:", ev.calc_key_figures(val_positions, full))

    
