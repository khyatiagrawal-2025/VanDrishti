"""Focused tests for coordinate validation and the Nainital bounding-box filter.

Covers issue #16: missing, malformed and out-of-range latitude/longitude, the
configured Nainital bounding box, boundary coordinates, and the documented
behaviour of the import with the region filter turned off. Nothing here talks
to NASA FIRMS; every case runs on in-memory data or a temporary CSV file.
"""

import os
import tempfile
from unittest.mock import patch

from django.test import TestCase

from .data_pipeline import import_observations_from_csv, validate_observation_record
from .models import Observation
from .scoring import NAINITAL_BOUNDS, in_nainital_bounds

VALID_ROW = {
    "observation_id": "VD-COORD-VALID",
    "latitude": 29.3952,
    "longitude": 79.4418,
    "observation_time": "2026-05-15 10:00:00",
    "confidence": 85,
    "frp": 12.0,
}


def row(**overrides):
    """Return a copy of a valid observation row with the given fields replaced."""
    merged = dict(VALID_ROW)
    for key, value in overrides.items():
        if value is _MISSING:
            merged.pop(key, None)
        else:
            merged[key] = value
    return merged


class _Missing:
    pass


_MISSING = _Missing()


class ValidateObservationRecordCoordinatesTests(TestCase):
    def test_valid_coordinates_are_accepted(self):
        ok, result = validate_observation_record(row())
        self.assertTrue(ok)
        self.assertEqual(result["latitude"], 29.3952)
        self.assertEqual(result["longitude"], 79.4418)
        self.assertTrue(result["in_nainital_bounds"])

    def test_missing_coordinate_keys_are_rejected(self):
        for key in ("latitude", "longitude"):
            with self.subTest(missing=key):
                ok, message = validate_observation_record(row(**{key: _MISSING}))
                self.assertFalse(ok)
                self.assertIn("Missing required latitude or longitude", message)

    def test_blank_coordinates_are_rejected(self):
        for value in ("", "   ", None):
            with self.subTest(value=value):
                ok, message = validate_observation_record(row(latitude=value))
                self.assertFalse(ok)
                self.assertIn("Missing required latitude or longitude", message)

    def test_malformed_coordinates_are_rejected(self):
        for value in ("not_a_number", "29.39N", [29.3952]):
            with self.subTest(value=value):
                ok, message = validate_observation_record(row(longitude=value))
                self.assertFalse(ok)
                self.assertIn("Malformed coordinates", message)

    def test_coordinates_outside_earthly_range_are_rejected(self):
        cases = [
            ({"latitude": 95.0}, "95.0"),
            ({"latitude": -90.5}, "-90.5"),
            ({"longitude": 181.0}, "181.0"),
            ({"longitude": -180.5}, "-180.5"),
        ]
        for overrides, expected in cases:
            with self.subTest(overrides=overrides):
                ok, message = validate_observation_record(row(**overrides))
                self.assertFalse(ok)
                self.assertIn("out of earthly range", message)
                self.assertIn(expected, message)

    def test_non_finite_coordinates_are_rejected(self):
        for value in ("nan", "inf", float("nan"), float("inf")):
            with self.subTest(value=value):
                ok, message = validate_observation_record(row(latitude=value))
                self.assertFalse(ok)
                self.assertIn("out of earthly range", message)

    def test_coordinates_just_outside_nainital_are_valid_but_flagged(self):
        # A real, well-formed coordinate outside the division is a valid record;
        # only the bounds filter decides whether it is stored.
        ok, result = validate_observation_record(row(latitude=29.09, longitude=79.45))
        self.assertTrue(ok)
        self.assertFalse(result["in_nainital_bounds"])


