#append method
fp=open("input.txt","a")
print(fp.tell())
fp.writelines(["dora\n","bheem\n","ben10"])
print(fp.tell())
fp.close()
