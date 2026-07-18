"write mode"
fp=open("input.txt","w")
print(fp.tell())
fp.write("akhil naga venkatesh")
print(fp.tell())
lines=["john\n","nandha\n","lavala\n"]
fp.writelines(lines)
print(fp.tell())
fp.close
