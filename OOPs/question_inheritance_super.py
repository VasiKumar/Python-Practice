class Account:
    def __init__(self,holder_name,balance):
        self.holder_name=holder_name
        self.balance=balance

    def display(self):
        print("Holder Name: ",self.holder_name)
        print("Account Balance: ",self.balance)

class SavingsAccount(Account):
    def __init__(self,holder_name,balance,interest_rate):
        super().__init__(holder_name,balance)
        self.interest_rate=interest_rate

    def show_interest(self):
        print("interest Rate: ",self.interest_rate,"%")

s=SavingsAccount("Rahul",50000,5)

s.display()
s.show_interest()

