a = input("Enter string: ")
a = a + a
new_str = ""
for ch in a:
    if not ch.isupper():
        new_str = new_str + ch

result = ""
for ch in new_str:
    if ch in 'aeiou':
        result = result + '#'
    else:
        result = result + ch

print(result)
