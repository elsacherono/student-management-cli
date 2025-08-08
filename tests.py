# tests/test_student.py

import unittest
from student import Student

class TestStudent(unittest.TestCase):
    def test_calculate_average(self):
        s = Student("Dennis", 14, "Grade 9", ["Math", "CS"], [90, 100])
        self.assertEqual(s.calculate_average(), 95)

    def test_to_dict_and_back(self):
        s = Student("Alice", 13, "Grade 8", ["Math", "Science"], [80, 90])
        s_dict = s.to_dict()
        s2 = Student.from_dict(s_dict)
        self.assertEqual(s2.name, "Alice")
        self.assertEqual(s2.calculate_average(), 85)

if __name__ == "__main__":
    unittest.main()
