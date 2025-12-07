class Student:

    def __init__ (self, MISIS, stdName, mark):
        self.__MISIS = MISIS
        self.__stdName = stdName
        self.__mark = mark 

    def __str__(self):
         return f'Student info: {self.__MISIS}, {self.__stdName} and {self.__mark}'
  
    def result(self):
         if self.__mark > 40:
              return(f'{self.__stdName} is passed')
         else:
              return f'{self.__stdName} is failed'
         

std1 = Student("M01085971", "Eli", 99)
std2 = Student("M01014637", "Rayan", 95)
std3 = Student("M0105678", "Mike", 35)
print(std1.result())
print(std2.result())
print(std3.result())
