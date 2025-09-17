import dash
from dash import html

app = dash.Dash(__name__)

app.layout = html.Div([
    html.H1("Hello, Dash!"),
    html.P("Your environment is working fine 🚀")
])

if __name__ == "__main__":
    app.run(debug=True)
