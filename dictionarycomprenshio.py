square = {}
for i in range(1,6):
    square[i] = i * i
print(square)

square = {i: i * i for i in range(1,6)}
print(square)

word = ["apple", "banana", "cat"]
dict = {}
for i in word:
    dict[i] = len(i)
print(dict)

dict = {i : len(i) for i in word}
print(dict)