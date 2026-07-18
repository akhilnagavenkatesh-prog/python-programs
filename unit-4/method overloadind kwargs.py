#method overloadind kwargs
class Demo:
    def show(self, **kwargs):
        if 'name' in kwargs and 'age' in kwargs:
            print("Name:", kwargs['name'], "Age:", kwargs['age'])
        elif 'name' in kwargs:
            print("Name:", kwargs['name'])
        else:
            print("No data")
obj = Demo()
obj.show(name="Akhil")
obj.show(name="Akhil", age=18)
obj.show()
