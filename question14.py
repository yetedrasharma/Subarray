a = input("Enter string: ")
b = int(input("Enter ASCII value: "))
ch = chr(b)
if ch in a:
    print(a.index(ch))
else:
    print(-1)
