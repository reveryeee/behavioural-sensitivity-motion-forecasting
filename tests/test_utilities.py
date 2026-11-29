"""Synthetic smoke tests for the extracted functions; not AV2 validation."""
import unittest
import numpy as np
from behavioural_sensitivity.geometry import (
    wrap_angle, target_basis, relative_geometry, point_to_polyline_distance,
    point_in_polygon, containment_first_lane_assignment,
)
from behavioural_sensitivity.interventions import build_position_counterfactual_35, scalar_profiles_59

class UtilityTests(unittest.TestCase):
    def test_target_frame(self):
        g = relative_geometry([0, 0], [3, 4], 0)
        self.assertAlmostEqual(g['d_parallel'], 3)
        self.assertAlmostEqual(g['d_perp'], 4)
        self.assertAlmostEqual(g['euclidean_distance'], 5)
        self.assertAlmostEqual(wrap_angle(np.pi), -np.pi)
        a, b = target_basis(np.pi / 4)
        self.assertAlmostEqual(float(a @ b), 0)

    def test_distance_and_polygon(self):
        self.assertAlmostEqual(point_to_polyline_distance([1, 2], [[0, 0], [2, 0]]), 2)
        poly = np.array([[0, 0], [4, 0], [4, 2], [0, 2]])
        self.assertTrue(point_in_polygon([2, 1], poly))
        self.assertFalse(point_in_polygon([5, 1], poly))
        lane = {'polygon': poly, 'centerline': np.array([[0, 1], [4, 1]]),
                'xmin': 0, 'xmax': 4, 'ymin': 0, 'ymax': 2}
        containment_first_lane_assignment([2, 1], {'example': lane})

    def test_cf_zero_and_braking(self):
        p = np.column_stack((np.arange(10, dtype=float), np.zeros(10)))
        zero = build_position_counterfactual_35(p, np.zeros(10))
        np.testing.assert_allclose(zero['cf_positions'], p)
        brake = build_position_counterfactual_35(p, np.linspace(0, 1, 10))
        self.assertTrue(brake['geometry_feasible'])
        self.assertLess(brake['cf_positions'][-1, 0], p[-1, 0])

    def test_merging_profiles(self):
        dv, ds = scalar_profiles_59(1, 1.0)
        self.assertEqual(len(dv), 10)
        self.assertAlmostEqual(dv[-1], 1.5)
        self.assertAlmostEqual(ds[-1], 0.5)
        dv2, ds2 = scalar_profiles_59(-1, .5)
        np.testing.assert_allclose(dv2, -.5 * dv)
        np.testing.assert_allclose(ds2, -.5 * ds)

if __name__ == '__main__':
    unittest.main()
