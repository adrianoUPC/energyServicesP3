# La Palma Solar Radiation Forecasting

A comprehensive Dash web application for visualizing and forecasting solar radiation across weather stations in La Palma, Canary Islands.

## 🌟 Project Overview

This project addresses the challenge of assessing solar energy potential across La Palma island, where only one out of 19 meteorological stations records direct solar radiation. Using machine learning (XGBoost regression), we forecast solar radiation for all stations based on other meteorological features.

### Key Features

- **Interactive Dashboard**: Explore weather data and solar radiation forecasts through an intuitive web interface
- **19 Weather Stations**: Comprehensive coverage across La Palma island
- **Machine Learning Model**: XGBoost regression model with high accuracy (RMSE: 74.02, R²: 0.41)
- **Visual Analytics**: Time series, 3D surface plots, boxplots, and interactive maps
- **Energy Context**: Comparison of La Palma vs Spain national electricity generation mix

## 📊 Project Structure

```
energyServicesP3/
├── app.py                          # Main Dash application
├── requirements.txt                # Python dependencies
├── runtime.txt                     # Python version
├── Procfile                        # Heroku deployment config
├── README.md                       # This file
├── .gitignore                      # Git ignore rules
│
├── data/                           # All data files
│   ├── raw/                        # Raw data
│   │   ├── stations/              # Weather station CSV files (19 stations)
│   │   └── geo/                   # Geographic shapefiles
│   ├── processed/                 # Processed data
│   │   ├── predictions/           # Model predictions for each station
│   │   └── model_results/         # Model evaluation metrics
│   └── reference/                 # Reference data
│       ├── LaPalmaElMix.csv      # La Palma electricity mix
│       └── ElMixEspanaIEA.csv    # Spain electricity mix
│
├── src/                           # Source code modules
│   ├── __init__.py               # Package initialization
│   ├── config.py                 # Configuration and constants
│   ├── data_loader.py            # Data loading functions
│   └── visualizations.py         # Plotting functions
│
└── docs/                          # Documentation
    └── data_dictionary.md         # Data field descriptions
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- Conda (recommended) or pip

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/adrianoUPC/energyServicesP3.git
   cd energyServicesP3
   ```

2. **Create a conda environment**
   ```bash
   conda create -n energyServices python=3.8 -y
   conda activate energyServices
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

### Running Locally

```bash
python app.py
```

The application will start on `http://127.0.0.1:8050/`

### Deployment to Heroku

The application is configured for Heroku deployment:

```bash
heroku login
heroku create your-app-name
git push heroku main
```

## 📈 Model Information

### Features Used
- Humidity (`hum`)
- Wind speed (`wind`)
- Maximum wind speed (`maxwind`)
- Wind direction (`winddir`)
- Rainfall (`rain`)
- Temperature (`temp`)
- Hour of day (`Hour`)
- Month of year (`Month`)

### Model Performance
- **Method**: Extreme Gradient Boosting (XGBoost)
- **Mean Absolute Error**: 40.76
- **Root Mean Squared Error**: 74.02
- **CV RMSE**: 0.413

The model was trained on data from the "loscanarios" station (the only station with radiation measurements) and applied to predict radiation at the other 18 stations.

## 🗺️ Weather Stations

The project includes data from 19 meteorological stations distributed across La Palma:

- aeropuer-aemet
- balsa-adeyaham
- balsa-laguna
- bodeganorte
- cabildo
- centrovis-aemet
- centrovis-cab
- eltime
- fagundo
- helipuerto
- labombilla
- loscanarios (training data)
- lossauces
- mont-cumbre
- mont-picocruz
- mont-samagallo
- mont-tricias
- salinas
- sanantonio

## 🎯 Use Cases

1. **Solar Energy Assessment**: Preliminary evaluation of solar potential across the island
2. **Site Selection**: Identify optimal locations for solar installations
3. **Temporal Analysis**: Understand seasonal and daily radiation patterns
4. **Policy Making**: Support renewable energy planning and decision-making

## 🛠️ Technology Stack

- **Backend**: Python 3.8
- **Web Framework**: Dash (Plotly)
- **Data Processing**: Pandas, NumPy
- **Geospatial**: GeoPandas
- **Visualization**: Plotly
- **ML Model**: XGBoost (pre-trained)
- **Deployment**: Gunicorn, Heroku

## 📝 Data Sources

- Meteorological data from La Palma weather stations
- Electricity generation mix data from IEA (International Energy Agency)
- Geographic data from local GIS sources

## 👤 Author

**Adriano Caprara**
- Student ID: 98007
- Institution: IST Lisboa
- Project: Energy Services Project 3

## 📄 License

This project was created as part of academic coursework at IST Lisboa.

## 🙏 Acknowledgments

- IST Lisboa Energy Services course
- La Palma meteorological station network
- International Energy Agency (IEA) for electricity mix data

## 📧 Contact

For questions or feedback about this project, please open an issue on GitHub.

---

**Note**: This is a research/educational project and should be validated with additional data before use in production solar energy assessments.
