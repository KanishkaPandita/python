def square(x):
    print(x**2)
print((lambda x : x**2) (5))

X = lambda a,b,c : a+b+c
print(X(5,6,2))