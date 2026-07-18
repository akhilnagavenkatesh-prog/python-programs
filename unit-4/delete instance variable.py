#delete instance variable
class emp:
    def __init__(self,name,empid):
        self.name=name
        self.empid=empid
        self.salary=50000
        print("constuctor initialized:")
        print(self.__dict__)
    def remove_salary(self):
        del self.salary
        print("after deleting 'salary' with in class:")
        print(self.__dict__)
e1=emp("akhil",416)
del e1.empid
print("after deleting 'empid' from outdide class:")
print(e1.__dict__)
e1.remove_salary()
    
