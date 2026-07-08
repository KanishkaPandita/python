list = [60,-10, -50, -30, 0, 15]
largest = second_largest = float('-inf')

for i in list:
    if i > largest:
        second_largest = largest
        largest = i
    elif i > second_largest and i!=largest:
        second_largest = i
print(second_largest)