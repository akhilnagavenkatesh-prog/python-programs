string=input("enter a string: ")
vowels="aeiouAEIOU"
v_count=0
c_count=0
digit=0
for ch in string:
    if ch in vowels:
        v_count=v_count+1
    elif ch.isalpha():
        c_count=c_count+1
    elif ch.isdigit():
        digit=digit+1
print("vowels: ",v_count)
print("consonents: ",c_count)
print("digits: ",digit)
