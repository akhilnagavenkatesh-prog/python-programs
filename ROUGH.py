n=int(input("enter n value:"))
l1=list(map(int,input("enter n elements:").split()))
l2=[]
l2.append(l1[-1])
l2.append(l1[-2])
l2.append(l1[-3])
l2.sort()
print(l2)
