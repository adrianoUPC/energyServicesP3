# -*- coding: utf-8 -*-
"""
La Palma Solar Radiation Forecasting Dashboard
Created on Thu Jul 15 21:06:17 2021

@author: Adriano Caprara, 98007, IST Lisboa

Dash web application for visualizing solar radiation forecasting and 
weather station data for La Palma, Canary Islands.
"""

# Standard library imports
import plotly.express as px

# Local imports
from src import config
from src.data_loader import load_all_data
from src.visualizations import (
    render100StackedChart,
    display_map,
    display_timeseries,
    display_surface,
    render_boxplot,
    render_model_prediction
)

# Load all data
print("Loading data...")
data = load_all_data()

# Extract data for easier access
lpmix_percentage = data["lpmix_percentage"]
esmix_percentage = data["esmix_percentage"]
loc_df = data["loc_df"]
stations = data["stations"]
error_metrics = data["error_metrics"]
XGBR_df = data["XGBR_df"]
model_results = data["model_results"]
print("Data loaded successfully!")

# Helper function for generating tables
def generate_table(dataframe):
    """Generate HTML table from DataFrame"""
    return html.Table([
        html.Thead(
            html.Tr([html.Th(col) for col in dataframe.columns])
        ),
        html.Tbody([
            html.Tr([
                html.Td(dataframe.iloc[i][col]) for col in dataframe.columns
            ]) for i in range((len(dataframe)))
        ])
    ])

#%% 2. BUILD APP
import dash
import dash_core_components as dcc
import dash_html_components as html
import dash_table
from dash.dependencies import Input, Output

# Custom stylesheet for better visual appearance
external_stylesheets = [
    "https://codepen.io/chriddyp/pen/bWLwgP.css",
    "https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap"
]

app = dash.Dash(__name__, external_stylesheets=external_stylesheets)

# Color scheme
colors = {
    'background': '#F8F9FA',
    'card_background': '#FFFFFF',
    'primary': '#1E88E5',
    'secondary': '#43A047',
    'accent': '#FB8C00',
    'text': '#212529',
    'text_secondary': '#6C757D',
    'border': '#DEE2E6'
}

server = app.server

app.layout = html.Div(
    style={
        'fontFamily': 'Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif',
        'backgroundColor': colors['background'],
        'minHeight': '100vh',
        'padding': '0',
        'margin': '0'
    },
    children=[
        # Header section
        html.Div(
            style={
                'backgroundColor': colors['primary'],
                'padding': '2rem 1rem',
                'marginBottom': '2rem',
                'boxShadow': '0 2px 4px rgba(0,0,0,0.1)'
            },
            children=[
                html.H1(
                    "☀️ La Palma Solar Radiation Forecasting",
                    style={
                        'color': 'white',
                        'textAlign': 'center',
                        'margin': '0',
                        'fontWeight': '700',
                        'fontSize': '2.5rem'
                    }
                ),
                html.P(
                    "Advanced Machine Learning for Renewable Energy Assessment in the Canary Islands",
                    style={
                        'color': 'rgba(255,255,255,0.9)',
                        'textAlign': 'center',
                        'margin': '0.5rem 0 0 0',
                        'fontSize': '1.1rem',
                        'fontWeight': '300'
                    }
                )
            ]
        ),
        
        # Main content container
        html.Div(
            style={'maxWidth': '1400px', 'margin': '0 auto', 'padding': '0 1rem'},
            children=[
                dcc.Tabs(
                    id='tabs',
                    value='tab-1',
                    style={
                        'marginBottom': '2rem'
                    },
                    children=[
                        dcc.Tab(
                            label='Introduction',
                            value='tab-1',
                            style={'fontWeight': '500', 'fontSize': '1.15rem'},
                            selected_style={'fontWeight': '600', 'fontSize': '1.15rem', 'color': colors['primary']}
                        ),
                        dcc.Tab(
                            label='Station Map',
                            value='tab-2',
                            style={'fontWeight': '500', 'fontSize': '1.15rem'},
                            selected_style={'fontWeight': '600', 'fontSize': '1.15rem', 'color': colors['primary']}
                        ),
                        dcc.Tab(
                            label="Data Analysis",
                            value="tab-3",
                            style={'fontWeight': '500', 'fontSize': '1.15rem'},
                            selected_style={'fontWeight': '600', 'fontSize': '1.15rem', 'color': colors['primary']}
                        ),
                        dcc.Tab(
                            label="ML Model",
                            value="tab-4",
                            style={'fontWeight': '500', 'fontSize': '1.15rem'},
                            selected_style={'fontWeight': '600', 'fontSize': '1.15rem', 'color': colors['primary']}
                        ),
                        dcc.Tab(
                            label="Predictions",
                            value="tab-5",
                            style={'fontWeight': '500', 'fontSize': '1.15rem'},
                            selected_style={'fontWeight': '600', 'fontSize': '1.15rem', 'color': colors['primary']}
                        ),
                    ]
                ),
                html.Div(id='tabs-content')
            ]
        ),
        
        # Footer
        html.Div(
            style={
                'backgroundColor': colors['text'],
                'color': 'white',
                'padding': '2rem 1rem',
                'marginTop': '4rem',
                'textAlign': 'center'
            },
            children=[
                html.P(
                    "Energy Services Project - IST Lisboa | Adriano Caprara, 98007",
                    style={'margin': '0', 'fontSize': '0.9rem', 'opacity': '0.8'}
                )
            ]
        )
    ]
)

