"""Unit tests for the Student Marks Management System."""

import unittest

from student_marks import calculate_grade, get_student_result


class StudentMarksTests(unittest.TestCase):
    def test_grade_for_high_percentage(self):
        self.assertEqual(calculate_grade(95), "A")

    def test_grade_for_low_percentage(self):
        self.assertEqual(calculate_grade(45), "F")

    def test_student_passes(self):
        result = get_student_result("Sai", [80, 90, 70])
        self.assertEqual(result["result"], "Pass")
        self.assertEqual(result["grade"], "B")

    def test_student_fails_if_subject_mark_is_below_35(self):
        result = get_student_result("Sai", [80, 30, 70])
        self.assertEqual(result["result"], "Fail")

    def test_invalid_marks_are_rejected(self):
        with self.assertRaises(ValueError):
            get_student_result("Sai", [80, 105])

    def test_empty_name_is_rejected(self):
        with self.assertRaises(ValueError):
            get_student_result(" ", [80, 90])


if __name__ == "__main__":
    unittest.main()
