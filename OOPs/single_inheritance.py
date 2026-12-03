class Animal:
    @staticmethod
    def breath():
        print("Animal Breathes")
class Tiger(Animal):
    @staticmethod
    def roar():
        print("Tiger Roars")

t=Tiger()
t.roar()
t.breath()