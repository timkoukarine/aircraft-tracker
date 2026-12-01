"""
Aircraft Tracker - LED Matrix Controller

PURPOSE:
    Controls the MAX7219 LED dot matrix connected to the Raspberry Pi.
    Receives formatted aircraft information and renders it on the display.

IMPLEMENT:
    1. Initialize the MAX7219 display hardware.
    2. Configure display brightness.
    3. Configure matrix orientation and layout.
    4. Accept aircraft information from main.py.
    5. Display scrolling text and individual information screens.
    6. Cycle through the available display screens.
    7. Handle situations where no aircraft are available.
    8. Display an API error or stale-data warning when appropriate.

DISPLAY INFORMATION:
    - Flight number / callsign.
    - Airline or aircraft operator.
    - Aircraft model.
    - Departure airport.
    - Destination airport.
    - Distance from device.
    - Aircraft altitude.
    - Ground speed.
    - Aircraft heading.
    - Direction from device.

SUGGESTED METHODS:
    initialize_display()
    display_aircraft(aircraft)
    display_no_aircraft()
    display_error(message)
    clear_display()

IMPORTANT:
    The display is limited to 32x8 or 64x8 pixels.
    Use rotating screens and scrolling text to show all information.

DEPENDENCIES:
    luma.led_matrix
    luma.core
    Raspberry Pi GPIO / SPI
"""