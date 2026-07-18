#constructor overloading *args
class Demo:
    def __init__(self, *args):
        if len(args) == 1:
            print("One argument:", args[0])
        elif len(args) == 2:
            print("Two arguments:", args[0], args[1])
        else:
            print("No or more arguments")
Demo(5)
Demo(5, 10)
Demo()
