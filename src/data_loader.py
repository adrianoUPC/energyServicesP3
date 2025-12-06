# -*- coding: utf-8 -*-
"""
Data loading utilities for La Palma Solar Radiation Forecasting
"""

import os
import pandas as pd
import geopandas
import numpy as np
from . import config


def load_electricity_mix_data():
    """
    Load and process La Palma and Spain electricity mix data
    
    Returns:
        tuple: (lpmix_percentage, esmix_percentage, lpmix, esmix)
    """
    # Load La Palma electricity mix
    lpmix = pd.read_csv(config.LAPALMA_MIX_FILE, delimiter=";", index_col=0)
    lpmix_percentage = lpmix.div(lpmix.sum(axis=1), axis=0) * 100
    
    # Load Spain electricity mix
    esmix_raw = pd.read_csv(config.SPAIN_MIX_FILE, skiprows=4, index_col=0)
    esmix_raw = esmix_raw.drop("Units", axis=1)
    esmix = esmix_raw.copy()
    esmix = esmix_raw.fillna(0)
    esmix_percentage = esmix.div(esmix.sum(axis=1), axis=0) * 100
    
    return lpmix_percentage, esmix_percentage, lpmix, esmix


def load_station_locations():
    """
    Load geographic station locations and create location dataframe
    
    Returns:
        tuple: (station_loc, loc_df, locations)
    """
    # Load shapefile
    station_loc = geopandas.read_file(config.GEO_FILE)
    
    # Extract locations for each station
    locations = {}
    for key in config.STATION_MAPPER:
        point = station_loc["geometry"][
            station_loc["OBJECTID"] == config.STATION_MAPPER[key]
        ].values
        locations[key] = point
    
    # Create location dataframe
    names = list(locations.keys())
    points = list(locations.values())
    lat = []
    long = []
    for point in points:
        long.append(float(point.x))
        lat.append(float(point.y))
    
    loc_df = pd.DataFrame()
    loc_df["station_name"] = pd.Series(names)
    loc_df["points"] = pd.Series(points)
    loc_df["lat"] = pd.Series(lat)
    loc_df["long"] = pd.Series(long)
    loc_df["size"] = pd.Series(np.ones(19) * config.MARKER_SIZE)
    
    return station_loc, loc_df, locations


def load_station_data():
    """
    Load all weather station CSV files
    
    Returns:
        dict: Dictionary with station names as keys and DataFrames as values
    """
    stations = {}
    for key in config.STATION_MAPPER:
        file_path = os.path.join(config.RAW_STATIONS_DIR, f"{key}.csv")
        stations[key] = pd.read_csv(file_path)
        stations[key]["time"] = pd.to_datetime(stations[key]["time"])
        stations[key] = stations[key].set_index("time", drop=True)
    
    return stations


def load_model_results():
    """
    Load model error metrics and XGBR validation data
    
    Returns:
        tuple: (error_metrics, XGBR_df)
    """
    error_metrics = pd.read_csv(config.ERROR_METRICS_FILE, index_col=0)
    XGBR_df = pd.read_csv(config.XGBR_FILE)
    
    return error_metrics, XGBR_df


def load_model_predictions():
    """
    Load all model prediction files
    
    Returns:
        dict: Dictionary with station names as keys and prediction DataFrames as values
    """
    model_results = {}
    for name in config.STATION_NAMES:
        if name != "loscanarios":
            file_path = os.path.join(config.PROCESSED_PREDICTIONS_DIR, f"model_{name}.csv")
            model_dfi = pd.read_csv(file_path, index_col=0)
            model_results[name] = model_dfi
    
    return model_results


def load_all_data():
    """
    Load all data required for the application
    
    Returns:
        dict: Dictionary containing all loaded data
    """
    # Load electricity mix data
    lpmix_percentage, esmix_percentage, lpmix, esmix = load_electricity_mix_data()
    
    # Load station locations
    station_loc, loc_df, locations = load_station_locations()
    
    # Load station data
    stations = load_station_data()
    
    # Load model results
    error_metrics, XGBR_df = load_model_results()
    
    # Load model predictions
    model_results = load_model_predictions()
    
    return {
        "lpmix_percentage": lpmix_percentage,
        "esmix_percentage": esmix_percentage,
        "lpmix": lpmix,
        "esmix": esmix,
        "station_loc": station_loc,
        "loc_df": loc_df,
        "locations": locations,
        "stations": stations,
        "error_metrics": error_metrics,
        "XGBR_df": XGBR_df,
        "model_results": model_results
    }