#RENDER TABS
@app.callback(Output(component_id='tabs-content', component_property='children'), #explicit sintax to remember how the callback works
              Input(component_id='tabs', component_property='value'))

def render_tab(tab):
    if tab == 'tab-1':
        return html.Div(
            style={'padding': '1rem'},
            children=[
                # Overview card
                html.Div(
                    style={
                        'backgroundColor': 'white',
                        'padding': '2rem',
                        'borderRadius': '8px',
                        'boxShadow': '0 2px 8px rgba(0,0,0,0.1)',
                        'marginBottom': '2rem'
                    },
                    children=[
                        html.H3(
                            '🎯 Project Overview',
                            style={'color': colors['primary'], 'marginBottom': '1rem', 'fontWeight': '600'}
                        ),
                        html.P(
                            "La Palma, part of the Canary Islands archipelago, faces a critical energy challenge: "
                            "its electricity generation is heavily dependent on fossil fuels, with minimal renewable energy integration "
                            "despite abundant solar resources.",
                            style={'fontSize': '1.2rem', 'lineHeight': '1.7', 'color': colors['text'], 'marginBottom': '1rem'}
                        ),
                        html.P(
                            "This dashboard presents a comprehensive analysis of solar radiation potential across La Palma's "
                            "19 meteorological stations, utilizing machine learning to forecast solar radiation where direct "
                            "measurements are unavailable.",
                            style={'fontSize': '1.2rem', 'lineHeight': '1.7', 'color': colors['text']}
                        )
                    ]
                ),
                
                # Problem statement card
                html.Div(
                    style={
                        'backgroundColor': 'white',
                        'padding': '2rem',
                        'borderRadius': '8px',
                        'boxShadow': '0 2px 8px rgba(0,0,0,0.1)',
                        'marginBottom': '2rem'
                    },
                    children=[
                        html.H3(
                            '⚡ Energy Challenge',
                            style={'color': colors['accent'], 'marginBottom': '1rem', 'fontWeight': '600'}
                        ),
                        html.P(
                            "Compare the stark contrast between La Palma's fossil fuel-dominated energy mix and "
                            "Spain's progressively diversified national electricity generation:",
                            style={'fontSize': '1.15rem', 'lineHeight': '1.7', 'color': colors['text'], 'marginBottom': '1.5rem'}
                        ),
                    ]
                ),
                
                # Charts
                html.Div(
                    style={'marginBottom': '2rem'},
                    children=[
                        dcc.Graph(
                            id="lapalma-mix",
                            figure=render100StackedChart(lpmix_percentage, "La Palma"),
                            config={'displayModeBar': False}
                        )
                    ]
                ),
                html.Div(
                    style={'marginBottom': '2rem'},
                    children=[
                        dcc.Graph(
                            id="national-mix",
                            figure=render100StackedChart(esmix_percentage, "Spain National"),
                            config={'displayModeBar': False}
                        )
                    ]
                ),
                
                # Opportunity card
                html.Div(
                    style={
                        'backgroundColor': 'white',
                        'padding': '2rem',
                        'borderRadius': '8px',
                        'boxShadow': '0 2px 8px rgba(0,0,0,0.1)',
                        'marginBottom': '2rem'
                    },
                    children=[
                        html.H3(
                            '💡 Research Opportunity',
                            style={'color': colors['secondary'], 'marginBottom': '1rem', 'fontWeight': '600'}
                        ),
                        html.P(
                            "While La Palma's solar capacity has remained a small, constant fraction over the years, "
                            "the island possesses significant untapped solar potential. This study addresses a critical data gap:",
                            style={'fontSize': '1.15rem', 'lineHeight': '1.7', 'color': colors['text'], 'marginBottom': '1rem'}
                        ),
                        html.Ul(
                            style={'fontSize': '1.1rem', 'lineHeight': '1.9', 'color': colors['text']},
                            children=[
                                html.Li("📍 19 meteorological stations across the island"),
                                html.Li("⚠️ Only 1 station (loscanarios) measures solar radiation directly"),
                                html.Li("🤖 Machine learning model trained to predict radiation at all 18 other stations"),
                                html.Li("📊 Comprehensive analysis of temporal and spatial radiation patterns"),
                                html.Li("🎯 Foundation for informed renewable energy planning and investment decisions")
                            ]
                        )
                    ]
                ),
                
                # Key features card
                html.Div(
                    style={
                        'backgroundColor': '#E3F2FD',
                        'padding': '2rem',
                        'borderRadius': '8px',
                        'border': f'2px solid {colors["primary"]}'
                    },
                    children=[
                        html.H3(
                            '🚀 What This Dashboard Offers',
                            style={'color': colors['primary'], 'marginBottom': '1rem', 'fontWeight': '600'}
                        ),
                        html.Div(
                            style={'display': 'grid', 'gridTemplateColumns': 'repeat(auto-fit, minmax(250px, 1fr))', 'gap': '1rem'},
                            children=[
                                html.Div([
                                    html.H4('📊 Data Visualization', style={'color': colors['primary'], 'fontSize': '1.2rem'}),
                                    html.P('Interactive charts and maps of meteorological data', style={'fontSize': '1.05rem'})
                                ]),
                                html.Div([
                                    html.H4('🗺️ Geographic Analysis', style={'color': colors['primary'], 'fontSize': '1.2rem'}),
                                    html.P('Station locations and spatial distribution', style={'fontSize': '1.05rem'})
                                ]),
                                html.Div([
                                    html.H4('🤖 ML Predictions', style={'color': colors['primary'], 'fontSize': '1.2rem'}),
                                    html.P('XGBoost-powered solar radiation forecasts', style={'fontSize': '1.05rem'})
                                ]),
                                html.Div([
                                    html.H4('📈 Trend Analysis', style={'color': colors['primary'], 'fontSize': '1.2rem'}),
                                    html.P('Temporal patterns and seasonal variations', style={'fontSize': '1.05rem'})
                                ])
                            ]
                        )
                    ]
                )
            ]
        )
    
    elif tab == 'tab-2':
        return html.Div(
            style={'padding': '1rem'},
            children=[
                # Header card
                html.Div(
                    style={
                        'backgroundColor': 'white',
                        'padding': '2rem',
                        'borderRadius': '8px',
                        'boxShadow': '0 2px 8px rgba(0,0,0,0.1)',
                        'marginBottom': '2rem'
                    },
                    children=[
                        html.H3(
                            '🗺️ Meteorological Station Network',
                            style={'color': colors['primary'], 'marginBottom': '1rem', 'fontWeight': '600'}
                        ),
                        html.P(
                            f"La Palma's meteorological monitoring network consists of {len(config.STATION_NAMES)} strategically "
                            "distributed weather stations that continuously collect data on temperature, humidity, wind patterns, "
                            "precipitation, and other atmospheric variables.",
                            style={'fontSize': '1.15rem', 'lineHeight': '1.7', 'color': colors['text'], 'marginBottom': '1rem'}
                        ),
                        html.Div(
                            style={
                                'backgroundColor': '#FFF3E0',
                                'padding': '1rem',
                                'borderRadius': '6px',
                                'borderLeft': f'4px solid {colors["accent"]}',
                                'marginTop': '1rem'
                            },
                            children=[
                                html.P(
                                    "⚠️ Important: Of these 19 stations, only loscanarios records "
                                    "direct solar radiation measurements. The ML model uses data from this station to predict "
                                    "radiation values at all other locations.",
                                    style={'margin': '0', 'fontSize': '1.1rem', 'color': colors['text']}
                                )
                            ]
                        )
                    ]
                ),
                
                # Map
                html.Div(
                    style={
                        'backgroundColor': 'white',
                        'padding': '1rem',
                        'borderRadius': '8px',
                        'boxShadow': '0 2px 8px rgba(0,0,0,0.1)'
                    },
                    children=[
                        dcc.Graph(
                            id="sensor-map",
                            figure=display_map(loc_df),
                            config={'displayModeBar': True, 'displaylogo': False}
                        )
                    ]
                ),
                
                # Station info card
                html.Div(
                    style={
                        'backgroundColor': 'white',
                        'padding': '2rem',
                        'borderRadius': '8px',
                        'boxShadow': '0 2px 8px rgba(0,0,0,0.1)',
                        'marginTop': '2rem'
                    },
                    children=[
                        html.H4(
                            '📍 Station Coverage',
                            style={'color': colors['text'], 'marginBottom': '1rem', 'fontWeight': '600'}
                        ),
                        html.P(
                            "The stations are distributed across varying altitudes and microclimates throughout La Palma, "
                            "providing comprehensive coverage of the island's diverse meteorological conditions. This spatial "
                            "distribution enables detailed analysis of how weather patterns and solar radiation vary across "
                            "different geographic zones.",
                            style={'fontSize': '1.15rem', 'lineHeight': '1.7', 'color': colors['text']}
                        )
                    ]
                )
            ]
        )
    
    elif tab == 'tab-3':
        return html.Div(
            style={'padding': '1rem'},
            children=[
                # Header card
                html.Div(
                    style={
                        'backgroundColor': 'white',
                        'padding': '2rem',
                        'borderRadius': '8px',
                        'boxShadow': '0 2px 8px rgba(0,0,0,0.1)',
                        'marginBottom': '2rem'
                    },
                    children=[
                        html.H3(
                            '📊 Exploratory Data Analysis',
                            style={'color': colors['primary'], 'marginBottom': '1rem', 'fontWeight': '600'}
                        ),
                        html.P(
                            "Explore meteorological measurements from any station using interactive visualizations. "
                            "Analyze patterns over time, compare seasonal variations, and examine daily cycles of "
                            "temperature, humidity, wind speed, and other weather variables.",
                            style={'fontSize': '1.15rem', 'lineHeight': '1.7', 'color': colors['text'], 'marginBottom': '1.5rem'}
                        ),
                        html.H5(
                            'Select Visualization Type:',
                            style={'color': colors['text'], 'marginBottom': '1rem', 'fontWeight': '500', 'fontSize': '1.2rem'}
                        ),
                        dcc.RadioItems(
                            id="select-plot-type",
                            options=[
                                {'label': ' 📈 Time Series - Track variables over time', 'value': 'timeseries'},
                                {'label': ' 🗺️ 3D Surface Map - Daily patterns across dates', 'value': 'surface map'},
                                {'label': " 📦 Box Plot - Yearly distribution comparison", 'value': "boxplot"},
                            ],
                            value='surface map',
                            labelStyle={
                                'display': 'block',
                                'padding': '0.75rem',
                                'margin': '0.5rem 0',
                                'borderRadius': '6px',
                                'cursor': 'pointer',
                                'fontSize': '1rem'
                            },
                            inputStyle={'marginRight': '0.75rem'}
                        )
                    ]
                ),
                html.Div(id="render-select-plot-type")
            ]
        )
    
    elif tab == 'tab-4':
        return html.Div(
            style={'padding': '1rem'},
            children=[
                # Model overview card
                html.Div(
                    style={
                        'backgroundColor': 'white',
                        'padding': '2rem',
                        'borderRadius': '8px',
                        'boxShadow': '0 2px 8px rgba(0,0,0,0.1)',
                        'marginBottom': '2rem'
                    },
                    children=[
                        html.H3(
                            '🤖 Machine Learning Model Development',
                            style={'color': colors['primary'], 'marginBottom': '1rem', 'fontWeight': '600'}
                        ),
                        html.P(
                            "The core challenge: Of La Palma's 19 meteorological stations, only loscanarios records "
                            "direct solar radiation measurements—critical data for any photovoltaic feasibility study.",
                            style={'fontSize': '1.15rem', 'lineHeight': '1.7', 'color': colors['text'], 'marginBottom': '1rem'}
                        ),
                        html.P(
                            "Our solution leverages machine learning to bridge this data gap. Using historical data from "
                            "the loscanarios station, we trained an Extreme Gradient Boosting (XGBoost) regression model "
                            "to predict solar radiation based on commonly-measured meteorological variables.",
                            style={'fontSize': '1.15rem', 'lineHeight': '1.7', 'color': colors['text']}
                        )
                    ]
                ),
                
                # Model features card
                html.Div(
                    style={
                        'backgroundColor': '#E8F5E9',
                        'padding': '2rem',
                        'borderRadius': '8px',
                        'border': f'2px solid {colors["secondary"]}',
                        'marginBottom': '2rem'
                    },
                    children=[
                        html.H4(
                            '📋 Model Input Features',
                            style={'color': colors['secondary'], 'marginBottom': '1rem', 'fontWeight': '600'}
                        ),
                        html.P(
                            "The XGBoost model uses the following meteorological variables, all available at every station:",
                            style={'fontSize': '1.15rem', 'marginBottom': '1rem', 'color': colors['text']}
                        ),
                        html.Div(
                            style={'display': 'grid', 'gridTemplateColumns': 'repeat(auto-fit, minmax(200px, 1fr))', 'gap': '1rem'},
                            children=[
                                html.Div(['🌡️ Temperature (temp)'], style={'padding': '0.5rem', 'backgroundColor': 'white', 'borderRadius': '4px'}),
                                html.Div(['💧 Humidity (hum)'], style={'padding': '0.5rem', 'backgroundColor': 'white', 'borderRadius': '4px'}),
                                html.Div(['💨 Wind Speed (wind)'], style={'padding': '0.5rem', 'backgroundColor': 'white', 'borderRadius': '4px'}),
                                html.Div(['🌪️ Max Wind (maxwind)'], style={'padding': '0.5rem', 'backgroundColor': 'white', 'borderRadius': '4px'}),
                                html.Div(['🧭 Wind Direction (winddir)'], style={'padding': '0.5rem', 'backgroundColor': 'white', 'borderRadius': '4px'}),
                                html.Div(['🌧️ Rainfall (rain)'], style={'padding': '0.5rem', 'backgroundColor': 'white', 'borderRadius': '4px'}),
                                html.Div(['🕐 Hour of Day'], style={'padding': '0.5rem', 'backgroundColor': 'white', 'borderRadius': '4px'}),
                                html.Div(['📅 Month of Year'], style={'padding': '0.5rem', 'backgroundColor': 'white', 'borderRadius': '4px'})
                            ]
                        )
                    ]
                ),
                
                # Model performance card
                html.Div(
                    style={
                        'backgroundColor': 'white',
                        'padding': '2rem',
                        'borderRadius': '8px',
                        'boxShadow': '0 2px 8px rgba(0,0,0,0.1)',
                        'marginBottom': '2rem'
                    },
                    children=[
                        html.H3(
                            '📊 Model Performance Metrics',
                            style={'color': colors['primary'], 'marginBottom': '1rem', 'fontWeight': '600'}
                        ),
                        html.P(
                            "Multiple regression algorithms were evaluated to identify the optimal approach. "
                            "The table below compares their performance using standard error metrics:",
                            style={'fontSize': '1.15rem', 'lineHeight': '1.7', 'color': colors['text'], 'marginBottom': '1.5rem'}
                        ),
                        html.Div(
                            style={'overflowX': 'auto'},
                            children=[generate_table(error_metrics)]
                        ),
                        html.Div(
                            style={
                                'backgroundColor': '#E3F2FD',
                                'padding': '1rem',
                                'borderRadius': '6px',
                                'marginTop': '1rem',
                                'borderLeft': f'4px solid {colors["primary"]}'
                            },
                            children=[
                                html.P(
                                    "✅ Best Performer: Extreme Gradient Boosting achieved the lowest RMSE (74.02 W/m²) "
                                    "and MAE (40.76 W/m²), making it the selected model for radiation forecasting.",
                                    style={'margin': '0', 'fontWeight': '500', 'color': colors['text']}
                                )
                            ]
                        )
                    ]
                ),
                
                # Validation charts
                html.Div(
                    style={
                        'backgroundColor': 'white',
                        'padding': '2rem',
                        'borderRadius': '8px',
                        'boxShadow': '0 2px 8px rgba(0,0,0,0.1)',
                        'marginBottom': '1rem'
                    },
                    children=[
                        html.H3(
                            '📈 Model Validation Results',
                            style={'color': colors['primary'], 'marginBottom': '1rem', 'fontWeight': '600'}
                        ),
                        html.P(
                            "Comparison of actual measured radiation vs. model predictions on the test dataset from loscanarios station:",
                            style={'fontSize': '1.15rem', 'lineHeight': '1.7', 'color': colors['text'], 'marginBottom': '1.5rem'}
                        ),
                        dcc.Graph(
                            id="scatter-model",
                            figure=px.scatter(
                                XGBR_df,
                                x="test data",
                                y="model predicted data",
                                title="Predicted vs Actual Solar Radiation",
                                labels={"test data": "Actual Radiation (W/m²)", "model predicted data": "Predicted Radiation (W/m²)"}
                            ),
                            config={'displayModeBar': False}
                        ),
                        dcc.Graph(
                            id="timeseries-model",
                            figure=px.line(
                                XGBR_df,
                                y=["test data", "model predicted data"],
                                title="Time Series: Actual vs Predicted Radiation",
                                labels={"value": "Radiation (W/m²)", "variable": "Data Source"}
                            ),
                            config={'displayModeBar': False}
                        )
                    ]
                )
            ]
        )
    
    elif tab == "tab-5":
        return html.Div(
            style={'padding': '1rem'},
            children=[
                # Header card
                html.Div(
                    style={
                        'backgroundColor': 'white',
                        'padding': '2rem',
                        'borderRadius': '8px',
                        'boxShadow': '0 2px 8px rgba(0,0,0,0.1)',
                        'marginBottom': '2rem'
                    },
                    children=[
                        html.H3(
                            '📈 Solar Radiation Predictions Across All Stations',
                            style={'color': colors['primary'], 'marginBottom': '1rem', 'fontWeight': '600'}
                        ),
                        html.P(
                            "Using the trained XGBoost model, we generated solar radiation forecasts for all 18 stations "
                            "that lack direct radiation measurements. These predictions enable comprehensive solar resource "
                            "assessment across the entire island.",
                            style={'fontSize': '1.15rem', 'lineHeight': '1.7', 'color': colors['text'], 'marginBottom': '1rem'}
                        ),
                        html.P(
                            "Select a station below to view its predicted radiation profile over time. The predictions capture "
                            "seasonal variations, daily cycles, and location-specific patterns based on local meteorological conditions.",
                            style={'fontSize': '1.15rem', 'lineHeight': '1.7', 'color': colors['text']}
                        )
                    ]
                ),
                
                # Station selector card
                html.Div(
                    style={
                        'backgroundColor': 'white',
                        'padding': '2rem',
                        'borderRadius': '8px',
                        'boxShadow': '0 2px 8px rgba(0,0,0,0.1)',
                        'marginBottom': '2rem'
                    },
                    children=[
                        html.H4(
                            '🎯 Select Weather Station',
                            style={'color': colors['text'], 'marginBottom': '1rem', 'fontWeight': '600'}
                        ),
                        html.P(
                            f"Choose from {len(config.STATION_NAMES_NO_LOSCANARIOS)} stations to explore their predicted solar radiation patterns:",
                            style={'fontSize': '1.1rem', 'marginBottom': '1rem', 'color': colors['text_secondary']}
                        ),
                        dcc.Dropdown(
                            id="choose-station",
                            options=[{"label": x.replace('-', ' ').title(), "value": x} for x in sorted(config.STATION_NAMES_NO_LOSCANARIOS)],
                            value="fagundo",
                            style={
                                'fontSize': '1rem',
                                'padding': '0.5rem'
                            }
                        )
                    ]
                ),
                
                # Prediction chart
                html.Div(
                    style={
                        'backgroundColor': 'white',
                        'padding': '1.5rem',
                        'borderRadius': '8px',
                        'boxShadow': '0 2px 8px rgba(0,0,0,0.1)'
                    },
                    children=[
                        dcc.Graph(
                            id="plot-choose-station",
                            config={'displayModeBar': True, 'displaylogo': False}
                        )
                    ]
                ),
                
                # Interpretation guide
                html.Div(
                    style={
                        'backgroundColor': '#FFF3E0',
                        'padding': '1.5rem',
                        'borderRadius': '8px',
                        'marginTop': '2rem',
                        'border': f'2px solid {colors["accent"]}'
                    },
                    children=[
                        html.H4(
                            '💡 Interpreting the Results',
                            style={'color': colors['accent'], 'marginBottom': '1rem', 'fontWeight': '600'}
                        ),
                        html.Ul(
                            style={'fontSize': '1.1rem', 'lineHeight': '1.9', 'color': colors['text'], 'margin': '0'},
                            children=[
                                html.Li("Higher radiation values indicate greater solar energy potential for that location and time period"),
                                html.Li("Seasonal patterns reflect the island's climate and sun exposure throughout the year"),
                                html.Li("Location-specific variations reveal how topography and local weather affect solar resources"),
                                html.Li("These predictions serve as a preliminary assessment for renewable energy planning and site selection")
                            ]
                        )
                    ]
                )
            ]
        )

