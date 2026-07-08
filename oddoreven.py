#WAP to find whether a number is odd or even using function.
def odd_even(num):
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"
n = int(input("Enter a number:"))
print(odd_even(n))