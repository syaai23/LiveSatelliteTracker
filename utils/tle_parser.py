def parse_tle(tle_text):
    """
    Convert raw TLE text into a dictionary.
    """

    lines = tle_text.strip().split("\n")

    return {
        "name": lines[0],
        "line1": lines[1],
        "line2": lines[2]
    }