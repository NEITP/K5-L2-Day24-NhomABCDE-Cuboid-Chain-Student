"""Regression tests for the Day 24 VF annotation feedback."""

import importlib.util
import math
from pathlib import Path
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
