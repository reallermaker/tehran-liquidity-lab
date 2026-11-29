"""Trailing-turnover execution capacity and historical validation for listed stocks."""

from pathlib import Path

import numpy as np
import pandas as pd


def load_turnover(path: str | Path):
    """Read reported daily trade value and align to observed market sessions."""
    data = pd.read_csv(path, parse_dates=["date"], dtype={"symbol": "string"})
    if data.empty or data[["date", "symbol", "value_irr"]].isna().any().any():
        raise ValueError("Expected dated turnover records with a symbol and trade value.")
    if data.duplicated(["date", "symbol"]).any():
        raise ValueError("Each date/symbol pair must be unique.")
    if not np.isfinite(data["value_irr"]).all() or data["value_irr"].lt(0).any():
        raise ValueError("Trade values must be finite, non-negative amounts in rials.")

    observed = data.pivot(index="date", columns="symbol", values="value_irr")
    # The sample calendar includes dates when at least one sample stock traded.
    # No reported turnover on such a date contributes zero modeled capacity.
    observed = observed.loc[observed.gt(0).any(axis=1)]
    if observed.empty:
        raise ValueError("The snapshot contains no observed trading sessions.")
    return observed.sort_index().fillna(0.0)


def trailing_turnover(turnover, window=20, percentile=0.50):
    """Estimate daily turnover at each close using data through that close."""
    if window < 2 or not 0 <= percentile <= 1:
        raise ValueError("Use at least two sessions and a percentile between zero and one.")
    return turnover.rolling(window=window, min_periods=window).quantile(percentile)


def capacity_report(turnover, order_irr, participation, horizon=5, window=20):
    """Report capacity for an order submitted after the last snapshot close."""
    _validate_scenario(order_irr, participation, horizon)
    if len(turnover) < window:
        raise ValueError("The snapshot is shorter than the forecast lookback.")
    median = trailing_turnover(turnover, window, 0.50).iloc[-1]
    stress = trailing_turnover(turnover, window, 0.25).iloc[-1]
    capacity = participation * stress * horizon
    sessions = np.ceil(order_irr / (participation * stress.replace(0, np.nan)))
    return pd.DataFrame({
        "median_value_irr": median,
        "q25_value_irr": stress,
        "q25_horizon_capacity_irr": capacity,
        "q25_sessions": sessions.fillna(np.inf),
        "fits_q25": capacity.ge(order_irr),
    }).sort_values("q25_horizon_capacity_irr", ascending=False)


def walk_forward(turnover, order_irr, participation, horizon=5, window=20):
    """Compare at-close forecasts with turnover in the next horizon sessions."""
    _validate_scenario(order_irr, participation, horizon)
    if len(turnover) < window + horizon:
        raise ValueError("Need a full lookback and a full forward window.")
    # Reverse the rolling sum to start it on the first future row.
    future = turnover.iloc[::-1].rolling(horizon).sum().iloc[::-1].shift(-1)
    # Space decisions by the horizon so each evaluated outcome uses new sessions.
    sample = slice(window - 1, -horizon, horizon)
    actual = participation * future.iloc[sample]
    outputs = []
    for label, percentile in (("Median", 0.50), ("25th percentile", 0.25)):
        forecast = participation * horizon * trailing_turnover(turnover, window, percentile).iloc[sample]
        entry = pd.concat(
            {"forecast_irr": forecast.stack(), "actual_capacity_irr": actual.stack()}, axis=1
        )
        entry["model"] = label
        entry["forecast_fits"] = entry["forecast_irr"].ge(order_irr)
        entry["actual_capacity_fits"] = entry["actual_capacity_irr"].ge(order_irr)
        outputs.append(entry.reset_index())
    return pd.concat(outputs, ignore_index=True)


def score_forecasts(predictions):
    """Summarize observed capacity and optimistic and pessimistic forecast errors."""
    outcomes = predictions.assign(
        optimistic=predictions.forecast_fits & ~predictions.actual_capacity_fits,
        pessimistic=~predictions.forecast_fits & predictions.actual_capacity_fits,
    )
    scores = outcomes.groupby(["model", "symbol"], sort=False).agg(
        origins=("date", "size"),
        predicted_fit=("forecast_fits", "sum"),
        capacity_fit=("actual_capacity_fits", "sum"),
        optimistic=("optimistic", "sum"),
        pessimistic=("pessimistic", "sum"),
    )
    scores["shortfall_given_fit"] = scores.optimistic.div(scores.predicted_fit.replace(0, np.nan))
    return scores


def _validate_scenario(order_irr, participation, horizon):
    if not np.isfinite(order_irr) or order_irr <= 0:
        raise ValueError("Order value must be a positive, finite amount in rials.")
    if not 0 < participation <= 1 or horizon <= 0 or int(horizon) != horizon:
        raise ValueError("Participation must be 0–100% and horizon a positive whole session count.")
