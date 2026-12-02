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

import requests

from config import (
    LATITUDE,
    LONGITUDE,
    SEARCH_RADIUS,
    API_URL
)


def get_aircraft_data():
    """
    Retrieve aircraft within the configured search radius.

    Returns:
        dict: Parsed JSON response containing aircraft data.

    Raises:
        requests.exceptions.RequestException: If the API request fails.
        ValueError: If the response cannot be parsed as JSON.
    """

    # Construct API endpoint
    url = f"{API_URL}/lat/{LATITUDE}/lon/{LONGITUDE}/dist/{SEARCH_RADIUS}"

    # Send GET request
    response = requests.get(url, timeout=15)

    # Raise an exception for HTTP errors (e.g. 404, 500)
    response.raise_for_status()

    # Convert JSON response into a Python dictionary
    aircraft_data = response.json()

    return aircraft_data


if __name__ == "__main__":
    data = get_aircraft_data()

    print(f"Total aircraft detected: {len(data.get('aircraft', []))}")

    # Print the first aircraft as a test
    aircraft = data.get("aircraft", [])

    if aircraft:
        print("\nFirst aircraft:")
        print(aircraft[0])
    else:
        print("No aircraft detected.")



