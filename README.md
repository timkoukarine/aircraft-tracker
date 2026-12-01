
# Aircraft Tracker

A Raspberry Pi-based aircraft tracking project that identifies the nearest aircraft flying overhead and displays its flight information on a LED dot-matrix display.

The project uses online aircraft-tracking data rather than a dedicated ADS-B receiver.

## Project Goals

- Retrieve nearby aircraft data from an online API.
- Identify the nearest eligible aircraft to the Raspberry Pi.
- Calculate aircraft distance and direction relative to the device.
- Display aircraft information across rotating LED matrix screens.
- Automatically refresh aircraft information at regular intervals.

## Planned Display Information

The display will cycle through several screens containing:

- Flight number 
- Airline or operator
- Aircraft model
- Departure and destination airports
- Distance/Direction from the Raspberry Pi
- Altitude
- Ground speed
- Aircraft heading

Some information, particularly airline, aircraft model, and route details, may not be available for every aircraft.

## Hardware

Planned hardware:

- Raspberry Pi Zero 2 WH
- MAX7219 LED dot-matrix display (preferably 8-in-1, 64x8)
- MicroSD card
- Raspberry Pi power supply
- Jumper wires

### Display Wiring

| MAX7219 | Raspberry Pi |
|---|---|
| VCC | 5V (Pin 2) |
| GND | Ground (Pin 6) |
| DIN | GPIO10 (Pin 19) |
| CS | GPIO8 (Pin 24) |
| CLK | GPIO11 (Pin 23) |

**Note:** Raspberry Pi GPIO operates at 3.3V. Check the display module's logic-level requirements and use a suitable level shifter if necessary.

## Software

- Python
- Raspberry Pi OS
- `requests` – API requests
- `luma.led_matrix` – LED matrix control
- `luma.core` – display support

## Project Structure

```text
aircraft-tracker/
├── main.py
├── config.py
├── aircraft/
│   ├── api.py
│   ├── processor.py
│   └── distance.py
├── display/
│   └── matrix.py
├── requirements.txt
├── logs/
└── README.md
```

### File Responsibilities

| File | Responsibility |
|---|---|
| `main.py` | Main application loop and coordination |
| `config.py` | Configuration settings and device coordinates |
| `aircraft/api.py` | Retrieves aircraft data from the online API |
| `aircraft/processor.py` | Filters aircraft and selects the nearest eligible aircraft |
| `aircraft/distance.py` | Calculates distances and bearings |
| `display/matrix.py` | Controls the LED matrix and displays information |
| `requirements.txt` | Python dependencies |
| `logs/` | Application logs |

## Data Source

Example endpoint:

```text
https://opendata.adsb.fi/api/v3/lat/{lat}/lon/{lon}/dist/{nm}
```

The application will retrieve nearby aircraft and process the returned data.

Aircraft route information may require a separate lookup because ADS-B position data does not generally include scheduled departure and destination airports.
