#WAP to calculate a number missing in a list.
list = [1,2,3,5,6]
n = 6
total = n*(n+1)//2
sum_list = sum(list)
missing = total - sum_list
print(missing)




list = [1,2,3,4,5,7]
n = max(list)
expected_sum = n * (n + 1) // 2
actual_sum = sum(list)
missing_number = expected_sum - actual_sum
print(missing_number)