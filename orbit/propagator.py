from datetime import timedelta
from skyfield.api import EarthSatellite, load


def get_satellite_position(tle):
    """
    Calculate the current position of the satellite.
    """

    satellite = EarthSatellite(
        tle["line1"],
        tle["line2"],
        tle["name"]
    )

    ts = load.timescale()
    t = ts.now()

    subpoint = satellite.at(t).subpoint()

    return {
        "latitude": subpoint.latitude.degrees,
        "longitude": subpoint.longitude.degrees,
        "altitude_km": subpoint.elevation.km
    }


def get_orbit_path(tle, minutes=45, step=2):
    """
    Calculate the past and future orbit of the satellite.

    Returns:
        past_points, future_points
    """

    satellite = EarthSatellite(
        tle["line1"],
        tle["line2"],
        tle["name"]
    )

    ts = load.timescale()
    now = ts.now().utc_datetime()

    past_points = []
    future_points = []

    for minute in range(-minutes, minutes + step, step):

        t = ts.from_datetime(now + timedelta(minutes=minute))
        subpoint = satellite.at(t).subpoint()

        point = {
            "latitude": subpoint.latitude.degrees,
            "longitude": subpoint.longitude.degrees
        }

        if minute < 0:
            past_points.append(point)
        else:
            future_points.append(point)

    return past_points, future_points