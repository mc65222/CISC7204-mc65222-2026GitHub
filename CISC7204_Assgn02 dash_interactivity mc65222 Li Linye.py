
import pandas as pd
import plotly.graph_objects as go
import dash
from dash import dcc, html
from dash.dependencies import Input, Output

# Read airline data
url = (
    "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/"
    "IBMDeveloperSkillsNetwork-DV0101EN-SkillsNetwork/Data%20Files/"
    "airline_data.csv"
)

airline_data = pd.read_csv(
    url,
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

# Create application layout
app.layout = html.Div(children=[

    html.H1(
        'Airline Performance Dashboard',
        style={
            'textAlign': 'center',
            'color': '#503D36',
            'font-size': 40
        }
    ),

    html.Div([
        "Input Year: ",
        dcc.Input(
            id='input-year',
            value=2010,
            type='number',
            style={
                'height': '50px',
                'font-size': 35
            }
        )
    ], style={'font-size': 40}),

    html.Br(),
    html.Br(),

    html.Div(
        dcc.Graph(id='line-plot')
    )

])

# Define callback
@app.callback(
    Output('line-plot', 'figure'),
    Input('input-year', 'value')
)
def get_graph(entered_year):

    if entered_year is None:
        return go.Figure()

    # Filter data for selected year
    df = airline_data[
        airline_data['Year'] == int(entered_year)
    ]

    # Calculate average arrival delay by month
    line_data = (
        df.groupby('Month')['ArrDelay']
        .mean()
        .reset_index()
    )

    # Create line plot
    fig = go.Figure(
        data=go.Scatter(
            x=line_data['Month'],
            y=line_data['ArrDelay'],
            mode='lines',
            marker=dict(color='green')
        )
    )

    fig.update_layout(
        title='Month vs Average Flight Delay Time',
        xaxis_title='Month',
        yaxis_title='ArrDelay'
    )

    return fig


# Run application
if __name__ == '__main__':
    app.run()

import pandas as pd
import plotly.graph_objects as go
import dash
from dash import dcc, html
from dash.dependencies import Input, Output

# Read airline data
url = (
    "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/"
    "IBMDeveloperSkillsNetwork-DV0101EN-SkillsNetwork/Data%20Files/"
    "airline_data.csv"
)

airline_data = pd.read_csv(
    url,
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

# Create application layout
app.layout = html.Div(children=[

    html.H1(
        'Airline Performance Dashboard',
        style={
            'textAlign': 'center',
            'color': '#503D36',
            'font-size': 40
        }
    ),

    html.Div([
        "Input Year: ",
        dcc.Input(
            id='input-year',
            value=2010,
            type='number',
            style={
                'height': '50px',
                'font-size': 35
            }
        )
    ], style={'font-size': 40}),

    html.Br(),
    html.Br(),

    html.Div(
        dcc.Graph(id='line-plot')
    )

])

# Define callback
@app.callback(
    Output('line-plot', 'figure'),
    Input('input-year', 'value')
)
def get_graph(entered_year):

    if entered_year is None:
        return go.Figure()

    # Filter data for selected year
    df = airline_data[
        airline_data['Year'] == int(entered_year)
    ]

    # Calculate average arrival delay by month
    line_data = (
        df.groupby('Month')['ArrDelay']
        .mean()
        .reset_index()
    )

    # Create line plot
    fig = go.Figure(
        data=go.Scatter(
            x=line_data['Month'],
            y=line_data['ArrDelay'],
            mode='lines',
            marker=dict(color='green')
        )
    )

    fig.update_layout(
        title='Month vs Average Flight Delay Time',
        xaxis_title='Month',
        yaxis_title='ArrDelay'
    )

    return fig


# Run application


if __name__ == '__main__':
    app.run()
