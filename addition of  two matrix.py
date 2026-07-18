#addition of  two matrix
n = int(input("enter order of a matrix: "))
print("enter elements in first matrix : ")
m1 = [list(map(int,input("enter row elements : ").split())) for i in range(n)]
print("enter elements in second matrix : ")
m2 = [list(map(int,input("enter row elements : ").split())) for i in range(n)]
m3 = []
for i in range(n):
    for j in range(n):
        m3.append(m1[i][j]+m2[i][j])
print("addition of matrix is ")
k=0
for i in range(n):
    for j in range(n):
        print(m3[k],end="")
        k+=1
    print()
                 

        
