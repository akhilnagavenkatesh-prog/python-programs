''' ARMSTRONG NUMBER'''
n=int(input("enter n number : " ))
s=0
n1=len(n)
for i in n:
   d=i
   s=s+d**n1
if(s==int(n)):
        print(n,"is armstrong number")
else:
    print(n,"is not a armstrong number")
