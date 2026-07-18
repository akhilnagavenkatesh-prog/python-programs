#multiple inheritence
class a:
    def methodA(self):
        print("method A")
class b:
    def methodB(self):

        print("method B")
class c(a,b):
    pass
c=c()
c.methodA()
c.methodB()
