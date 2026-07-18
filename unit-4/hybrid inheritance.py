#hybrid inheritance
class a:
    def methodA(self):
        print("A")
class b(a):
    def methodB(self):
        print("B")
class c:
    def methodC(self):
        print("C")
class d(b,c):
    pass
d=d()
d.methodA()
d.methodB()
d.methodC()

        
