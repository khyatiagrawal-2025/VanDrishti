# Running tests locally

This guide is the short path for running VanDrishti's checks before opening a
pull request. For the full local setup (cloning, virtual environment, optional
NASA FIRMS configuration, and running the server), see the
[development setup guide](DEVELOPMENT_SETUP.md).

## Environment needed for tests

- Git
- Python 3.12 or newer
- The pinned dependencies from `requirements.txt` (Django and its supporting
  packages), installed in a virtual environment

No NASA FIRMS API key and no `.env` file are required for the normal test
suite, and the suite does not need network access once dependencies are
installed (see "Network access" below).

From a clean checkout:

```bash
python3 -m venv .venv
source .venv/bin/activate        # Windows PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Commands

Run these from the repository root, with the virtual environment activated:

```bash
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py test
git diff --check
```

- `check` validates the Django configuration.
- `makemigrations --check --dry-run` fails if model changes are missing a
  migration; it does not write any files.
- `test` runs the full suite in `hotspots/tests.py`. Django creates a
  temporary test database, so you do not need to run `migrate` or
  `load_observations` first.
- `git diff --check` catches whitespace errors in your change.

To run a single test class or method while iterating, pass its dotted path,
for example:

```bash
python manage.py test hotspots.tests.PriorityScoringTest
python manage.py test hotspots.tests.FirmsApiAndTileProxyTest.test_api_map_tile_proxy_valid
```

## Network access

The normal offline test suite requires **no API key and no network access**:

- Tests that exercise the NASA FIRMS fetch path
  (`FirmsApiAndTileProxyTest`) mock `urllib.request.urlopen` and use a dummy
  key value, so no live FIRMS request is made and `FIRMS_MAP_KEY` does not
  need to be set.
- The map tile proxy test likewise mocks `urllib.request.urlopen` and serves
  fixed tile bytes, so no external tile server is contacted.
- The remaining tests cover models, priority scoring, the data pipeline, and
  views against the temporary test database and bundled sample data.

Network access is only needed outside the test suite: installing
dependencies, loading frontend libraries and map tiles in the browser, and
fetching live satellite data with a real `FIRMS_MAP_KEY` (for example via
`fetch_firms_hotspots` without `--sample-fallback`).

If a test fails only when you are offline, that is a bug in the test rather
than expected behaviour: please report it, or better, mock the external call
so the test is deterministic, as the existing FIRMS and tile-proxy tests do.

## Reporting results

In your pull request, list the exact commands you ran and their results, as
asked for in the [contributing guide](../CONTRIBUTING.md). Do not claim a
check passed unless you ran it; if you could not run part of the suite, say
so and let the GitHub Actions workflow validate it.
