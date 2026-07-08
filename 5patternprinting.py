# Pattern Printing
print("Pattern Printing")
n = 5 
for i in range(n): #rows
    for j in range(n): #stars
        print("*", end = " ")
    print()

# Increasing Triangle Pattern
print("Increasing Triangle Pattern")
n = 5
for i in range(n): #row
    for j in range(i+1): #stars
        print("*", end = " ")
    print()

# Decreasing Triangle Pattern
print("Decreasing Triangle Pattern")
n = 5
for i in range(n): #row
    for j in range(n-i): #stars
        print("*", end = " " )
    print()

# Right-Angled Triangle Pattern
print("Right-Angled Triangle Pattern")
n = 5
for i in range(n): #row
    for j in range(n-i): #spaces
        print(" ", end = " ")
    for j in range(i+1): #stars
        print("*", end = " ")
    print()

# Inverted Right-Angled Triangle
#1 increasing spaces
#2 decreasing stars
print("Inverted Right-Angled Triangle")
n = 5
for i in range(n): #row
    for j in range(i+1): #spaces
        print(" ", end = " ")
    for j in range(n-i): #stars
        print("*", end = " ")
    print()

# Pyramid Pattern
#1 decreasing spaces
#2 increasing star
#3 increasing star
print("Pyramid Pattern")
n = 5
for i in range(n): #row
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
print("Inverted Pyramid Pattern")
n = 5
for i in range(5): #row
    for j in range(i+1): #stars
        print(" ", end = " " )
    for j in range(i+1,n):
        print("*", end =  " ")
    for j in range(n-i):
        print("*", end = " ")
    print()