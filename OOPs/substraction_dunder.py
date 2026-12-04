class Complex:
    def __init__(self,real,img):
        self.real=real
        self.img=img

    def showNumber(self):
        print(self.real,"i +", self.img,"j")

    def __sub__(self,num2):
        newReal = self.real - num2.real
        newImg = self.img - num2.img

        return Complex(newReal,newImg)

num1=Complex(3,10)
num1.showNumber()

num2=Complex(30,9)
num2.showNumber()

#num3=num1.__sub__(num2)
num3=num1-num2
num3.showNumber()