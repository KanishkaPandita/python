a = []
for i in range(1, 6):
    a.append(i * 2)
# converting into LC
a = [i * 2 for i in range(1,6)]
a = []
for i in range(1, 50):
    if i % 7 == 0:
        a.append(i)
print(a)


# a= list[int]
# a = [num if num<5 else num*2 for num in range(2,9)]
# print(a)


a=[]
for num in range(2,9):
    if num<5:
        a.append(num)
    else:
        a.append(num*2)
print(a)


values=[35,63,22,15,9,88,77]
a=[num for nums in values if nums % 3 == 0]
print(a)


list = [("a",11),("b", 12), ("c", 13)]
NL = [n*3 for (x,n) in list if x=='b'or x == 'c']
print(NL)

result = []
for x in [10,5,2]:
    for y in [2,3,4]:
        result.append(x**y)
print(result)

result = [x**y for x in [10,5,2] for y in [2,3,4]]
print(result)