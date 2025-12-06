# -*- coding: utf-8 -*-
"""
Data loading and preprocessing utilities for ML pipeline
"""

import pandas as pd
import numpy as np
from pathlib import Path
from typing import Tuple, List
import config


def load_station_data(station_name: str) -> pd.DataFrame:
    """
    Load data for a specific station
    
    Args:
        station_name: Name of the station (without .csv extension)
        
    Returns:
        DataFrame with station data
    """
    file_path = config.RAW_STATIONS_DIR / f"{station_name}.csv"
    
    if not file_path.exists():
        raise FileNotFoundError(f"Station file not found: {file_path}")
    
    df = pd.read_csv(file_path)
    df["time"] = pd.to_datetime(df["time"])
    df = df.set_index("time", drop=True)
    
    return df


def prepare_training_data(
    station_name: str = config.TRAINING_STATION,
    features: List[str] = None,
    target: str = config.TARGET_VARIABLE
) -> Tuple[pd.DataFrame, pd.Series]:
    """
    Prepare training data from loscanarios station
    
    Args:
        station_name: Station to load (default: loscanarios)
        features: List of feature columns (default: from config)
        target: Target variable name (default: radiation)
        
    Returns:
        Tuple of (X features DataFrame, y target Series)
    """
    if features is None:
        features = config.FEATURE_COLUMNS
    
    # Load data
    df = load_station_data(station_name)
    
    # Check if target variable exists
    if target not in df.columns:
        raise ValueError(f"Target variable '{target}' not found in {station_name} data")
    
    # Check if all features exist
    missing_features = [f for f in features if f not in df.columns]
    if missing_features:
        raise ValueError(f"Missing features in data: {missing_features}")
    
    # Remove rows with missing values in features or target
    df_clean = df[features + [target]].dropna()
    
    X = df_clean[features]
    y = df_clean[target]
    
    print(f"Training data prepared from {station_name}")
    print(f"  Samples: {len(X)}")
    print(f"  Features: {len(features)}")
    print(f"  Target: {target}")
    print(f"  Date range: {df_clean.index.min()} to {df_clean.index.max()}")
    
    return X, y


def prepare_prediction_data(
    station_name: str,
    features: List[str] = None
) -> Tuple[pd.DataFrame, pd.DatetimeIndex]:
    """
    Prepare data for prediction from a station without radiation measurements
    
    Args:
        station_name: Station to load
        features: List of feature columns (default: from config)
        
    Returns:
        Tuple of (X features DataFrame, datetime index)
    """
    if features is None:
        features = config.FEATURE_COLUMNS
    
    # Load data
    df = load_station_data(station_name)
    
    # Check if all features exist
    missing_features = [f for f in features if f not in df.columns]
    if missing_features:
        raise ValueError(f"Missing features in {station_name}: {missing_features}")
    
    # Remove rows with missing values in features
    df_clean = df[features].dropna()
    
    X = df_clean[features]
    datetime_index = df_clean.index
    
    print(f"Prediction data prepared from {station_name}")
    print(f"  Samples: {len(X)}")
    print(f"  Features: {len(features)}")
    print(f"  Date range: {datetime_index.min()} to {datetime_index.max()}")
    
    return X, datetime_index


def get_data_summary(station_name: str) -> dict:
    """
    Get summary statistics for a station
    
    Args:
        station_name: Station to analyze
        
    Returns:
        Dictionary with summary statistics
    """
    df = load_station_data(station_name)
    
    summary = {
        "station": station_name,
        "total_rows": len(df),
        "date_range": (df.index.min(), df.index.max()),
        "columns": list(df.columns),
        "missing_values": df.isnull().sum().to_dict(),
        "has_radiation": "radiation" in df.columns
    }
    
    return summary
