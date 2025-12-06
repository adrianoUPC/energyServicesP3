# -*- coding: utf-8 -*-
"""
Model training script for solar radiation prediction
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from xgboost import XGBRegressor
import joblib
from datetime import datetime
import config
import data_loader


def train_xgboost_model(X_train, y_train, params=None):
    """
    Train XGBoost regression model
    
    Args:
        X_train: Training features
        y_train: Training target
        params: Model parameters (default: from config)
        
    Returns:
        Trained XGBoost model
    """
    if params is None:
        params = config.XGBOOST_PARAMS
    
    model = XGBRegressor(**params)
    model.fit(X_train, y_train)
    
    return model


def evaluate_model(model, X_test, y_test):
    """
    Evaluate model performance
    
    Args:
        model: Trained model
        X_test: Test features
        y_test: Test target
        
    Returns:
        Dictionary of evaluation metrics
    """
    y_pred = model.predict(X_test)
    
    metrics = {
        "mae": mean_absolute_error(y_test, y_pred),
        "mse": mean_squared_error(y_test, y_pred),
        "rmse": np.sqrt(mean_squared_error(y_test, y_pred)),
        "r2": r2_score(y_test, y_pred)
    }
    
    return metrics, y_pred


def cross_validate_model(model, X, y, cv_folds=5):
    """
    Perform cross-validation
    
    Args:
        model: Model to validate
        X: Features
        y: Target
        cv_folds: Number of CV folds
        
    Returns:
        Dictionary of CV metrics
    """
    cv_scores = {
        "mae": -cross_val_score(model, X, y, cv=cv_folds, 
                                scoring='neg_mean_absolute_error'),
        "rmse": np.sqrt(-cross_val_score(model, X, y, cv=cv_folds, 
                                         scoring='neg_mean_squared_error')),
        "r2": cross_val_score(model, X, y, cv=cv_folds, scoring='r2')
    }
    
    return cv_scores


def save_model(model, model_name="xgboost_radiation_model.pkl"):
    """
    Save trained model to disk
    
    Args:
        model: Trained model
        model_name: Filename for saved model
    """
    model_path = config.MODELS_DIR / "trained_models" / model_name
    joblib.dump(model, model_path)
    print(f"Model saved to: {model_path}")
    
    return model_path


def save_metrics(metrics, cv_metrics=None, filename="training_metrics.csv"):
    """
    Save evaluation metrics to CSV
    
    Args:
        metrics: Test set metrics
        cv_metrics: Cross-validation metrics (optional)
        filename: Output filename
    """
    results_path = config.RESULTS_DIR / "metrics" / filename
    
    # Prepare metrics dataframe
    metrics_df = pd.DataFrame([{
        "timestamp": datetime.now().isoformat(),
        "test_mae": metrics["mae"],
        "test_mse": metrics["mse"],
        "test_rmse": metrics["rmse"],
        "test_r2": metrics["r2"]
    }])
    
    if cv_metrics:
        metrics_df["cv_mae_mean"] = cv_metrics["mae"].mean()
        metrics_df["cv_mae_std"] = cv_metrics["mae"].std()
        metrics_df["cv_rmse_mean"] = cv_metrics["rmse"].mean()
        metrics_df["cv_rmse_std"] = cv_metrics["rmse"].std()
        metrics_df["cv_r2_mean"] = cv_metrics["r2"].mean()
        metrics_df["cv_r2_std"] = cv_metrics["r2"].std()
    
    metrics_df.to_csv(results_path, index=False)
    print(f"Metrics saved to: {results_path}")
    
    return results_path


def main():
    """
    Main training pipeline
    """
    print("=" * 60)
    print("Solar Radiation Prediction - Model Training")
    print("=" * 60)
    
    # Load and prepare data
    print("\n1. Loading training data...")
    X, y = data_loader.prepare_training_data()
    
    # Split data
    print("\n2. Splitting data...")
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, 
        test_size=config.MODEL_PARAMS["test_size"],
        random_state=config.MODEL_PARAMS["random_state"]
    )
    print(f"  Train size: {len(X_train)}")
    print(f"  Test size: {len(X_test)}")
    
    # Train model
    print("\n3. Training XGBoost model...")
    model = train_xgboost_model(X_train, y_train)
    print("  Model trained successfully!")
    
    # Evaluate on test set
    print("\n4. Evaluating model...")
    metrics, y_pred = evaluate_model(model, X_test, y_test)
    print(f"  MAE:  {metrics['mae']:.2f} W/m²")
    print(f"  RMSE: {metrics['rmse']:.2f} W/m²")
    print(f"  R²:   {metrics['r2']:.4f}")
    
    # Cross-validation
    print("\n5. Performing cross-validation...")
    cv_metrics = cross_validate_model(model, X, y, 
                                      cv_folds=config.MODEL_PARAMS["cv_folds"])
    print(f"  CV MAE:  {cv_metrics['mae'].mean():.2f} ± {cv_metrics['mae'].std():.2f} W/m²")
    print(f"  CV RMSE: {cv_metrics['rmse'].mean():.2f} ± {cv_metrics['rmse'].std():.2f} W/m²")
    print(f"  CV R²:   {cv_metrics['r2'].mean():.4f} ± {cv_metrics['r2'].std():.4f}")
    
    # Save model
    print("\n6. Saving model...")
    model_path = save_model(model)
    
    # Save metrics
    print("\n7. Saving metrics...")
    metrics_path = save_metrics(metrics, cv_metrics)
    
    # Save test predictions for visualization
    print("\n8. Saving test predictions...")
    test_results = pd.DataFrame({
        "actual": y_test.values,
        "predicted": y_pred
    }, index=y_test.index)
    test_results_path = config.RESULTS_DIR / "predictions" / "test_set_predictions.csv"
    test_results.to_csv(test_results_path)
    print(f"  Test predictions saved to: {test_results_path}")
    
    print("\n" + "=" * 60)
    print("Training completed successfully!")
    print("=" * 60)
    
    return model, metrics, cv_metrics


if __name__ == "__main__":
    model, metrics, cv_metrics = main()
