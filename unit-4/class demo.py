#class demo
class student:
    '''class demo on student class'''
    def __init__(self):
        self.name='akhil'
        self.marks=8.63
        self.age=18
    def talk(self):
        print("hello i am :",self.name)
        print("my age is :",self.age)
        print("my marks are:",self.marks)
s=student()
s.talk()
