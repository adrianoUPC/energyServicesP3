# ML Forecasting - Solar Radiation Prediction

## Overview

This directory contains the machine learning pipeline for predicting solar radiation at weather stations across La Palma that lack direct radiation measurements.

## Problem Statement

- **Training Data**: `loscanarios.csv` - the only station with radiation measurements
- **Target Variable**: `radiation` (W/m²)
- **Application**: Predict radiation for 18 other stations using their meteorological features

## Directory Structure

```
ML_forecasting/
├── README.md                   # This file
├── notebooks/                  # Jupyter notebooks for exploration and development
├── scripts/                    # Python scripts for training and prediction
│   ├── train_model.py         # Model training pipeline
│   ├── predict.py             # Generate predictions for all stations
│   └── evaluate.py            # Model evaluation and metrics
├── models/                     # Saved model files
│   └── trained_models/        # Trained model artifacts
└── results/                    # Outputs and evaluation results
    ├── predictions/           # Prediction CSVs for each station
    ├── metrics/               # Performance metrics
    └── visualizations/        # Plots and charts
```

## Features Used

Based on available data in all stations:
- `hum` - Humidity (%)
- `wind` - Wind speed (m/s)
- `maxwind` - Maximum wind speed (m/s)
- `winddir` - Wind direction (degrees)
- `rain` - Rainfall (mm)
- `temp` - Temperature (°C)
- `Hour` - Hour of day (0-23)
- `Month` - Month of year (1-12)

## Workflow

1. **Data Preparation**: Load and preprocess loscanarios.csv
2. **Feature Engineering**: Create additional temporal features if needed
3. **Model Training**: Train regression model(s) on loscanarios data
4. **Model Evaluation**: Validate performance using cross-validation
5. **Prediction**: Apply trained model to other 18 stations
6. **Results Export**: Save predictions and metrics

## Getting Started

1. Ensure all dependencies are installed (see main requirements.txt)
2. Start with the notebook in `notebooks/` for exploration
3. Use scripts in `scripts/` for production pipeline

## Next Steps

- [ ] Exploratory data analysis of loscanarios station
- [ ] Feature correlation analysis
- [ ] Train baseline model
- [ ] Hyperparameter tuning
- [ ] Generate predictions for all stations
- [ ] Validate results and compare with existing predictions
