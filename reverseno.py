#find the reverse ofa number using function
def reverse():
    num = int(input("number :"))
    rev = 0
    while num > 0:
        digit = num % 10
        rev = rev * 10 + digit
        num = num // 10
    return rev

x = reverse()
print("Reverse of the number is:", x)