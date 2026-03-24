import dash
from dash import dcc, html, Input, Output, State
import requests
import pandas as pd
import plotly.express as px

app = dash.Dash(__name__)

def make_post_request(textarea_value):
    url = "http://localhost:9090/lyrics/predict"
    payload = {"lyrics": textarea_value}

    response = requests.post(url, json=payload)

    if response.status_code != 200:
        return None, f"Request failed with status code {response.status_code}"

    result = response.json()

    df = pd.DataFrame({
        "Genre": ["Rock", "Pop", "Country", "HipHop", "Jazz", "Reggae", "Blues"],
        "Probability": [
            result["rockProbability"],
            result["popProbability"],
            result["countryProbability"],
            result["hipHopProbability"],
            result["jJazzProbability"],
            result["reggaeProbability"],
            result["blueProbability"]
        ]
    })

    return df, f"Predicted genre: {result['genre']}"

app.layout = html.Div([
    html.H1("Genre Predictor"),
    html.P("Predict music genres, and visualize."),
    dcc.Textarea(
        id="textarea-data",
        placeholder="Enter lyrics here...",
        style={"width": "100%", "height": 300},
    ),
    html.Button("Submit Lyrics", id="button-submit", n_clicks=0),
    html.Div(id="output-state"),
    dcc.Graph(id="genre-chart")
])

@app.callback(
    [Output("genre-chart", "figure"),
     Output("output-state", "children")],
    Input("button-submit", "n_clicks"),
    State("textarea-data", "value")
)
def update_output(n_clicks, textarea_value):
    if not n_clicks or not textarea_value:
        return px.pie(
            pd.DataFrame({"Genre": [], "Probability": []}),
            names="Genre",
            values="Probability",
            title="Genre Prediction Probabilities"
        ), ""

    df, message = make_post_request(textarea_value)

    if df is None:
        return px.pie(
            pd.DataFrame({"Genre": [], "Probability": []}),
            names="Genre",
            values="Probability",
            title="Genre Prediction Probabilities"
        ), message

    fig = px.pie(df, names="Genre", values="Probability", title="Genre Prediction Probabilities")
    return fig, message

if __name__ == "__main__":
    app.run(debug=True)
