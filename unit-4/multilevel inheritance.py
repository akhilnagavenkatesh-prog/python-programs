#multilevel inheritance
class a:
    def methodA(self):
        print("A")
class b(a):
    def methodB(self):
        print("B")
class C(b):
    def methodC(self):
        print("c")
c=C()
c.methodA()
c.methodB()
c.methodC()
