class Student:
    def __init__(self, MISIS, stdName, mark):
         self.MISIS = MISIS
         self.stdName = stdName
         self.mark = mark
    def __str__(self):
         return f'Student info: {self.MISIS}, {self.stdName} and {self.mark}'
    
std1 = Student("M01085971", "Eli", 99)
std2 = Student("M01014637", "Rayan", 95)
print(std1)

