# -*- coding: utf-8 -*-
"""
Configuration file for ML forecasting pipeline
"""

import os
from pathlib import Path

# Project paths
PROJECT_ROOT = Path(__file__).parent.parent.parent
ML_DIR = PROJECT_ROOT / "ML_forecasting"
DATA_DIR = PROJECT_ROOT / "data"
RAW_STATIONS_DIR = DATA_DIR / "raw" / "stations"
MODELS_DIR = ML_DIR / "models"
RESULTS_DIR = ML_DIR / "results"

# Create subdirectories if they don't exist
(MODELS_DIR / "trained_models").mkdir(parents=True, exist_ok=True)
(RESULTS_DIR / "predictions").mkdir(parents=True, exist_ok=True)
(RESULTS_DIR / "metrics").mkdir(parents=True, exist_ok=True)
(RESULTS_DIR / "visualizations").mkdir(parents=True, exist_ok=True)

# Data configuration
TRAINING_STATION = "loscanarios"
TARGET_VARIABLE = "radiation"

# Feature columns (available in all stations)
FEATURE_COLUMNS = [
    "hum",       # Humidity
    "wind",      # Wind speed
    "maxwind",   # Maximum wind speed
    "winddir",   # Wind direction
    "rain",      # Rainfall
    "temp",      # Temperature
    "Hour",      # Hour of day
    "Month"      # Month of year
]

# All stations (excluding loscanarios for prediction)
ALL_STATIONS = [
    "aeropuer-aemet", "balsa-adeyaham", "balsa-laguna", "bodeganorte",
    "cabildo", "centrovis-aemet", "centrovis-cab", "eltime", "fagundo",
    "helipuerto", "labombilla", "loscanarios", "lossauces", "mont-cumbre",
    "mont-picocruz", "mont-samagallo", "mont-tricias", "salinas", "sanantonio"
]

PREDICTION_STATIONS = [s for s in ALL_STATIONS if s != TRAINING_STATION]

# Model configuration
MODEL_PARAMS = {
    "random_state": 42,
    "test_size": 0.2,
    "cv_folds": 5
}

# XGBoost default parameters (can be tuned)
XGBOOST_PARAMS = {
    "n_estimators": 100,
    "learning_rate": 0.1,
    "max_depth": 6,
    "random_state": 42,
    "n_jobs": -1
}
