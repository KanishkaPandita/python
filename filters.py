ages = [5,12,17,18,24]
def myfun(x):
    if x<18:
        return False
    else:
        return True
adults = list(filter(myfun,ages))
for x in adults:
    print(x)

#using filter and lambda function
ages = [5,12,17,18,24]
adults = list(filter(lambda x : x >= 18, ages))
for x in adults:
    print(x)
#function ka through adults check

#Find even values of a list using filter.
numbers = [10, 15, 20, 25, 30, 35, 40]
even = list(filter(lambda x: x % 2 == 0, numbers))
print(even)

even = [1,2,3,4,5,6,7,8]
def is_even(x):
    if x % 2 == 0:
        return True
    else:
        return False
even_num = list(filter(is_even,even))
for x in even_num:
    print(x)