#method overloading default arg
class demo:
    def greet(self,name=None):
        if name:
            print("hello",name)
        else:
            print("hello")
obj=demo()
obj.greet("akhil")
obj.greet()
