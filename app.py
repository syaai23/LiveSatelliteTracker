import plotly.express as px
import pandas as pd
import streamlit as st
from streamlit_autorefresh import st_autorefresh

from api.tle_fetcher import fetch_tle
from utils.tle_parser import parse_tle
from orbit.propagator import get_satellite_position, get_orbit_path
from visualization.earth import create_world_map

@st.cache_data(ttl=3600)
def get_iss_tle():
    return fetch_tle(25544)

st.set_page_config(
    page_title="Live Satellite Tracker",
    page_icon="🛰️",
    layout="wide"
)

st_autorefresh(
    interval=30000,  # Refresh every 30 seconds
    key="satellite_refresh"
)

st.title("🛰️ Live Satellite Tracker")

st.subheader("ISS")

# Step 1: Fetch raw TLE
iss_tle = get_iss_tle()

# Step 2: Parse it into a dictionary
satellite = parse_tle(iss_tle)

# Step 3: Calculate current position
position = get_satellite_position(satellite)

past_path, future_path = get_orbit_path(satellite)

# Step 4: Display it
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Latitude", f"{position['latitude']:.2f}°")

with col2:
    st.metric("Longitude", f"{position['longitude']:.2f}°")

with col3:
    st.metric("Altitude", f"{position['altitude_km']:.2f} km")

fig = create_world_map(
    position,
    past_path,
    future_path
)
st.plotly_chart(fig, use_container_width=True)