# Render plot type selection
@app.callback(Output("render-select-plot-type", "children"),
              Input("select-plot-type", "value"))
def renderPlotType(plotType):
    if plotType == "timeseries":
        return html.Div(
            style={
                'backgroundColor': 'white',
                'padding': '2rem',
                'borderRadius': '8px',
                'boxShadow': '0 2px 8px rgba(0,0,0,0.1)'
            },
            children=[
                html.H4(
                    '📈 Time Series Analysis',
                    style={'color': colors['primary'], 'marginBottom': '1rem', 'fontWeight': '600'}
                ),
                html.P(
                    'Track how meteorological variables change over time at a specific station.',
                    style={'fontSize': '1.1rem', 'color': colors['text_secondary'], 'marginBottom': '1.5rem'}
                ),
                html.Div(
                    style={'marginBottom': '1.5rem'},
                    children=[
                        html.Label('Select Station:', style={'fontWeight': '500', 'marginBottom': '0.5rem', 'display': 'block'}),
                        dcc.Dropdown(
                            id="select-sensor",
                            options=[{"label": x.replace('-', ' ').title(), "value": x} for x in sorted(loc_df["station_name"])],
                            value="loscanarios",
                            style={'fontSize': '1rem'}
                        )
                    ]
                ),
                html.Div(
                    style={'marginBottom': '1.5rem'},
                    children=[
                        html.Label('Select Variable:', style={'fontWeight': '500', 'marginBottom': '0.5rem', 'display': 'block'}),
                        dcc.RadioItems(
                            id="select-feature",
                            options=[{"label": f" {x.capitalize()}", "value": x} for x in stations["loscanarios"].columns[1:-2]],
                            value="temp",
                            labelStyle={'display': 'inline-block', 'marginRight': '1.5rem', 'fontSize': '0.95rem'},
                            inputStyle={'marginRight': '0.5rem'}
                        )
                    ]
                ),
                dcc.Graph(
                    id="timeseries",
                    config={'displayModeBar': True, 'displaylogo': False}
                )
            ]
        )
    elif plotType == "surface map":
        return html.Div(
            style={
                'backgroundColor': 'white',
                'padding': '2rem',
                'borderRadius': '8px',
                'boxShadow': '0 2px 8px rgba(0,0,0,0.1)'
            },
            children=[
                html.H4(
                    '🗺️ 3D Surface Map',
                    style={'color': colors['primary'], 'marginBottom': '1rem', 'fontWeight': '600'}
                ),
                html.P(
                    'Visualize daily patterns of variables across dates in an interactive 3D surface plot.',
                    style={'fontSize': '1.1rem', 'color': colors['text_secondary'], 'marginBottom': '1.5rem'}
                ),
                html.Div(
                    style={'marginBottom': '1.5rem'},
                    children=[
                        html.Label('Select Station:', style={'fontWeight': '500', 'marginBottom': '0.5rem', 'display': 'block'}),
                        dcc.Dropdown(
                            id="select-sensor",
                            options=[{"label": x.replace('-', ' ').title(), "value": x} for x in sorted(loc_df["station_name"])],
                            value="loscanarios",
                            style={'fontSize': '1rem'}
                        )
                    ]
                ),
                html.Div(
                    style={'marginBottom': '1.5rem'},
                    children=[
                        html.Label('Select Variable:', style={'fontWeight': '500', 'marginBottom': '0.5rem', 'display': 'block'}),
                        dcc.RadioItems(
                            id="select-feature",
                            options=[{"label": f" {x.capitalize()}", "value": x} for x in stations["loscanarios"].columns[1:-2]],
                            value="temp",
                            labelStyle={'display': 'inline-block', 'marginRight': '1.5rem', 'fontSize': '0.95rem'},
                            inputStyle={'marginRight': '0.5rem'}
                        )
                    ]
                ),
                dcc.Graph(
                    id="surface",
                    config={'displayModeBar': True, 'displaylogo': False}
                )
            ]
        )       
    elif plotType == "boxplot":
        return html.Div(
            style={
                'backgroundColor': 'white',
                'padding': '2rem',
                'borderRadius': '8px',
                'boxShadow': '0 2px 8px rgba(0,0,0,0.1)'
            },
            children=[
                html.H4(
                    '📦 Box Plot Analysis',
                    style={'color': colors['primary'], 'marginBottom': '1rem', 'fontWeight': '600'}
                ),
                html.P(
                    'Compare statistical distributions of variables across different years.',
                    style={'fontSize': '1.1rem', 'color': colors['text_secondary'], 'marginBottom': '1.5rem'}
                ),
                html.Div(
                    style={'marginBottom': '1.5rem'},
                    children=[
                        html.Label('Select Station:', style={'fontWeight': '500', 'marginBottom': '0.5rem', 'display': 'block'}),
                        dcc.Dropdown(
                            id="select-sensor",
                            options=[{"label": x.replace('-', ' ').title(), "value": x} for x in sorted(loc_df["station_name"])],
                            value="loscanarios",
                            style={'fontSize': '1rem'}
                        )
                    ]
                ),
                html.Div(
                    style={'marginBottom': '1.5rem'},
                    children=[
                        html.Label('Select Variable:', style={'fontWeight': '500', 'marginBottom': '0.5rem', 'display': 'block'}),
                        dcc.RadioItems(
                            id="select-feature",
                            options=[{"label": f" {x.capitalize()}", "value": x} for x in stations["loscanarios"].columns[1:-2]],
                            value="temp",
                            labelStyle={'display': 'inline-block', 'marginRight': '1.5rem', 'fontSize': '0.95rem'},
                            inputStyle={'marginRight': '0.5rem'}
                        )
                    ]
                ),
                dcc.Graph(
                    id="boxplot",
                    config={'displayModeBar': True, 'displaylogo': False}
                )
            ]
        )         
        
#render-select-plot-type
@app.callback(Output("timeseries", "figure"),
              Input("select-sensor", "value"),
              Input("select-feature", "value"))
def displayTimeseries(sensor, feature):
    return display_timeseries(stations, sensor, feature)


@app.callback(Output("surface", "figure"),
              Input("select-sensor", "value"),
              Input("select-feature", "value"))
def displaySurface(sensor, feature):
    return display_surface(stations, sensor, feature)


@app.callback(Output("boxplot", "figure"),
              Input("select-sensor", "value"),
              Input("select-feature", "value"))
def renderBoxplot(sensor, feature):
    return render_boxplot(stations, sensor, feature)


@app.callback(Output("plot-choose-station", "figure"),
              Input("choose-station", "value"))
def renderModelPrediction(station):
    return render_model_prediction(model_results, station)

if __name__ == '__main__':
    app.run_server(debug=True)
