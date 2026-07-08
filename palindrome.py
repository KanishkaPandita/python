#WAP if a list contains palindrome of elements.
n = input("Enter elements of a list:")
list = n.split(",")

reverse_list = list.copy()
reverse_list.reverse()

if list == reverse_list:
    print("The list is a palindrome.")
else:
    print("The list is not a palindrome.")