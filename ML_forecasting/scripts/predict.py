# -*- coding: utf-8 -*-
"""
Generate predictions for all stations using trained model
"""

import pandas as pd
import joblib
from pathlib import Path
import config
import data_loader


def load_trained_model(model_name="xgboost_radiation_model.pkl"):
    """
    Load trained model from disk
    
    Args:
        model_name: Name of saved model file
        
    Returns:
        Loaded model
    """
    model_path = config.MODELS_DIR / "trained_models" / model_name
    
    if not model_path.exists():
        raise FileNotFoundError(f"Model not found: {model_path}")
    
    model = joblib.load(model_path)
    print(f"Model loaded from: {model_path}")
    
    return model


def predict_station(model, station_name: str):
    """
    Generate predictions for a single station
    
    Args:
        model: Trained model
        station_name: Name of station to predict
        
    Returns:
        DataFrame with predictions
    """
    print(f"\nPredicting for station: {station_name}")
    
    # Load station data
    X, datetime_index = data_loader.prepare_prediction_data(station_name)
    
    # Generate predictions
    predictions = model.predict(X)
    
    # Create results dataframe
    results = pd.DataFrame({
        station_name: predictions
    }, index=datetime_index)
    
    print(f"  Generated {len(predictions)} predictions")
    print(f"  Mean radiation: {predictions.mean():.2f} W/m²")
    print(f"  Max radiation: {predictions.max():.2f} W/m²")
    
    return results


def save_predictions(predictions_df: pd.DataFrame, station_name: str):
    """
    Save predictions to CSV
    
    Args:
        predictions_df: DataFrame with predictions
        station_name: Station name
    """
    output_path = config.RESULTS_DIR / "predictions" / f"model_{station_name}.csv"
    predictions_df.to_csv(output_path)
    print(f"  Saved to: {output_path}")
    
    return output_path


def predict_all_stations(model, stations=None):
    """
    Generate predictions for all stations
    
    Args:
        model: Trained model
        stations: List of stations (default: all except loscanarios)
        
    Returns:
        Dictionary of station name -> predictions DataFrame
    """
    if stations is None:
        stations = config.PREDICTION_STATIONS
    
    all_predictions = {}
    
    print("=" * 60)
    print(f"Generating predictions for {len(stations)} stations")
    print("=" * 60)
    
    for i, station in enumerate(stations, 1):
        print(f"\n[{i}/{len(stations)}] Processing {station}...")
        
        try:
            predictions = predict_station(model, station)
            save_predictions(predictions, station)
            all_predictions[station] = predictions
            
        except Exception as e:
            print(f"  ❌ Error predicting for {station}: {e}")
            continue
    
    print("\n" + "=" * 60)
    print(f"Predictions completed for {len(all_predictions)}/{len(stations)} stations")
    print("=" * 60)
    
    return all_predictions


def main():
    """
    Main prediction pipeline
    """
    print("=" * 60)
    print("Solar Radiation Prediction - Generate Predictions")
    print("=" * 60)
    
    # Load trained model
    print("\n1. Loading trained model...")
    model = load_trained_model()
    
    # Generate predictions for all stations
    print("\n2. Generating predictions...")
    all_predictions = predict_all_stations(model)
    
    # Summary
    print("\n3. Summary:")
    for station, predictions in all_predictions.items():
        print(f"  {station}: {len(predictions)} predictions, "
              f"mean={predictions.values.mean():.2f} W/m²")
    
    print("\n" + "=" * 60)
    print("Prediction pipeline completed successfully!")
    print("=" * 60)
    
    return all_predictions


if __name__ == "__main__":
    all_predictions = main()
