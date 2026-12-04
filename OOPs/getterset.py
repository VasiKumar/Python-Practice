class Student:
    def __init__(self,value):
        self.__abc=value

    @property
    def marks(self):
        return self.__abc

    @marks.setter
    def marks(self,val):
        self.__abc=val


s=Student(30)
print(s.marks)

s.marks=90
print(s.marks)