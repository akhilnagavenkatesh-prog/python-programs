#max product of 3 numbers
nums=list(map(int,input("enter numbers: ").split()))
nums.sort()
p1=nums[-1]*nums[-2]*nums[-3]
p2=nums[0]*nums[1]*nums[-1]
m=max(p1,p2)
print("maximum product is ",m)
