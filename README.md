# Weather App 🌤️

A PyQt5 weather application that fetches real-time weather data using the OpenWeatherMap API and displays it with a clean, dynamic interface.

---

## Features

- **Search by city name** (optional country code, e.g., `Paris, FR`)
- **Displays**:
  - Current temperature (°C)
  - Weather description
  - Emoji representing the weather condition
- **More Info popup** showing:
  - Humidity (%)
  - Pressure (hPa)
  - Visibility (m)
  - Wind speed (m/s)
- **Dynamic background** that changes based on weather and day/night
- Safe handling for empty input or invalid city names
- **Keyboard shortcut**: Press `Enter` to fetch weather

---

## Requirements
- Python 3.x
- PyQt5
- requests
- OpenWeatherMap API key (free tier works)
---

This project is inspired from a YouTube video:
https://youtu.be/ix9cRaBkVe0?si=2Tz_foDaWY46b2bi
---

## Installation

1. Clone the repository

2. Install Dependencies:
```bash
pip install PyQt5 requests
```

3. Insert your API key in `main.py`:
```python
api_key = "YOUR KEY HERE"
```
4. Run
```bash
python main.py
```