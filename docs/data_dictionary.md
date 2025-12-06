# Data Dictionary

## Weather Station Data Files

### Location: `data/raw/stations/`

Each CSV file contains hourly meteorological measurements for a specific weather station.

#### Columns

| Column | Type | Description | Unit |
|--------|------|-------------|------|
| `time` | datetime | Timestamp of measurement (UTC) | ISO 8601 format |
| `hum` | float | Relative humidity | % (0-100) |
| `wind` | float | Average wind speed | m/s |
| `maxwind` | float | Maximum wind gust speed | m/s |
| `winddir` | float | Wind direction | degrees (0-360) |
| `rain` | float | Precipitation amount | mm |
| `temp` | float | Air temperature | °C |
| `radiation` | float | Normal direct solar radiation (loscanarios only) | W/m² |
| `Hour` | int | Hour of day (derived) | 0-23 |
| `Month` | int | Month of year (derived) | 1-12 |

#### Notes
- Only the "loscanarios" station has `radiation` measurements
- Missing values may be present for some variables
- Data typically spans 2016-2020

---

## Geographic Data

### Location: `data/raw/geo/`

Shapefile containing geographic coordinates of weather stations.

#### Key Fields
- `OBJECTID`: Unique identifier for each station location
- `geometry`: Point geometry (latitude, longitude)

#### Station Mapping

| Station Name | OBJECTID |
|--------------|----------|
| mont-tricias | 17 |
| bodeganorte | 19 |
| centrovis-cab | 35 |
| cabildo | 36 |
| mont-samagallo | 23 |
| lossauces | 35 |
| balsa-laguna | 24 |
| sanantonio | 16 |
| loscanarios | 2 |
| fagundo | 10 |
| labombilla | 14 |
| eltime | 9 |
| centrovis-aemet | 13 |
| aeropuer-aemet | 12 |
| balsa-adeyaham | 11 |
| salinas | 15 |
| helipuerto | 3 |
| mont-cumbre | 37 |
| mont-picocruz | 30 |

---

## Model Predictions

### Location: `data/processed/predictions/`

CSV files containing predicted solar radiation values for each station (except loscanarios).

#### Format
- Unnamed index column: Sequential row number
- Single column named after the station: Predicted radiation values (W/m²)

#### Example: `model_fagundo.csv`
```csv
,fagundo
0,606.3161
1,537.4868
2,427.1657
...
```

---

## Model Results

### Location: `data/processed/model_results/`

#### `error_metrics.csv`

Performance metrics for different regression models tested.

| Column | Description |
|--------|-------------|
| Methods | Name of regression algorithm |
| Mean Absolute | Mean Absolute Error (MAE) |
| Mean Squared | Mean Squared Error (MSE) |
| Root Mean Squared | Root Mean Squared Error (RMSE) |
| cv Root Mean Squared | Cross-validated RMSE normalized |

**Best Model**: Extreme Gradient Boosting (XGBoost)
- MAE: 40.76
- RMSE: 74.02
- CV RMSE: 0.413

#### `XGBR_df.csv`

XGBoost model validation results comparing test data vs predictions.

| Column | Description |
|--------|-------------|
| test data | Actual radiation measurements from test set (W/m²) |
| model predicted data | Model predictions for test set (W/m²) |

---

## Reference Data

### Location: `data/reference/`

#### `LaPalmaElMix.csv`

Annual electricity generation mix for La Palma island.

| Column | Description | Unit |
|--------|-------------|------|
| Year | Calendar year | - |
| NG | Natural gas generation | GWh |
| Diesel | Diesel generation | GWh |
| Wind | Wind power generation | GWh |
| Solar | Solar power generation | GWh |

**Delimiter**: Semicolon (;)

#### `ElMixEspanaIEA.csv`

Annual electricity generation mix for Spain (national level).

Source: International Energy Agency (IEA)

**Format Notes**:
- Skip first 4 rows (header information)
- Drop "Units" row
- Contains various energy sources including renewables, fossil fuels, nuclear

---

## Data Quality Notes

1. **Missing Values**: Some weather stations have gaps in measurements
2. **Time Coverage**: Not all stations have the same date range
3. **Radiation Data**: Only loscanarios station has actual radiation measurements; all others are model predictions
4. **Validation**: Model was trained on 2016-2019 data from loscanarios and validated on 2020 data

---

## Units Summary

- **Temperature**: Degrees Celsius (°C)
- **Radiation**: Watts per square meter (W/m²)
- **Wind Speed**: Meters per second (m/s)
- **Precipitation**: Millimeters (mm)
- **Humidity**: Percentage (%)
- **Wind Direction**: Degrees (0-360, with 0/360 = North)
- **Electricity Generation**: Gigawatt-hours (GWh)

---

*Last Updated: December 2025*
