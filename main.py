"""
Aircraft Tracker - Main Application

PURPOSE:
    Entry point for the aircraft tracking application.
    Coordinates the different modules and runs the main application loop.

IMPLEMENT:
    1. Load application settings from config.py.
    2. Initialize the aircraft data retrieval module.
    3. Initialize the display module.
    4. Retrieve nearby aircraft at regular intervals.
    5. Pass aircraft data to the processor.
    6. Identify the nearest qualifying aircraft.
    7. Send the selected aircraft information to the display.
    8. Handle exceptions and API failures gracefully.

EXPECTED BEHAVIOUR:
    - Run continuously until manually stopped.
    - Refresh aircraft information at the configured interval.
    - Handle situations where no aircraft are detected.
    - Log errors rather than terminating unexpectedly.

DEPENDENCIES:
    aircraft.api
    aircraft.processor
    display.matrix
    config
"""