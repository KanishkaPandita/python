#Write a recursive function to print allthe elements in a list.
def print_list(list, index):
    if index == len(list):
        return
    print(list[index])
    print_list(list, index + 1)
print_list([1,2,3,4,5], 0)

