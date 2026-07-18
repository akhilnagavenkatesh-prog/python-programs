#trace of a matrix
n=int(input("enter n value : "))
m=tuple(tuple(map(int,input("enter value : ").split( )))for _ in range(n))
trace=0
for i in range(n):
    trace=trace+m[i][i]
print("trace of matrix is : ",trace)
