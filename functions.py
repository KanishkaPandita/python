#no argument no return
def add():
    a = int(input("enter num"))
    b = int(input("enter num"))
    c = a+b
    print(c)	
add()

#with argument no return
def add(a,b):
    c = a+b
    print(c)
add(5,6)

x = int(input())
y = int(input())
add(x,y)

#no arguemnt with return
def add():
    a = int(input())
    b = int(input())
    c = a+b
    return c
x = add()
print(x)

#with argument with return
def add(a,b):
    c = a+b
    return c

#--main--
x = int(input("num:"))
y = int(input("num2:"))
m = add(x,y)
print(m)


#default argument
def add(a,b,c=10):
    c = a+b+c
    print(c)
add(5,10)

def add(a,b,c=10):
    c = a+b+c
    print(c)
add(5,10,6)

#Local variables
a = 3
def add(a,b):
    c = a+b
    print(c)

#--main-- 
x = int(input("num"))

#Global Variables
a = 3
a = 5
def demo():
    a = 5
    print(a)
demo()
print(a)

#Global Variable
x = 10
def demo():
    x = 5
    print(x)
a = 5
print(a)
demo()
print(x)
