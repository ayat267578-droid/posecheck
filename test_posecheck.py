import unittest
from posecheck import analyze


class MetricsTests(unittest.TestCase):
    def test_constant_motion(self):
        result = analyze([(0, 0, 0), (1, 0, 0), (2, 0, 0)], 2)
        self.assertEqual(result["peak_speed"], 2)
        self.assertEqual(result["peak_acceleration"], 0)
        self.assertEqual(result["contact_horizontal_distance"], 2)

    def test_airborne(self):
        result = analyze([(0, 0, 0), (0, 0, 1), (1, 0, 0)], 1)
        self.assertEqual(result["contact_horizontal_distance"], 0)
        self.assertGreater(result["peak_acceleration"], 0)

    def test_invalid(self):
        for points, fps in [([], 30), ([(0, 0, 0)] * 2, 0), ([(0, 0, 0), (0, 0, float("nan"))], 30)]:
            with self.assertRaises(ValueError):
                analyze(points, fps)


if __name__ == "__main__":
    unittest.main()
