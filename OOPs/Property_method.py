class Student:
    def __init__(self,phy,chem,math):
        self.phy=phy
        self.chem=chem
        self.math=math

    @property
    def percentage(self):
        return str((self.phy + self.chem + self.math) /3) +" %"

s=Student(98,99,100)
s.phy=62
print(s.percentage)
#no need to print as calling a funtion treat it as a variable