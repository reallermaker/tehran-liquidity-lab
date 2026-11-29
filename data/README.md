# Data provenance

`tse_trading_snapshot.csv` is a 2024-01-01 to 2026-09-28 excerpt of the TSE
parquet files for `fameli`, `foolad`, `khodro`, `shepna` and `vbmellat`.
The source attributes the daily data to TSETMC via `pytse-client`. The original
terms notice from the source is bundled in [source_LICENSE.txt](source_LICENSE.txt).

- [Pinned Market Data Warehouse source](https://github.com/amirmohamadazimi/market-data-warehouse/tree/1ebbb31a912a577a2318b63bf0197a0f86f5a158/data/sample/tse/2026-09-28)

| Column | Description |
| --- | --- |
| `date` | Gregorian session date |
| `symbol` | Source project symbol slug |
| `value_irr` | Reported daily trade value in Iranian rials, source field `value` |
| `volume_shares` | Reported daily share volume, source field `volume` |
| `trade_count` | Number of reported trades, source field `count` |

The excerpt preserves reported values and adds the symbol slug. The notebook creates
its own observed-session calendar and documents how it treats absent rows.
