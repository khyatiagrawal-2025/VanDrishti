<div align="center">

# 🌲 VanDrishti

### See the Hotspots. Prioritise What Matters. Help Protect Our Forests.

**A Winter of Code 2027 Open-Source Project**

*Satellite hotspot monitoring and decision support for the Nainital region, Uttarakhand*

</div>

<p align="center">
  <a href="https://github.com/khyatiagrawal-2025/VanDrishti/issues">Issues</a> ·
  <a href="CONTRIBUTING.md">Contributing</a> ·
  <a href="docs/DEVELOPMENT_SETUP.md">Development Setup</a>
</p>

---

## 🌍 About the Project

Forest fires can be difficult to monitor across large and remote areas. Satellite systems provide valuable thermal hotspot observations, but **not every hotspot represents an actual forest fire**.

**VanDrishti** brings satellite hotspot information into one place. It uses data from [NASA FIRMS](https://firms.modaps.eosdis.nasa.gov/) for the Nainital region, assigns each observation an explainable priority score, and presents the information through an interactive dashboard.

Our aim is to make hotspot data easier to explore, understand and review — while keeping human verification at the centre.

> **Project status:** VanDrishti is a student-built prototype. Satellite hotspots are not confirmed fires, and the priority score is not an official fire-risk assessment. Human verification is required.

## ✨ Key Features

- **Interactive hotspot map** — explore satellite observations on a map.
- **Priority scoring** — view rule-based priority levels and the factors behind them.
- **Observation filters** — narrow down observations using available details.
- **Dashboard insights** — explore charts and summaries.
- **Review cases** — create and update cases for observations that need attention.
- **Sample data support** — explore the dashboard without a NASA FIRMS API key.

## 🔄 How It Works

1. **Collect** — fetch satellite hotspot observations from NASA FIRMS.
2. **Validate** — check coordinates and observation details.
3. **Prioritise** — calculate a rule-based score using confidence, nearby detections, fire radiative power (FRP), recency and a forest-area heuristic.
4. **Visualise** — display observations, scores and details on the dashboard.
5. **Review** — use the case workflow to track observations that may need attention.

## 🧰 Technology Stack

| Area | Technologies |
|---|---|
| Backend | Python, Django |
| Frontend | HTML, CSS, JavaScript, Bootstrap |
| Maps | Leaflet, OpenStreetMap |
| Charts | Chart.js |
| Database | SQLite |
| Satellite data | NASA FIRMS |
| Testing | Django Test Framework |

## 🚀 Getting Started

### Prerequisites

- Python installed on your system
- Git
- A NASA FIRMS MAP_KEY (optional; only needed to fetch live data)

### 1. Clone the repository

```bash
git clone https://github.com/khyatiagrawal-2025/VanDrishti.git
cd VanDrishti
```

### 2. Create and activate a virtual environment

**Windows (PowerShell)**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Copy the example environment file.

**Windows**

```powershell
Copy-Item .env.example .env
```

**macOS / Linux**

```bash
cp .env.example .env
```

To fetch live satellite data, add your NASA FIRMS MAP_KEY to `.env`:

```env
FIRMS_MAP_KEY=your_api_key_here
```

Get an API key from the [NASA FIRMS API page](https://firms.modaps.eosdis.nasa.gov/api/). Keep your `.env` file private and never commit API keys.

### 5. Set up the database and run the server

```bash
python manage.py migrate
python manage.py load_observations
python manage.py runserver
```

Open **http://127.0.0.1:8000/** in your browser.

The `load_observations` command loads sample data, so you can explore the dashboard without a live API key. See the [sample data and CSV import guide](docs/sample-data.md) for field names, validation rules and sample provenance.

### Fetch live hotspot data (optional)

After adding your NASA FIRMS key:

```bash
python manage.py fetch_firms_hotspots --days 1
```

## 🗂️ Project Structure

```text
VanDrishti/
├── config/                 # Django project settings and URLs
├── hotspots/               # Main application
│   ├── data/               # Sample datasets
│   ├── management/         # Data loading and FIRMS commands
│   ├── migrations/         # Database migrations
│   ├── static/             # CSS and JavaScript
│   ├── templates/          # Dashboard pages
│   ├── data_pipeline.py    # Fetching and validating data
│   ├── scoring.py          # Priority score calculation
│   ├── models.py           # Database models
│   ├── views.py            # Pages and API endpoints
│   └── tests.py            # Automated tests
├── docs/                   # Project documentation
├── manage.py
└── requirements.txt
```

## 🧪 Run Tests

Run Django's system check and automated tests:

```bash
python manage.py check
python manage.py test
```

## 🤝 Contributing

Contributions from beginners and experienced developers are welcome!

You can contribute by:
- Improving the dashboard and mobile responsiveness.
- Fixing bugs and adding tests.
- Improving documentation.
- Working on the data pipeline and API.
- Exploring geospatial data and hotspot prioritisation.

**New to open source? Start here:**

1. Give the [VanDrishti repository a ⭐](https://github.com/khyatiagrawal-2025/VanDrishti) to show your support.
2. Click **Fork** at the top-right of the repository page to create your own copy.
3. Clone your fork and follow the [Contributing Guide](CONTRIBUTING.md).
4. Browse the [open issues](https://github.com/khyatiagrawal-2025/VanDrishti/issues) and look for **good first issue** labels.
5. Comment on an issue before starting, so the maintainer can guide you.
6. Make and test your changes, push them to your fork, and open a pull request.

Please follow our [Code of Conduct](CODE_OF_CONDUCT.md).

## 🧭 Current Scope & Limitations

- The current focus is the Nainital region of Uttarakhand. The default study-area bounding box is `79.10,29.10,79.80,29.65` (`west,south,east,north`, WGS84 decimal degrees), configurable via the `NAINITAL_BBOX` environment variable. It is a rectangular approximation, not the official Nainital Forest Division boundary, so it can include areas outside the division and exclude pockets inside it.
- Satellite observations can include non-fire thermal activity and may contain false alerts.
- The priority score uses prototype rules and has not yet been validated against confirmed fire records.
- The forest-area component is a basic heuristic, not a detailed forest-boundary dataset.
- Weather integration, Sentinel-2 analysis and drone verification are future ideas, not current features.
- VanDrishti is not an operational emergency-response system and is not ready for public deployment.

## 🔭 What's Next?

Areas we hope to explore:
- Improve data quality and hotspot validation.
- Add better geospatial and forest-boundary information.
- Evaluate the priority score using historical, independently verified records.
- Explore weather and satellite imagery as additional context.
- Make the project easier for new contributors to understand and improve.

## 👩‍💻 Maintainer

**Khyati Agrawal** · [GitHub](https://github.com/khyatiagrawal-2025)

## 🙏 Acknowledgements

- [NASA FIRMS](https://firms.modaps.eosdis.nasa.gov/) for satellite hotspot data.
- [NASA Earthdata](https://www.earthdata.nasa.gov/) for data documentation.
- [OpenStreetMap](https://www.openstreetmap.org/) contributors for map data.

---

<p align="center">
  If you find VanDrishti interesting, consider giving the repository a ⭐
</p>
