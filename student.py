# student.py

class Student:
    def __init__(self, name, age, class_level, subjects, grades):
        self.name = name
        self.age = age
        self.class_level = class_level
        self.subjects = subjects
        self.grades = grades

    def calculate_average(self):
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)

    def __str__(self):
        avg = self.calculate_average()
        return f"{self.name} | Age: {self.age} | Class: {self.class_level} | Avg Grade: {avg:.2f}"
    
    def to_dict(self):
        return {
            "name": self.name,
            "age": self.age,
            "class_level": self.class_level,
            "subjects": self.subjects,
            "grades": self.grades
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["name"],
            data["age"],
            data["class_level"],
            data["subjects"],
            data["grades"]
        )
