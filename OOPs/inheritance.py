class Car:

    def brakes(self):
        print("Brakes applied")

    def engine(self):
        print("Engine present")
class Toyota(Car):

    def colour(self):
        print("colour is Red")

    def speed(self):
        print("Max speed is 100 KM/H")

t= Toyota()
t.brakes()