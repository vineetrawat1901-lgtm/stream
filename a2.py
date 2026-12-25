from dash import Dash, html, dcc, Input, Output
import plotly.express as px

# Load Iris dataset
df = px.data.iris()

# Create Dash application
app = Dash(__name__)
server = app.server

# Create dropdown options
species_options = [
    {"label": "All Species", "value": "All"}
]

for species in df["species"].unique():
    species_options.append({
        "label": species,
        "value": species
    })

# Application layout
app.layout = html.Div([

    html.H1("Iris Flower Analysis Dashboard"),

    html.Label("Select Flower Species"),

    dcc.Dropdown(
        id="species_dropdown",
        options=species_options,
        value="All",
        clearable=False
    ),

    dcc.Graph(id="species_graph")

])


# Callback function
@app.callback(
    Output("species_graph", "figure"),
    Input("species_dropdown", "value")
)

def update_graph(selected_species):

    if selected_species == "All":
        filtered_df = df
    else:
        filtered_df = df[
            df["species"] == selected_species
        ]

    fig = px.scatter(
        filtered_df,
        x="sepal_width",
        y="sepal_length",
        color="species",
        hover_data=["petal_length", "petal_width"],
        title="Iris Flower Analysis"
    )

    return fig


if __name__ == "__main__":
    app.run(debug=True)