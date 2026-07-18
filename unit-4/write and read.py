#write and read
fp = open("test.txt", "w+")
print(fp.tell())
fp.write("Hello Akhil")
print("After writing, pointer position:", fp.tell())
fp.seek(0)
data = fp.read()
print("File content:", data)
fp.close()
