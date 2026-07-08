#print n to 1 backwards
def show(n):
    if(n==0):
        return
    print(n)
    show(n-1)
    print("end")
show(5)

#factorial with the help of recursion:
def fact(n):
    if(n == 0 or n == 1):
        return 1
    else:
        return n*fact(n-1)
print(fact(5))
#Iteration
#layer 1 : 5*fact(4) = 5*24 = 120
#layer 2 : 4*fact(3) = 4*6 = 24
#layer 3 : 3*fact(2) = 3*2 = 6
#layer 4 : 2*fact(1) = 2*1 = 2