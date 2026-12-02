"""
Aircraft Tracker - Configuration

PURPOSE:
    Central location for application settings and configuration values.

IMPLEMENT:
    1. Define the device's latitude and longitude.
    2. Define the aircraft search radius.
    3. Define the API endpoint.
    4. Define the API refresh interval.
    5. Define aircraft filtering parameters.
    6. Define display settings.

SUGGESTED SETTINGS:
    HOME_LAT: Latitude of the Raspberry Pi.
    HOME_LON: Longitude of the Raspberry Pi.
    SEARCH_RADIUS_NM: Maximum aircraft search radius in nautical miles.
    REFRESH_SECONDS: Time between API requests.
    MAX_ALTITUDE_FT: Optional maximum aircraft altitude.
    MAX_POSITION_AGE: Maximum acceptable age of aircraft position data.
    DISPLAY_DURATION: Duration of each display screen.

IMPORTANT:
    Keep sensitive information and precise home coordinates out of
    publicly accessible source code. Use environment variables or a
    local configuration file excluded from Git.

DEPENDENCIES:
    None
"""

import os
from dotenv import load_dotenv
import requests
import json

load_dotenv()

api_key = os.environ.get("AIRLABS_API")

LATITUDE = float(os.getenv("AIRCRAFT_LATITUDE"))
LONGITUDE = float(os.getenv("AIRCRAFT_LONGITUDE"))

SEARCH_RADIUS = int(os.getenv("AIRCRAFT_SEARCH_RADIUS", 50))

API_URL = "https://opendata.adsb.fi/api/v3"
REFRESH_INTERVAL = 10