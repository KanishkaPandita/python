#Write a recursive function to calculate sum of first n natural numbers:
def sum(n):
    if(n==0):
        return 0
    else:
        return n + sum(n-1)
print(sum(5))

#Write a function to calculate sum of first n natural number using normal function:
def sum(n):
    return n*(n+1)//2
print(sum(5))
          
#Write a function to calculate sum of first n natural number using lambda function:
sum_n = (lambda n : n*(n+1)//2)
print(sum_n(5))
