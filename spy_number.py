n=int(input("enter number : "))
temp=n
sum=0
prod=1
while(n>0):
    d=n%10
    print(n)
    sum=sum+d
    prod=prod*d
    n=n//10
    print(n)
if(sum==prod):
    print(f"{temp} is spy number")
else:
    print(f"{temp} is not spy number")
