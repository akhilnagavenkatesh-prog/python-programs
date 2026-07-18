#instance variable
class student:
    def __init__(self,name,age):
        self.name=name
        self.age=age
        print("inside constructor:")
        print("name:",self.name)
        print("age:",self.age)
    def update_marks(self,marks):
        self.marks=marks
        print("inside instance method")
        print(f"{self.name}'s marks updated to:",self.marks)
s1=student("akhil",18)
print("outside of class")
print("name(before):",s1.name)
s1.name="nandha"
print("name(after):",s1.name)
s1.update_marks(8.63)
print("marks(outside):",s1.marks)
