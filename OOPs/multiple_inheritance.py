class A:
    @staticmethod
    def funcA():
        print("A")

class B:
    @staticmethod
    def funcB():
        print("B")

class C(A,B):
    @staticmethod
    def funcC():
        print("C")

cc=C()
cc.funcA()
cc.funcB()
cc.funcC()