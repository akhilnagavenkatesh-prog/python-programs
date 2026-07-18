#keywords variable length argument
def display(**kwargs):
    for k,v in kwargs.items():
        print(k,"=",v)
display(n1=10,n2=20,n3=30)
display(name="akhil",rno="25b11ai416",cgpa=8.63)
