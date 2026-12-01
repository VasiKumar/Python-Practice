class Animal:
    cells=True
    def breath(self):
        print("Animal breaths")

    def living(self):
        print("Animal is living being")

class Mammal(Animal):
    def charcters(self):
        self.cells

class Human(Mammal):
    print("Human Breaths")

h1=Human()
print(h1.breath())
print(h1.cells)
print(h1.living())