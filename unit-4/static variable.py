#static variable
class student:
    college_name="aditya college"
    def __init__(self):
        student.college_name="aditya engineering college"
    def show_details(self):
        print("accesssed in instance method:",student.college_name)
    @classmethod
    def change_college_name(cls,new_name):
        cls.college_name=new_name
    @staticmethod
    def display_college_name():
        print("accessed in static method:",student.college_name)
s1=student()
print("outside class (using obj):",s1.college_name)
print("outside class (using class):",student.college_name)
s1.show_details()
student.change_college_name("aditya university")
student.display_college_name()
