#reverse vowels of a given string
s=input("enter string: ")
s1=list(s)
v="aeiouAEIOU"
left,right=0,len(s)-1
while(left<right):
    if s1[left] not in v:
        left+=1
    if s1[right] not in v:
        right-=1
    else:
        s1[left],s1[right]=s1[right],s1[left]
        left+=1
        right-=1
print(''.join(s1))
