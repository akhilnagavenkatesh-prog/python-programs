import math
n = int(input("enter n value : "))
sq = math.sqrt(n)
print("square value of %d is :%d "%(n,sq))
if sq*sq == n:
    print("%d is perfect square"%n)
else:
    print("%d is not a perfect square"%n)
