"""
Aircraft Tracker - Distance Calculations

PURPOSE:
    Provides geographic calculations for determining the distance
    between the Raspberry Pi and nearby aircraft.

IMPLEMENT:
    1. Implement dist formula.
    2. Accept two geographic coordinate pairs.
    3. Calculate horizontal distance between the coordinates.
    4. Return distance in kilometres or nautical miles.
    5. Optionally calculate slant distance using altitude.

FUNCTIONS TO IMPLEMENT:

    calculate_distance(lat1, lon1, lat2, lon2)
        Calculate horizontal distance between two coordinates.

    calculate_bearing(lat1, lon1, lat2, lon2)
        Calculate the compass bearing from the device to the aircraft.

    calculate_slant_distance(horizontal_distance, altitude)
        Calculate straight-line distance incorporating aircraft altitude.

IMPORTANT:
    - Convert degrees to radians when required.
    - Use consistent distance and altitude units.
    - Distinguish aircraft heading from bearing relative to the device.

DEPENDENCIES:
    math
"""