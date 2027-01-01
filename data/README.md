# Data

## chess_model_comparison_1999_2008.csv

Daily mean flow, in m³/s, for the River Chess at Rickmansworth (National River Flow Archive station 39088).

| Column | What it is |
| --- | --- |
| `date` | Day |
| `weekly_sample` | 1 for one day in seven from 1 January 1999, used for the scores. 0 for the other days of June to August 2006 |
| `gauge_m3s` | Measured flow, from CAMELS-GB v2 |
| `hbv_m3s`, `topmodel_m3s` | Modelled flow, from the [UK hydrology model](https://github.com/kitmacleod/uk-hydrology-model) |
| `g2g_obs_m3s` | Grid-to-Grid (G2G) model with abstractions and discharges observed in each month |
| `g2g_nat_m3s` | G2G without abstractions and discharges |
| `g2g_mean_m3s` | G2G with average abstractions and discharges |

The G2G values are from the 1 km cell that the dataset gives for this station, centred on 506500, 195500 (British National Grid). Gauge, HBV and TOPMODEL values were converted from mm a day using a catchment area of 96.9 km².

**Sources and licence.** Open Government Licence v3.0. Contains data supplied by the UK Centre for Ecology & Hydrology and the Environment Agency. © UK Centre for Ecology & Hydrology. © University of Bristol. Contains Environment Agency information © Environment Agency and database right.

- Coxon and others (2025), CAMELS-GB v2. [doi.org/10.5285/9a46d428-958f-4ac1-86eb-94eee70c0955](https://doi.org/10.5285/9a46d428-958f-4ac1-86eb-94eee70c0955)
- Rameshwaran and others (2025), Grid-to-Grid model simulations of daily anthropogenically influenced river flows for 1961 to 2021. [doi.org/10.5285/d0588746-9632-4c75-94f2-67e20ba34cad](https://doi.org/10.5285/d0588746-9632-4c75-94f2-67e20ba34cad)
