#print even numbers from a given list
list = list(map(int,input("enter elements : ").split()))
list1=[]
for i in range(len(list)):
    if list[i]%2==0:
        list1.append(list[i])
print("even numbers from the given list : ",list1)
