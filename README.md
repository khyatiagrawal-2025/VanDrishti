<div align="center">

<img src="assets/vandrishti-banner.png" alt="VanDrishti banner" width="100%">

# VanDrishti

### Detect Early. Prioritise Smarter. Protect Forests.

A student-built, open-source project for monitoring satellite fire hotspots and helping people decide which locations may need attention first.

**Nainital, Uttarakhand | Team Clock it | GLA University**

[Issues](https://github.com/khyatiagrawal-2025/VanDrishti/issues) · [Contributing Guide](CONTRIBUTING.md) · [Development Setup](docs/DEVELOPMENT_SETUP.md)

</div>

---

## 🌲 About VanDrishti

Forest fires can be difficult to monitor, especially across large areas. Satellites can detect thermal hotspots, but every hotspot is not necessarily a forest fire.

**VanDrishti** uses data from [NASA FIRMS](https://firms.modaps.eosdis.nasa.gov/) to collect satellite hotspot observations for the Nainital region. It then gives each observation an explainable priority score and displays the results on a map-based dashboard.

The goal is simple: **make satellite hotspot information easier to understand and review.**

> **Important:** VanDrishti is currently a student prototype. A satellite hotspot is not a confirmed fire, and the priority score is not an official fire-risk assessment. Human verification is always needed.

## ✨ What can you do with it?

- View satellite hotspot observations on an interactive map.
- See priority levels and the factors behind each score.
- Filter observations using available details.
- View charts and summaries on the dashboard.
- Create and update review cases.
- Explore sample data even without a NASA FIRMS API key.

## 🔄 How does it work?

1. **Collect data** – Fetch satellite hotspot observations from NASA FIRMS.
2. **Validate data** – Check coordinates and other observation details.
3. **Prioritise** – Calculate a rule-based score using confidence, nearby detections, FRP, recency and a forest-area heuristic.
4. **Visualise** – Display observations, scores and details on the dashboard.
5. **Review** – Use the case workflow to keep track of observations that need attention.

## 🛠️ Tech Stack

| Part | Technologies |
|---|---|
| Backend | Python, Django |
| Frontend | HTML, CSS, JavaScript, Bootstrap |
| Maps | Leaflet, OpenStreetMap |
| Charts | Chart.js |
| Database | SQLite |
| Satellite data | NASA FIRMS |
| Testing | Django Test Framework |

## 🚀 Run the project locally

### 1. Clone the repository

```bash
git clone https://github.com/khyatiagrawal-2025/VanDrishti.git
cd VanDrishti
```

### 2. Create and activate a virtual environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up environment variables

Copy the example file:

**Windows:**
```powershell
Copy-Item .env.example .env
```

**macOS / Linux:**
```bash
cp .env.example .env
```

To fetch live satellite data, add your NASA FIRMS MAP_KEY to `.env`:

```env
FIRMS_MAP_KEY=your_api_key_here
```

You can request a key from the [NASA FIRMS API page](https://firms.modaps.eosdis.nasa.gov/api/). Keep your `.env` file private. Never commit API keys.

### 5. Prepare the database and start the server

```bash
python manage.py migrate
python manage.py load_observations
python manage.py runserver
```

Open **http://127.0.0.1:8000/** in your browser.

The `load_observations` command loads sample data, so you can explore the dashboard without a live API key.

### Fetch live hotspot data (optional)

After adding your NASA FIRMS key:

```bash
python manage.py fetch_firms_hotspots --days 1
```

## 📁 Project Structure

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
├── requirements.txt
└── README.md
```

## 🧪 Run tests

To check the project and run its tests:

```bash
python manage.py check
python manage.py test
```

## 🤝 Contributing

We welcome contributions from beginners as well as experienced developers!

You can help with:
- Improving the dashboard and mobile responsiveness.
- Fixing bugs and writing tests.
- Improving documentation.
- Working on the data pipeline and API.
- Exploring geospatial data and hotspot prioritisation.

**New to open source?** Start here:

1. Read [CONTRIBUTING.md](CONTRIBUTING.md).
2. Browse the [open issues](https://github.com/khyatiagrawal-2025/VanDrishti/issues).
3. Look for issues labelled **good first issue**.
4. Comment on an issue before starting work, so maintainers can guide you.
5. Submit a pull request after making and testing your changes.

Please also follow our [Code of Conduct](CODE_OF_CONDUCT.md).

## 🗺️ Current Scope & Limitations

- The current focus is the Nainital region of Uttarakhand.
- Satellite observations can include non-fire thermal activity and may contain false alerts.
- The priority score uses prototype rules and has not yet been validated against confirmed fire records.
- The forest-area component is currently a basic heuristic, not a detailed forest-boundary dataset.
- Weather integration, Sentinel-2 analysis and drone verification are future ideas, not current features.
- This project is not an operational emergency-response system and is not ready for public deployment.

## 🔭 What's next?

Some areas we would like to explore:

- Improve data quality and hotspot validation.
- Add better geospatial and forest-boundary information.
- Evaluate the priority score using historical, independently verified records.
- Explore weather and satellite imagery as additional context.
- Make the project easier for new contributors to understand and improve.

## 👥 Team

**Team Clock it — GLA University, Mathura**

| Member | Responsibility |
|---|---|
| Khyati Agrawal | Team Lead, Backend & Integration |
| Nishank Chaudhary | Satellite Data & Geospatial Processing |
| Anshika Agrawal | Frontend |

## 🙌 Acknowledgements

- [NASA FIRMS](https://firms.modaps.eosdis.nasa.gov/) for satellite fire detection data.
- [NASA Earthdata](https://www.earthdata.nasa.gov/) for data documentation.
- [OpenStreetMap](https://www.openstreetmap.org/) contributors for map data.

---

<div align="center">

**Built with curiosity and a goal to make forest monitoring more accessible.**

If you find this project useful, consider giving it a ⭐

</div>
