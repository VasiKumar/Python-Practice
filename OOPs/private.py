class Account:
    def __init__(self,number,password):
        self.number=number
        #making password private
        self.__password=password

a=Account(12345,"PlayGames123")
print(a.number)
print(a.password)
