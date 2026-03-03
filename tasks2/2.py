# === Завдання 2 ===

class Student:
    def __init__(self, name, group, avg_grade):
        self.name = name
        self.group = group
        self.avg_grade = avg_grade
    
    def show_info(self):
        print(f"Студент: {self.name}")
        print(f"Група:   {self.group}")
        print(f"Середній бал: {self.avg_grade:.2f}")
        print("-" * 30)


s1 = Student("USER_1", "ІП-21", 4.37)
s2 = Student("USER_2", "ІП-22", 4.81)
s3 = Student("USER_3", "ІП-21", 3.92)

for student in [s1, s2, s3]:
    student.show_info()