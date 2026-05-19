# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Running the project

```bash
python app.py   # Flask web server on http://localhost:5000
python 1.py     # CLI weather tool
```

Dependencies (no requirements.txt): `flask`, `requests`

## Architecture

Two entry points sharing the same pattern:

- **app.py** — Flask server. `get_weather(city_name)` fetches from wttr.in and returns JSON with current conditions + 3-day forecast. Routes: `GET /` serves the UI, `GET /api/weather?city=<name>` returns weather JSON.
- **1.py** — CLI version of the same `get_weather()` logic, interactive loop until user enters `q`.
- **templates/index.html** — Single-page frontend; makes AJAX calls to `/api/weather`.

No database, auth, or background jobs. The only external dependency is the wttr.in API.
