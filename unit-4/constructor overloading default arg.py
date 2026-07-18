#constructor overloading default arg
class Demo:
    def __init__(self, a=None, b=None):
        if a is not None and b is not None:
            print("Two arguments:", a, b)
        elif a is not None:
            print("One argument:", a)
        else:
            print("No arguments")
Demo()
Demo(10)
Demo(10, 20)
