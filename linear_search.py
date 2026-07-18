#linear search
list=list(map (int,input("enter list values : ").split()))
key=int(input("enter key value : "))
found=0
for i in range(len(list)):
    if (key==list[i]):
        found=1
        print(key," is found at position ",i+1)
        break
if (found==0):
    print(key," is not found")
    
        
