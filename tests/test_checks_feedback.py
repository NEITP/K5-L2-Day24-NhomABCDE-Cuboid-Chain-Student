"""Regression tests for the Day 24 VF annotation feedback."""

import csv
import importlib.util
import math
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import numpy as np


CHECKS_PATH = Path(__file__).resolve().parents[1] / "ket-qua" / "checks.py"
SPEC = importlib.util.spec_from_file_location("day24_checks", CHECKS_PATH)
checks = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(checks)


def cloud(x, y, z):
    return np.column_stack((x, y, np.broadcast_to(z, np.shape(x)), np.zeros_like(x)))


class FeedbackTest(unittest.TestCase):
    def setUp(self):
        self.box = dict(id="1", cls="Car", x=0.0, y=0.0, z=-1.0,
                        l=4.4, w=1.8, h=1.5, yaw=0.0, occluded=False)
        ground_y = np.linspace(-4.0, 4.0, 600)
        self.road = cloud(np.full_like(ground_y, 3.0), ground_y, -1.78)

    def context(self, points):
        return checks.Context(points, [self.box])

    def test_ground_rejects_deep_return_cluster_but_detects_floating_box(self):
        noise_y = np.linspace(-4.0, 4.0, 42)
        noise = cloud(np.full_like(noise_y, 3.0), noise_y, -13.18)
        ctx = self.context(np.vstack((self.road, noise)))
        self.assertAlmostEqual(ctx.ground_z(self.box), -1.78)
        self.assertEqual(checks.rule_day(self.box, ctx), [])
        self.assertEqual(checks.rule_day(dict(self.box, z=-0.6), ctx), ["E2"])
        self.assertIsNone(self.context(noise).ground_z(self.box))

    def test_center_shift_checks_quantile_midpoint_in_box_coordinates(self):
        u, v = np.meshgrid(np.linspace(-0.9, 2.1, 21), np.linspace(-0.75, 0.75, 13))
        yaw = self.box["yaw"] = math.radians(40)
        c, s = math.cos(yaw), math.sin(yaw)
        points = cloud((c*u-s*v).ravel(), (s*u+c*v).ravel(), -0.6)
        self.assertEqual(checks.rule_center_shift(self.box, self.context(points)), ["E7"])
        self.assertEqual(checks.rule_center_shift(dict(self.box, occluded=True), self.context(points)), [])

    def test_single_face_does_not_flag_either_center_or_yaw(self):
        y = np.linspace(-0.8, 0.8, 80)
        points = cloud(np.full_like(y, 2.0), y, -0.6)
        ctx = self.context(np.vstack((self.road, points)))
        self.assertEqual(checks.rule_center_shift(self.box, ctx), [])
        self.assertEqual(checks.rule_yaw_align(self.box, ctx), [])

    def test_yaw_preserves_detection_with_points_spanning_the_footprint(self):
        x = np.linspace(-1.27, 1.27, 101)
        points = cloud(x, x * math.tan(math.radians(35)), -0.6)
        ctx = self.context(np.vstack((self.road, points)))
        self.assertEqual(checks.rule_yaw_align(self.box, ctx), ["E1"])
        self.assertEqual(checks.rule_yaw_align(dict(self.box, yaw=math.pi), ctx), ["E1"])

    def test_round_two_scope_includes_the_30_m_boundary(self):
        row = dict(self.box, frame="s02f05", **{"class": "Car"})
        row.pop("cls")
        row["occluded"] = 0
        with TemporaryDirectory() as folder:
            path = Path(folder) / "r2_L2_T.csv"
            with path.open("w", encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(handle, fieldnames=checks.FIELDS)
                writer.writeheader()
                writer.writerow(dict(row, id="near", x=18, y=24))
                writer.writerow(dict(row, id="far", x=18, y=25))
            self.assertEqual(len(checks.load_snapshot(path)["s02f05"]), 2)
            self.assertEqual([b["id"] for b in checks.load_snapshot(path, guideline="v1")["s02f05"]], ["near"])

    def test_round_two_size_tolerances_depend_on_class(self):
        ctx = checks.Context(self.road, [self.box], guideline="v1")
        self.assertAlmostEqual(ctx.size_range("Car")[0][0], 3.61)
        self.assertAlmostEqual(ctx.size_range("Bus")[0][1], 19.425)
        self.assertAlmostEqual(ctx.size_range("Cyclist")[0][0], 1.44)
        self.assertAlmostEqual(ctx.size_range("Pedestrian")[2][1], 2.145)
        self.assertEqual(checks.rule_size(dict(self.box, l=3.5), ctx), ["E3"])

    def test_round_two_ground_ghost_requires_low_90th_percentile(self):
        x = np.linspace(-0.6, 0.6, 7)
        low = cloud(x, np.zeros_like(x), -1.58)
        sparse = checks.Context(np.vstack((self.road, low[:4])), [self.box], guideline="v1")
        self.assertEqual(checks.rule_ground_ghost(self.box, sparse), [])
        ctx = checks.Context(np.vstack((self.road, low)), [self.box], guideline="v1")
        self.assertEqual(checks.rule_ground_ghost(self.box, ctx), ["E6"])
        low[-1, 2] = -1.18
        ctx = checks.Context(np.vstack((self.road, low)), [self.box], guideline="v1")
        self.assertEqual(checks.rule_ground_ghost(self.box, ctx), [])
