p = int(input("enter p value : "))
t = int(input("enter t value : "))
r = int(input("enter r value : "))
a=p*(1+r/100)**t
ci=a-p
print("compound intrest is {:.2f}".format(ci))
