# 3-m
class StudentGrade:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade

    def check_pass(self):
        if self.grade >= 60:
            print(f"{self.name} o'tdi")
        else:
            print(f"{self.name} yiqildi")

    def info(self):
        print(f"{self.name} {self.grade} ")


s1 = StudentGrade("Ali", 85)
s1.check_pass()
s1.info()

s2 = StudentGrade("Ali", 34)
s2.check_pass()
s2.info()
