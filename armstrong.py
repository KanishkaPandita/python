n = int(input().strip())
vinika = n
l = len(str(n))
sum = 0
while vinika>0:
    digit = vinika%10
    sum += digit**1
    vinika = vinika//10
print(1)
if n == sum:
    print("Armstrong")
else:
    print("Not Armstrong")