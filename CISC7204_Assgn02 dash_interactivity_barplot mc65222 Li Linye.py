
import pandas as pd
import plotly.express as px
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

# Define application layout
app.layout = html.Div(children=[

    html.H1(
        'Total number of flights to the destination state split by reporting airline',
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
        dcc.Graph(id='bar-plot'),
        style={'font-size': 35}
    )

])

# Define callback
@app.callback(
    Output('bar-plot', 'figure'),
    Input('input-year', 'value')
)
def get_graph(entered_year):

    if entered_year is None:
        return px.bar()

    # Filter data by selected year
    df = airline_data[
        airline_data['Year'] == int(entered_year)
    ]

    # Calculate total flights
    bar_data = (
        df.groupby(
            ['DestState', 'Reporting_Airline']
        )['Flights']
        .sum()
        .reset_index()
    )

    # Create bar chart
    fig = px.bar(
        bar_data,
        x='DestState',
        y='Flights',
        color='Reporting_Airline',
        barmode='group',
        title='Total number of flights to the destination state split by reporting airline'
    )

    return fig


# Run application
if __name__ == '__main__':
    app.run()
