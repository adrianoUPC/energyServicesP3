# -*- coding: utf-8 -*-
"""
Configuration file for La Palma Solar Radiation Forecasting
Contains paths, station mappings, and constants
"""

import os

# Base paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")

# Data subdirectories
RAW_STATIONS_DIR = os.path.join(DATA_DIR, "raw", "stations")
RAW_GEO_DIR = os.path.join(DATA_DIR, "raw", "geo")
PROCESSED_PREDICTIONS_DIR = os.path.join(DATA_DIR, "processed", "predictions")
PROCESSED_RESULTS_DIR = os.path.join(DATA_DIR, "processed", "model_results")
REFERENCE_DIR = os.path.join(DATA_DIR, "reference")

# Specific file paths
LAPALMA_MIX_FILE = os.path.join(REFERENCE_DIR, "LaPalmaElMix.csv")
SPAIN_MIX_FILE = os.path.join(REFERENCE_DIR, "ElMixEspanaIEA.csv")
ERROR_METRICS_FILE = os.path.join(PROCESSED_RESULTS_DIR, "error_metrics.csv")
XGBR_FILE = os.path.join(PROCESSED_RESULTS_DIR, "XGBR_df.csv")
GEO_FILE = os.path.join(RAW_GEO_DIR, "db3089b76ba846baba34b8f2d24506d5.gdb-point.shp")

# Station configuration
# Mapper to connect the object-ID to the names of the sensors
STATION_MAPPER = {
    "mont-tricias": 17,
    "bodeganorte": 19,
    "centrovis-cab": 35,
    "cabildo": 36,
    "mont-samagallo": 23,
    "lossauces": 35,
    "balsa-laguna": 24,
    "sanantonio": 16,
    "loscanarios": 2,
    "fagundo": 10,
    "labombilla": 14,
    "eltime": 9,
    "centrovis-aemet": 13,
    "aeropuer-aemet": 12,
    "balsa-adeyaham": 11,
    "salinas": 15,
    "helipuerto": 3,
    "mont-cumbre": 37,
    "mont-picocruz": 30
}

STATION_NAMES = list(STATION_MAPPER.keys())
STATION_NAMES_NO_LOSCANARIOS = [name for name in STATION_NAMES if name != "loscanarios"]

# Feature columns in station data
STATION_FEATURES = ["hum", "wind", "maxwind", "winddir", "rain", "temp", "Hour", "Month"]

# Application settings
MAP_ZOOM_LEVEL = 9.5
MARKER_SIZE = 9
