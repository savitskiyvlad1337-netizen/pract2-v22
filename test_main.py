
import unittest

from main import avg_grade, is_passed


class AvgGradeTests(unittest.TestCase):
    def test_average(self) -> None:
        self.assertAlmostEqual(avg_grade([5, 4, 4, 3, 5]), 4.2)

    def test_single_grade(self) -> None:
        self.assertEqual(avg_grade([4]), 4)

    def test_empty_list_raises(self) -> None:
        with self.assertRaises(ValueError):
            avg_grade([])


class IsPassedTests(unittest.TestCase):
    def test_passed_on_border(self) -> None:
        self.assertTrue(is_passed(4))

    def test_not_passed(self) -> None:
        self.assertFalse(is_passed(3.99))


if __name__ == "__main__":
    unittest.main()
