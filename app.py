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

external_stylesheets = ["https://codepen.io/chriddyp/pen/bWLwgP.css"]

app = dash.Dash(__name__, external_stylesheets=external_stylesheets)

# colors = {
#     'background': '#1A5276',
#     'text': '#FFFF99 '
#     }

server = app.server

app.layout = html.Div(children=[
    html.H3(children="Solar energy potential and radiation forecasting in La Palma, Canarias",
            style={
            'textAlign': 'center',
            "font-weight":"bold"
        }),
    dcc.Tabs(
        id='tabs', 
        value='tab-1', 
        children=[
            dcc.Tab(label='Introduction', value='tab-1'),
            dcc.Tab(label='Meterological Stations Map', value='tab-2'),
            dcc.Tab(label="Exploratory Data Analysis", value = "tab-3"),
            dcc.Tab(label="Building the Model", value = "tab-4"),
            dcc.Tab(label="Model Results", value = "tab-5"),
            ]
        ),
    html.Div(
        id='tabs-content'
        )
])

#RENDER TABS
@app.callback(Output(component_id='tabs-content', component_property='children'), #explicit sintax to remember how the callback works
              Input(component_id='tabs', component_property='value'))

def render_tab(tab):
    if tab == 'tab-1':
        return html.Div([
            html.H5('Purpose of the study',
                    style = {
                        "font-weight":"bold"}
                    ),
            html.H6('The electricity generation mix of La Palma in the Canary Islands Archipelago is extremely reliant on fossil fuels, with little change in the past decade.'
                    + "The spanish national electricity mix, on the other hand, is very different and has been improving constantly in the last 30 years, as evidenced by the plots."),
            dcc.Graph(
                id="lapalma-mix",
                figure=render100StackedChart(lpmix_percentage, "La Palma")
            ),
            dcc.Graph(
                id="national-mix",
                figure=render100StackedChart(esmix_percentage, "Spain National")
            ),
            html.H5("Opportunity",
                    style = {
                     "font-weight":"bold"}),
            html.H6("The solar capacity has been a very small, constant fraction in the past years, despite the abundance of the resource."),
            html.H6(" The purpose of this study is to provide a preliminary assessment of the resource, by studying the readings of different sensors located around the island"),
            html.H5("La Palma Weather Sensors",
                    style = {
                     "font-weight":"bold"}),
            html.H6("On the island there are in total 19 sensors with readings of several metereological features, however only one of them has readings for normal total irradiation. To address this issue and to provide an estimate of the solar resource in the island, a regression model will be built using the years of radiation data of the one sensor, and then the model will be used to forecast the data in the other sensors"),
        ])
    
    elif tab == 'tab-2': 
        return html.Div([
            html.H5("Map of the sensors analysed",
                    style = {
                     "font-weight":"bold"}
                    ),
            dcc.Graph(
                id = "sensor-map",
                figure = display_map(loc_df)),
            # html.H6("Of all the sensors, only the sensor -loscanarios- records normal direct irradiation"),
            # html.H5("Exploratory Data Analysis of all the data recorded by the sensors"),
            # html.H6("Which sensor do you want to visualize?"),
            # html.Div(
            #     id = "sensor-content"
            #     ),
        ])
    
    elif tab == 'tab-3': 
        return html.Div([
            html.H5('Exploratory Data Analysis on cleaned data',
                    style = {
                     "font-weight":"bold"}),
            html.H6("WHich plot type do you want?"),
            dcc.RadioItems(
                id = "select-plot-type",
                options = [
                    {'label': "timeseries", 'value': 'timeseries'},
                    {'label': 'surface map', 'value': 'surface map'},
                    {"label": "boxplot", "value": "boxplot"},
                    ],
                value = 'surface map',
                labelStyle={'display': 'inline-block'},
                ),
            html.Div(
                id = "render-select-plot-type"
                )            
        ])
    
    elif tab == 'tab-4':
        return html.Div([
            html.H5("Radiation forecasting model of the station loscanarios",
                    style = {
                     "font-weight":"bold"}),
            html.H6("The main issue of the sensors around the island is that out of 19, only one has recordings of normal direct radiation, essential to perform any feasibility study for PV installments."),
            html.H6("To overcome this, using the data of the sensor 'loscanarios', a regression model will be built using the features 'hum', 'wind', 'maxwind', 'winddir', 'rain', 'radiation', 'temp', 'Hour', 'Month'."),
            html.H6("As all these features are present in all the other sensors, this model will be used to retrofit the radiation according to the values of the other columns, allowing to visualize the radiation in different parts of the island and providing a preliminary analysis of the solar resource assessment"),
            html.H5("Error metrics", 
                    style = {
                     "font-weight":"bold"}),
            html.H6("In the table below are summarized the error metrics of the model developed, as well as a scatterplot and timeseries comparison of the test data vs predicted data"),
            generate_table(error_metrics),
            html.H6("Test data vs Model Predicted data for the monitoring station of loscanarios",
                    style = {
                     "font-weight":"bold"}),
            dcc.Graph(
                id = "scatter-model",
                figure = px.scatter(XGBR_df, x="test data", y = "model predicted data")),
            dcc.Graph(
                id = "timeseries-model",
                figure = px.line(XGBR_df, y=["test data", "model predicted data"])),
            ])
    
    elif tab == "tab-5":
        return html.Div([
            html.H5("Radiation for all sensors",
                    style = {
                     "font-weight":"bold"}),
            html.H6("After having built the model on the data of the sensor 'loscanarios', using the method 'Extreme Gradient Boosting', chosen according to the error metrics, the following radiation profiles were obtained for the other sensors."),
            html.H6("Choose Sensor: "),
            dcc.Dropdown(
                id="choose-station",
                options=[{"label": x, "value": x} for x in config.STATION_NAMES_NO_LOSCANARIOS],
                value="fagundo"
            ),
            dcc.Graph(
                id = "plot-choose-station")
        ])

