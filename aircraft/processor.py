"""
Aircraft Tracker - Aircraft Processor

PURPOSE:
    Processes the aircraft records retrieved from the API and determines
    which qualifying aircraft is nearest to the Raspberry Pi.

IMPLEMENT:
    1. Accept the list of aircraft returned by api.py.
    2. Validate aircraft coordinates.
    3. Remove aircraft without valid position information.
    4. Remove aircraft currently on the ground.
    5. Remove aircraft with stale position information.
    6. Apply optional altitude and distance filters.
    7. Calculate the distance from the device to each aircraft.
    8. Identify the aircraft with the smallest horizontal distance.
    9. Return the selected aircraft and its calculated information.

ADDITIONAL PROCESSING:
    - Identify missing callsigns.
    - Preserve ICAO identifiers as fallback identifiers.
    - Format altitude, speed and distance.
    - Calculate direction from the device.
    - Prepare aircraft information for display.

EXPECTED INPUT:
    List of aircraft dictionaries from api.py.

EXPECTED OUTPUT:
    Dictionary containing the nearest aircraft and calculated values.
    Return None if no qualifying aircraft are available.

IMPORTANT:
    Keep aircraft selection independent of airline and route lookups.
    Missing route information should not prevent aircraft selection.

DEPENDENCIES:
    aircraft.distance
    aircraft.direction (future module)
"""