n = input("enter string : ")
pal=True
len=len(n)
left=0
right=len-1
while left<right:
    if n[left]!=n[right]:
        pal=False
        break
    else:
        left=left+1
        right=right-1
if(pal==True):
    print(n,"is a pallindrome string")
else:
    print(n,"is not a pallindrome string")