class NainitalBoundsTests(TestCase):
    def test_exact_boundary_corners_are_inside(self):
        corners = [
            (NAINITAL_BOUNDS["min_lat"], NAINITAL_BOUNDS["min_lng"]),
            (NAINITAL_BOUNDS["min_lat"], NAINITAL_BOUNDS["max_lng"]),
            (NAINITAL_BOUNDS["max_lat"], NAINITAL_BOUNDS["min_lng"]),
            (NAINITAL_BOUNDS["max_lat"], NAINITAL_BOUNDS["max_lng"]),
        ]
        for lat, lng in corners:
            with self.subTest(lat=lat, lng=lng):
                self.assertTrue(in_nainital_bounds(lat, lng))

    def test_one_step_outside_each_edge_is_outside(self):
        step = 0.0001
        cases = [
            (NAINITAL_BOUNDS["min_lat"] - step, 79.45),
            (NAINITAL_BOUNDS["max_lat"] + step, 79.45),
            (29.35, NAINITAL_BOUNDS["min_lng"] - step),
            (29.35, NAINITAL_BOUNDS["max_lng"] + step),
        ]
        for lat, lng in cases:
            with self.subTest(lat=lat, lng=lng):
                self.assertFalse(in_nainital_bounds(lat, lng))

    def test_bounds_follow_the_documented_configuration(self):
        # Guards against a silent change to the division box: the published
        # Nainital Forest Division bounds are 29.10-29.65 N, 79.10-79.80 E.
        self.assertEqual(
            NAINITAL_BOUNDS,
            {"min_lat": 29.10, "max_lat": 29.65, "min_lng": 79.10, "max_lng": 79.80},
        )


class ImportBoundsFilterTests(TestCase):
    def _write_csv(self, rows):
        handle = tempfile.NamedTemporaryFile("w+", delete=False, suffix=".csv", encoding="utf-8")
        handle.write("observation_id,latitude,longitude,observation_time,confidence,frp\n")
        for line in rows:
            handle.write(line + "\n")
        handle.close()
        return handle.name

    def test_filter_off_keeps_out_of_region_rows(self):
        path = self._write_csv(
            [
                "VD-COORD-IN,29.3800,79.4600,2026-05-15 10:00:00,85,12.0",
                "VD-COORD-BLR,12.9716,77.5946,2026-05-15 10:00:00,85,12.0",
            ]
        )
        try:
            result = import_observations_from_csv(path, filter_bounds=False)
        finally:
            os.remove(path)

        self.assertTrue(result["success"])
        self.assertEqual(result["created"], 2)
        self.assertEqual(result["skipped"], 0)
        self.assertTrue(Observation.objects.filter(observation_id="VD-COORD-IN").exists())
        self.assertTrue(Observation.objects.filter(observation_id="VD-COORD-BLR").exists())

    def test_filter_on_skips_out_of_region_rows(self):
        path = self._write_csv(
            [
                "VD-COORD-IN,29.3800,79.4600,2026-05-15 10:00:00,85,12.0",
                "VD-COORD-BLR,12.9716,77.5946,2026-05-15 10:00:00,85,12.0",
            ]
        )
        try:
            result = import_observations_from_csv(path, filter_bounds=True)
        finally:
            os.remove(path)

        self.assertTrue(result["success"])
        self.assertEqual(result["created"], 1)
        self.assertEqual(result["skipped"], 1)
        self.assertFalse(Observation.objects.filter(observation_id="VD-COORD-BLR").exists())
        self.assertTrue(any("outside Nainital boundary" in error for error in result["errors"]))

    def test_boundary_corner_rows_survive_the_filter(self):
        path = self._write_csv(
            [
                "VD-COORD-MIN,29.10,79.10,2026-05-15 10:00:00,85,12.0",
                "VD-COORD-MAX,29.65,79.80,2026-05-15 10:00:00,85,12.0",
                "VD-COORD-EDGE,29.6501,79.80,2026-05-15 10:00:00,85,12.0",
            ]
        )
        try:
            result = import_observations_from_csv(path, filter_bounds=True)
        finally:
            os.remove(path)

        self.assertTrue(result["success"])
        self.assertEqual(result["created"], 2)
        self.assertEqual(result["skipped"], 1)
        self.assertTrue(Observation.objects.filter(observation_id="VD-COORD-MIN").exists())
        self.assertTrue(Observation.objects.filter(observation_id="VD-COORD-MAX").exists())
        self.assertFalse(Observation.objects.filter(observation_id="VD-COORD-EDGE").exists())

    def test_import_never_calls_the_live_firms_fetcher(self):
        path = self._write_csv(["VD-COORD-IN,29.3800,79.4600,2026-05-15 10:00:00,85,12.0"])
        try:
            with patch(
                "hotspots.data_pipeline.fetch_firms_live_data",
                side_effect=AssertionError("import must not call NASA FIRMS"),
            ):
                result = import_observations_from_csv(path, filter_bounds=True)
        finally:
            os.remove(path)

        self.assertTrue(result["success"])
        self.assertEqual(result["created"], 1)
