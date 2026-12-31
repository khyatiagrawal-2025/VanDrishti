# Sample data and CSV imports

Use the samples to exercise import, scoring and dashboard views. Neither file establishes that a fire occurred or that a field team responded.

## Bundled samples

- [Simulated benchmark](../hotspots/data/simulated_benchmark_hotspots.csv) contains synthetic observations for repeatable demonstrations. Treat measurements, place associations and incident notes as examples even when a place or satellite name is real. This is the default input for `load_observations`.
- [Historical sample](../hotspots/data/historical_firms_nainital_sample.csv) contains historical-labelled examples for the offline fallback and replay. The file does not establish the original retrieval, processing history or independent verification of its incident notes. Do not cite these rows as confirmed incidents or as an unchanged FIRMS export.

Keep source and attribution records with any replacement data. Check the original provider's redistribution terms before sharing it. For FIRMS data, see the [NASA Earthdata citation guidance](https://www.earthdata.nasa.gov/earth-observation-data/near-real-time/citation) listed in the project README. A satellite label alone establishes neither provenance nor permission.

## Check an import

From the project root with Django configured, preview the historical sample without saving observations.

```sh
python manage.py load_observations --csv hotspots/data/historical_firms_nainital_sample.csv --data-type historical --dry-run
```

Inspect the skipped count and row errors. The [loader](../hotspots/management/commands/load_observations.py) defaults to `simulated`. A recognized row-level `data_nature` takes precedence over the command's default. Reserve `real` for actual feed observations, `historical` for archived data and `simulated` for generated examples. Changing a label does not verify a record.

## CSV fields

Use a comma-separated UTF-8 file with a header. The [importer](../hotspots/data_pipeline.py) accepts the names below. Choose one header per field. Only the first three rows are required.

| Field and aliases | Type and example | Import behavior |
| --- | --- | --- |
| `latitude`, `lat` | Decimal degrees, 29.38 | Must be between −90 and 90. |
| `longitude`, `lon`, `lng` | Decimal degrees, 79.45 | Must be between −180 and 180. |
| `observation_time`, `detected_at`, `acq_date` | Timestamp or date, `2025-05-18T08:24:00Z` | Missing or unparseable dates skip the row. Times without a zone default to UTC. |
| `acq_time` | HHMM text, `0824` | Pair with a date such as `2025-05-18`. A malformed time can fall back to midnight when the date parses. |
| `confidence` | Number or category, `84` or `n` | Numeric scores are rounded and clamped to 0–100. Low, nominal and high (`l`, `n`, `h`) map to 30, 65 and 90. Missing or unrecognized text yields no score. |
| `frp`, `frp_mw` | Fire radiative power in MW, 9.6 | Negative values become zero. Blank or nonnumeric values become missing. |
| `brightness`, `brightness_temp_k`, `bright_ti4` | Kelvin, 310.5 | Blank or nonnumeric values become missing. |
| `observation_id`, `id` | Text, `DEMO-001` | Generated from date and coordinates if absent. Use stable IDs unique within the first 32 characters. |
| `satellite_source`, `satellite`, `instrument` | Text, `VIIRS` | Defaults to a generic FIRMS label. |
| `location_name`, `location` | Text, `Demo ridge` | Defaults to Nainital Beat. |
| `forest_range`, `range` | Text, `Demo range` | Defaults to Nainital Forest Division. |
| `data_nature` | Text, `simulated` | Missing or unknown labels use the import default. |
| `status` | Text, `closed` | Defaults to `new`. An existing observation keeps its workflow status. |
| `notes` | Text, `Demo only` | Blank notes get a scoring explanation. Existing nonempty notes are preserved. |
| `priority` | Text, `high` | Overrides the calculated category when supplied. |
| `priority_score` | Numeric text, `75` | Read during validation but not written as a score by the CSV importer. |

Missing, malformed or out-of-range coordinates skip the row. The default Nainital bounds filter can also skip geographically valid points. `--no-filter-bounds` disables only the regional filter. Coordinates are rounded to five decimal places. A repeated observation ID updates an existing record, so check IDs before importing.
