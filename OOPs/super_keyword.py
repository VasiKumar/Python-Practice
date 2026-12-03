class Person:
    def __init__(self,name):
        self.name=name

class Employee(Person):
    def __init__(self,name,salary):
        super().__init__(name)
        self.salary=salary
        

e1=Employee("Raju",30000)
print(e1.name)
print(e1.salary)