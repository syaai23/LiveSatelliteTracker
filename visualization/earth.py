import pandas as pd
import plotly.graph_objects as go


def create_world_map(position, past_path, future_path):

    # DataFrames for past and future orbit
    past_df = pd.DataFrame(past_path)
    future_df = pd.DataFrame(future_path)

    # DataFrame for the current ISS position
    iss_df = pd.DataFrame({
        "Satellite": ["ISS"],
        "Latitude": [position["latitude"]],
        "Longitude": [position["longitude"]]
    })

    # Create an empty figure
    fig = go.Figure()

    # -----------------------------
    # Past Orbit (Blue)
    # -----------------------------
    fig.add_trace(
        go.Scattergeo(
            lat=past_df["latitude"],
            lon=past_df["longitude"],
            mode="lines",
            line=dict(
                color="dodgerblue",
                width=2
            ),
            name="Past Orbit"
        )
    )

    # -----------------------------
    # Future Orbit (Green)
    # -----------------------------
    fig.add_trace(
        go.Scattergeo(
            lat=future_df["latitude"],
            lon=future_df["longitude"],
            mode="lines",
            line=dict(
                color="limegreen",
                width=2
            ),
            name="Future Orbit"
        )
    )

    # -----------------------------
    # Current ISS Position
    # -----------------------------
    fig.add_trace(
        go.Scattergeo(
            lat=iss_df["Latitude"],
            lon=iss_df["Longitude"],
            mode="markers",
            marker=dict(
                size=10,
                color="red"
            ),
            text=iss_df["Satellite"],
            name="ISS"
        )
    )

    # -----------------------------
    # Style the Earth
    # -----------------------------
    fig.update_geos(
        projection_type="natural earth",
        showland=True,
        landcolor="#2E8B57",
        showocean=True,
        oceancolor="#87CEEB",
        showcountries=True,
        countrycolor="white",
        showcoastlines=True,
        coastlinecolor="white"
    )

    # -----------------------------
    # Layout
    # -----------------------------
    fig.update_layout(
        title="🌍 Live ISS Orbit Tracker",
        margin=dict(l=0, r=0, t=40, b=0),
        height=600,
        showlegend=True
    )

    return fig