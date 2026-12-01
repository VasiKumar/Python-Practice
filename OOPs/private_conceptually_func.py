class Person:
    def __hello(self):
        print("Hello person")
    def welcome(self):
        self.__hello()
pr1=Person()
pr1.welcome()