
# Module 04 Lab 04
# Practice Exercise - Flight Details Statistics Dashboard

# Import libraries
import pandas as pd
import dash
from dash import dcc, html
from dash.dependencies import Input, Output
import plotly.express as px


# Read airline dataset
airline_data = pd.read_csv(
    'https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/'
    'IBMDeveloperSkillsNetwork-DV0101EN-SkillsNetwork/Data%20Files/'
    'airline_data.csv',
    encoding='ISO-8859-1',
    dtype={
        'Div1Airport': str,
        'Div1TailNum': str,
        'Div2Airport': str,
        'Div2TailNum': str
    }
)


# Create Dash application
app = dash.Dash(__name__)

# Practice Exercise:
# Change title to "Flight Details Statistics Dashboard"
# Change H1 font size to 35
app.layout = html.Div(children=[

    html.H1(
        'Flight Details Statistics Dashboard',
        style={
            'textAlign': 'center',
            'color': '#503D36',
            'font-size': 35
        }
    ),

    html.Div([
        "Input Year: ",
        dcc.Input(
            id='input-year',
            value='2010',
            type='number',
            style={
                'height': '35px',
                'font-size': 30
            }
        )
    ], style={'font-size': 30}),

    html.Br(),
    html.Br(),

    # First row
    html.Div([
        html.Div(
            dcc.Graph(id='carrier-plot'),
            style={'width': '50%'}
        ),
        html.Div(
            dcc.Graph(id='weather-plot'),
            style={'width': '50%'}
        )
    ], style={'display': 'flex'}),

    # Second row
    html.Div([
        html.Div(
            dcc.Graph(id='nas-plot'),
            style={'width': '50%'}
        ),
        html.Div(
            dcc.Graph(id='security-plot'),
            style={'width': '50%'}
        )
    ], style={'display': 'flex'}),

    # Third row
    html.Div(
        dcc.Graph(id='late-plot'),
        style={'width': '65%'}
    )
])


# Compute average delay statistics
def compute_info(airline_data, entered_year):

    df = airline_data[
        airline_data['Year'] == int(entered_year)
    ]

    avg_car = (
        df.groupby(['Month', 'Reporting_Airline'])['CarrierDelay']
        .mean()
        .reset_index()
    )

    avg_weather = (
        df.groupby(['Month', 'Reporting_Airline'])['WeatherDelay']
        .mean()
        .reset_index()
    )

    avg_NAS = (
        df.groupby(['Month', 'Reporting_Airline'])['NASDelay']
        .mean()
        .reset_index()
    )

    avg_sec = (
        df.groupby(['Month', 'Reporting_Airline'])['SecurityDelay']
        .mean()
        .reset_index()
    )

    avg_late = (
        df.groupby(['Month', 'Reporting_Airline'])['LateAircraftDelay']
        .mean()
        .reset_index()
    )

    return avg_car, avg_weather, avg_NAS, avg_sec, avg_late


# Callback: update five charts when year changes
@app.callback(
    [
        Output('carrier-plot', 'figure'),
        Output('weather-plot', 'figure'),
        Output('nas-plot', 'figure'),
        Output('security-plot', 'figure'),
        Output('late-plot', 'figure')
    ],
    Input('input-year', 'value')
)
def get_graph(entered_year):

    if entered_year is None:
        return [px.line() for _ in range(5)]

    avg_car, avg_weather, avg_NAS, avg_sec, avg_late = (
        compute_info(airline_data, entered_year)
    )

    # Carrier delay
    carrier_fig = px.line(
        avg_car,
        x='Month',
        y='CarrierDelay',
        color='Reporting_Airline',
        title='Average carrier delay time (minutes) by airline'
    )

    # Weather delay
    weather_fig = px.line(
        avg_weather,
        x='Month',
        y='WeatherDelay',
        color='Reporting_Airline',
        title='Average weather delay time (minutes) by airline'
    )

    # NAS delay
    nas_fig = px.line(
        avg_NAS,
        x='Month',
        y='NASDelay',
        color='Reporting_Airline',
        title='Average NAS delay time (minutes) by airline'
    )

    # Security delay
    sec_fig = px.line(
        avg_sec,
        x='Month',
        y='SecurityDelay',
        color='Reporting_Airline',
        title='Average security delay time (minutes) by airline'
    )

    # Late aircraft delay
    late_fig = px.line(
        avg_late,
        x='Month',
        y='LateAircraftDelay',
        color='Reporting_Airline',
        title='Average late aircraft delay time (minutes) by airline'
    )

    return [
        carrier_fig,
        weather_fig,
        nas_fig,
        sec_fig,
        late_fig
    ]


# Run application
if __name__ == '__main__':
    app.run()
