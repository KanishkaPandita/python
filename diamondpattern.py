# Pyramid Pattern
#1 decreasing spaces
#2 increasing star
#3 increasing star
print("Diamond Pattern")
n = 5
for i in range(n-1): #row
    for j in range(n-i): #stars
        print(" ", end = " " )
    for j in range(i):
        print("*", end =  " ")
    for j in range(i+1):
        print("*", end = " ")
    print()

# Inverted Pyramid Pattern
#1 increasing spaces
#2 decreasing stars
#3 decreasing stars
n = 5
for i in range(5): #rowexttr
    for j in range(i+1): #stars
        print(" ", end = " " )
    for j in range(i+1,n):
        print("*", end =  " ")
    for j in range(n-i):
        print("*", end = " ")
    print()


