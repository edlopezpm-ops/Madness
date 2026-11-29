import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import build


class DirectoryValidationTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((build.ROOT / "jobs.json").read_text(encoding="utf-8"))
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        root_patch = patch.object(build, "ROOT", self.root)
        root_patch.start()
        self.addCleanup(root_patch.stop)

    def validate(self):
        (self.root / "jobs.json").write_text(json.dumps(self.data), encoding="utf-8")
        build.build()

    def test_rejects_coordinates_outside_radius_despite_stored_distance(self):
        self.data["locations"][0]["lat"] += 2
        with self.assertRaisesRegex(ValueError, "outside the one-mile radius"):
            self.validate()

    def test_rejects_distance_inconsistent_with_coordinates(self):
        self.data["locations"][0]["distanceMiles"] = 0.5
        with self.assertRaisesRegex(ValueError, "does not match its coordinates"):
            self.validate()

    def test_rejects_coordinates_outside_latitude_range(self):
        self.data["locations"][0]["lat"] += 360
        with self.assertRaisesRegex(ValueError, "valid latitude and longitude"):
            self.validate()

    def test_rejects_duplicate_location_id(self):
        self.data["locations"].append(self.data["locations"][0].copy())
        with self.assertRaisesRegex(ValueError, "Location IDs must be unique"):
            self.validate()
