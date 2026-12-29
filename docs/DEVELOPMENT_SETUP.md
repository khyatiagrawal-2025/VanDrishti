# Development setup

This guide covers local development for the VanDrishti Django prototype.

## Requirements
- Git
- Python 3.12 or newer (the README records Python 3.12.3 as the environment used for its documented checks)
- Internet access in the browser for frontend libraries and map tiles
- NASA FIRMS MAP_KEY only when fetching live satellite data

## Create an environment

### Windows PowerShell
```powershell
git clone https://github.com/khyatiagrawal-2025/VanDrishti.git
cd VanDrishti
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

If activation is blocked, this applies only to the current terminal:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

### macOS / Linux
```bash
git clone https://github.com/khyatiagrawal-2025/VanDrishti.git
cd VanDrishti
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
cp .env.example .env
```

## Optional NASA FIRMS configuration
Request a MAP_KEY from https://firms.modaps.eosdis.nasa.gov/api/ and set `FIRMS_MAP_KEY=your_key_here` in the root `.env`. Never commit `.env` or paste a key into an issue or pull request. Bundled sample data supports a local demo without a live key.

**Known limitation:** the inspected `config/settings.py` reads FIRMS source settings but hard-codes `DEBUG`, `SECRET_KEY`, and `ALLOWED_HOSTS`. Corresponding entries in `.env.example` are not currently consumed. Do not deploy this prototype publicly until configuration is corrected and reviewed.

## Initialize and run
```bash
python manage.py migrate
python manage.py load_observations
python manage.py runserver
```
Open http://127.0.0.1:8000/. The default import loads bundled simulated benchmark data; do not describe it as live satellite observations.

## Useful commands
```bash
python manage.py load_observations --dry-run
python manage.py load_observations --csv hotspots/data/historical_firms_nainital_sample.csv --data-type historical
python manage.py fetch_firms_hotspots --source VIIRS_NOAA20_NRT --days 1
python manage.py fetch_firms_hotspots --source VIIRS_NOAA20_NRT --days 1 --dry-run
python manage.py fetch_firms_hotspots --sample-fallback
python manage.py fetch_firms_hotspots --help
python manage.py load_observations --help
```

## Run checks
```bash
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py test
git diff --check
```

The README contains an older test count and notes a network-dependent tile-proxy failure. Rerun the current suite and record observed results; do not assume the historical count still applies.

## Troubleshooting
- Missing FIRMS key: use sample data or configure `FIRMS_MAP_KEY`.
- Map tiles unavailable: check connectivity/provider status; automated tests should mock tile requests.
- Port occupied: use `python manage.py runserver 8001`.
- Unexpected migration changes: do not delete migrations; review model changes with maintainers.
- Offline-only test failures: identify external calls and add deterministic mocked coverage.
