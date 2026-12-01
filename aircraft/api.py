"""
Aircraft Tracker - API Client

PURPOSE:
    Communicates with the external aircraft tracking API and retrieves
    nearby aircraft data.

IMPLEMENT:
    1. Construct the API request using the device's coordinates.
    2. Include the configured search radius.
    3. Send an HTTP GET request.
    4. Check the HTTP response status.
    5. Parse the JSON response.
    6. Extract the aircraft records.
    7. Handle network errors, timeouts and invalid responses.

EXPECTED INPUTS:
    latitude: Device latitude.
    longitude: Device longitude.
    radius: Search radius in nautical miles.

EXPECTED OUTPUT:
    A list of aircraft dictionaries containing available information.

POTENTIAL AIRCRAFT FIELDS:
    hex: Unique ICAO aircraft identifier.
    flight: Flight callsign.
    lat: Aircraft latitude.
    lon: Aircraft longitude.
    alt_baro: Barometric altitude.
    alt_geom: Geometric altitude.
    gs: Ground speed.
    track: Aircraft heading/track.
    seen_pos: Age of the last position update.
    on_ground: Whether the aircraft is on the ground.

IMPORTANT:
    API fields may be missing or null. Do not assume every aircraft
    record contains every field.

DEPENDENCIES:
    requests
    config
"""

import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.environ.get("AIRLABS_API")
LATITUDE = float(os.getenv("AIRCRAFT_LATITUDE"))
LONGITUDE = float(os.getenv("AIRCRAFT_LONGITUDE"))

SEARCH_RADIUS = int(os.getenv("AIRCRAFT_SEARCH_RADIUS", 50))

API_URL = "https://opendata.adsb.fi/api/v3"
REFRESH_INTERVAL = 10