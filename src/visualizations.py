# -*- coding: utf-8 -*-
"""
Visualization functions for La Palma Solar Radiation Forecasting
"""

import numpy as np
import plotly.express as px
import plotly.graph_objs as go
from . import config


def render100StackedChart(df, title):
    """
    Render a 100% stacked bar chart for electricity generation mix
    
    Args:
        df: DataFrame with electricity generation data
        title: Chart title prefix
        
    Returns:
        plotly.graph_objs.Figure: Stacked bar chart figure
    """
    fig = go.Figure()
    for col in df.columns:
        fig.add_trace(go.Bar(
            y=df[col],
            x=df.index,
            name=col
        ))
    fig.update_layout(
        yaxis=dict(
            title_text=title + " Electricity Generation Mix",
            ticktext=["0%", "20%", "40%", "60%", "80%", "100%"],
            tickvals=[0, 20, 40, 60, 80, 100],
            tickmode="array",
            titlefont=dict(size=15),
        ),
        autosize=True,
        title={
            'text': title + " Electricity Generation Mix",
            'y': 0.96,
            'x': 0.5,
            'xanchor': 'center',
            'yanchor': 'top'
        },
        barmode='relative'
    )
    return fig


def display_map(loc_df):
    """
    Display an interactive map of weather stations
    
    Args:
        loc_df: DataFrame with station locations
        
    Returns:
        plotly.graph_objs.Figure: Map figure
    """
    fig = px.scatter_mapbox(
        loc_df,
        lat="lat",
        lon="long",
        hover_data=["station_name"],
        color=loc_df["station_name"],
        size="size",
        zoom=config.MAP_ZOOM_LEVEL
    )
    fig.update_layout(mapbox_style="open-street-map")
    fig.update_layout(margin={"r": 0, "t": 0, "l": 0, "b": 0})
    return fig


def display_timeseries(stations, sensor, feature):
    """
    Display timeseries plot for a specific feature and sensor
    
    Args:
        stations: Dictionary of station DataFrames
        sensor: Station name
        feature: Feature to plot
        
    Returns:
        plotly.graph_objs.Figure: Timeseries figure
    """
    data_filt = stations[sensor][[feature]].copy()
    data_filt = data_filt.dropna()
    data_filt["Date"] = data_filt.index
    fig = px.line(data_filt, x=data_filt["Date"], y=data_filt[feature])
    fig.update_layout(title_text="Raw Timeseries of: " + feature)
    return fig


def display_surface(stations, sensor, feature):
    """
    Display 3D surface plot for daily patterns over time
    
    Args:
        stations: Dictionary of station DataFrames
        sensor: Station name
        feature: Feature to plot
        
    Returns:
        plotly.graph_objs.Figure: 3D surface figure
    """
    if feature not in stations[sensor].columns:
        return go.Figure()
    
    features = [feature, "Hour"]
    df_map = stations[sensor][features]
    df_map.index = df_map.index.date
    df_map_pivot = df_map.pivot(columns="Hour")
    df_map_pivot.dropna()
    
    fig = go.Figure(data=[go.Surface(
        z=df_map_pivot.values,
        x=np.array(range(24)),
        y=df_map.index
    )])
    
    fig.update_layout(
        autosize=False,
        width=1500,
        height=800,
    )
    
    fig.update_layout(scene=dict(
        xaxis_title='Hour',
        yaxis_title='Date',
        zaxis_title=feature,
    ))
    
    fig.update_layout(
        title={
            'text': str("Daily " + features[0] + " over time"),
            'y': 0.9,
            'x': 0.5,
            'xanchor': 'center',
            'yanchor': 'top'
        },
        xaxis_title={"text": "Hour"},
        yaxis_title="Date",
    )
    return fig


def render_boxplot(stations, sensor, feature):
    """
    Render boxplot for feature distribution by year
    
    Args:
        stations: Dictionary of station DataFrames
        sensor: Station name
        feature: Feature to plot
        
    Returns:
        plotly.graph_objs.Figure: Boxplot figure
    """
    data_filt = stations[sensor][[feature]]
    fig = px.box(data_filt, x=data_filt.index.year, y=data_filt[feature])
    fig.update_layout(
        title_text="Boxplot of " + sensor + " for the years recorded: " + feature
    )
    fig.update_xaxes(title_text='Years')
    return fig


def render_model_prediction(model_results, station):
    """
    Render model prediction timeseries
    
    Args:
        model_results: Dictionary of model prediction DataFrames
        station: Station name
        
    Returns:
        plotly.graph_objs.Figure: Prediction timeseries figure
    """
    fig = px.line(model_results[station], y=model_results[station][station])
    return fig


def multipleTimeseries(stations, features, station):
    """
    Display multiple timeseries with range slider (currently unused but kept for future use)
    
    Args:
        stations: Dictionary of station DataFrames
        features: Feature to plot
        station: Station name
        
    Returns:
        plotly.graph_objs.Figure: Timeseries figure with range slider
    """
    data_filt = stations[station][[features]]
    fig = px.line(data_filt, x=data_filt.index, y=data_filt)
    fig.update_layout(title_text="Raw Timeseries with Range Slider")
    fig.update_layout(
        xaxis=dict(
            rangeselector=dict(
                buttons=list([
                    dict(count=1, label="1m", step="month", stepmode="backward"),
                    dict(count=6, label="6m", step="month", stepmode="backward"),
                    dict(count=1, label="YTD", step="year", stepmode="todate"),
                    dict(count=1, label="1y", step="year", stepmode="backward"),
                    dict(step="all")
                ])
            ),
            rangeslider=dict(visible=True),
            type="date"
        )
    )
    return fig
