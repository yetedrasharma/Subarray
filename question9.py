a = input("Enter sentence: ")
words = a.split()
rev_words = []
for w in words:
    rev_words.append(w[::-1])
print(' '.join(rev_words))
