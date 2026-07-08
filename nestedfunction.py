def outer():
    print("it is outer")
    def inner():
        print("this is inner")
    inner()
outer()

z = 99
def fun(y):
    global z
    z = 20
    result = fun(z)
    print(result)
fun(z)
print(z)

def New(num):
    def actual(x):
        return x**num
    return actual
f = New(2)
g = New(3)
print(f)
print(g)
print(f(3))
print(g(3))

f = New(2)
num = 2
def actual(x):
    return x**2
    return actual

#without closure
def power(x,num):
    return x**num
print(power(2,2))


#with closure
def New(num):
    def actual(x):
        return x**num
    return actual
square = New(2)
Cube = New(3)
print(square(16))
print(Cube(16))
f = New(5)
