import requests

BASE_URL = "https://celestrak.org/NORAD/elements/gp.php"

def fetch_tle(catnr):
    params = {
        "CATNR": catnr,
        "FORMAT": "TLE"
    }

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    try:
        response = requests.get(
            BASE_URL,
            params=params,
            headers=headers,
            timeout=30
        )

        response.raise_for_status()
        return response.text

    except requests.exceptions.Timeout:
        raise Exception("CelesTrak took too long to respond. Please try again.")

    except requests.exceptions.RequestException as e:
        raise Exception(f"Error fetching TLE: {e}")