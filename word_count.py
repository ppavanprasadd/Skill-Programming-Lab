# Word Frequency Counter

text = input().lower()

words = text.split()

frequency = {}

for word in words:
    frequency[word] = frequency.get(word, 0) + 1

for word, count in frequency.items():
    print(word, count)