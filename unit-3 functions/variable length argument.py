#variable length argument
def sum(*n):
    total=0
    for n1 in n:
        total=total+n1
    print("sum: ",total)
sum()
sum(10,20,30)
sum(10,20,30,40)
