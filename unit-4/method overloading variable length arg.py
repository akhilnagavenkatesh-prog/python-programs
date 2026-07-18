#method overloading variable length arg
class calculate:
    def add(self,*args):
        total=0
        for i in args:
            total+=i
        return total
obj=calculate()
print(obj.add(2,3))
print(obj.add(4,7,9))
print(obj.add(2,3,8,6))
        
