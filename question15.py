a = input("Enter string A: ")
b = input("Enter string B: ")
if b in a:
    print(a.index(b))
else:
    print(-1)
