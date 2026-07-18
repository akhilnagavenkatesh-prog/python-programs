#destructor
import time
class test:
    def __init__(self):
        print("object initialization..")
    def __del__(self):
        print("fullfilling last wish and performing clean up activities....")
t1=test()
t1=None
time.sleep(5)
print("end of application")
