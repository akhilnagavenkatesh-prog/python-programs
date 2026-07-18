#multiples of n using list comprehension
list=list(map(int,input("enter list elements : ").split()))
n=int(input("enter n value : "))
n1=[list[i] for i in range(len(list)) if list[i]%n==0]
print("multiples of ",n,"is : ",n1)
