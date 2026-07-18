#class demo passing parameters
class student:
    def __init__(self,name,age,marks):
        self.name=name
        self.age=age
        self.marks=marks
    def talk(self):
        print("hello i am:",self.name)
        print("my age is:",self.age)
        print("my marks are:",self.marks)
s=student('akhil',18,8.63)
s.talk()
