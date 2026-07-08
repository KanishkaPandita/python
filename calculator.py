a = int(input("Enter First Number:"))
b = int(input("Enter Second Number:"))
c = int(input("Enter Operation: \n 1. +\n 2. -\n 3. *\n 4. /\n 5. //"))
if c==1:
    print("Result = ",a+b)
elif c==2:
    print("Result = ",a-b)
elif c==3:
    print("Result = ",a/b)
elif c==4:
    print("Result = ",a*b)
elif c==5:
    print("Result = ",a//b)
else:
    print("Error")