#render-select-sensor
@app.callback(Output("render-select-plot-type", "children"),
              Input("select-plot-type", "value"))

def renderPlotType(plotType):
    if plotType == "timeseries":
        return html.Div([
            html.H6("Which sensor?"),
            html.Div([
                dcc.Dropdown(
                    id = "select-sensor",
                    options = [{"label":x, "value":x} for x in loc_df["station_name"]],
                    value = "loscanarios",
                    ),
                dcc.RadioItems(
                    id = "select-feature", #should return list of strings
                    options = [{"label":x, "value":x} for x in stations["loscanarios"].columns[1:-2]],
                    value = "temp",
                    labelStyle={'display': 'inline-block'},
                    ),
                ]),
            dcc.Graph(
                id = "timeseries"
                ),
            ])
    elif plotType == "surface map":
        return html.Div([
            html.H6("Which sensor?"),
            html.Div([
                dcc.Dropdown(
                    id = "select-sensor",
                    options = [{"label":x, "value":x} for x in loc_df["station_name"]],
                    value = "loscanarios",
                    ),
                dcc.RadioItems(
                    id = "select-feature",
                    options = [{"label":x, "value":x} for x in stations["loscanarios"].columns[1:-2]],
                    value = "temp",
                    labelStyle={'display': 'inline-block'},
                    ),
                ]),
            dcc.Graph(
                id = "surface")
            ])       
    elif plotType == "boxplot":
        return html.Div([
            html.H6("Which sensor?"),
            html.Div([
                dcc.Dropdown(
                    id = "select-sensor",
                    options = [{"label":x, "value":x} for x in loc_df["station_name"]],
                    value = "loscanarios",
                    ),
                dcc.RadioItems(
                    id = "select-feature",
                    options = [{"label":x, "value":x} for x in stations["loscanarios"].columns[1:-2]],
                    value = "temp",
                    labelStyle={'display': 'inline-block'},
                    ),
                ]),
            dcc.Graph(
                id = "boxplot")
            ])         
        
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
