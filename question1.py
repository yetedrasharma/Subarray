t = int(input("Enter number of strings: "))
for i in range(t):
    s = input("Enter string: ")
    vowels = 0
    consonants = 0
    for ch in s:
        if ch.isalpha():
            if ch in 'aeiou':
                vowels = vowels + 1
            else:
                consonants = consonants + 1
    print(vowels, consonants)
