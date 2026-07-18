#appand + method
fp = open("input.txt", "a+")
print("Pointer position:", fp.tell())  
fp.write("hello\n")
fp.seek(0)
data = fp.read()
print(data)
fp.close()
