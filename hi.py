for i in range(2):
    for j in range(3):
        print("Hi")


list = ["20", 20,1]
list[0] = "10"
print(list)


list = [20, 20,1, 22, 33] 
print(list[1:4])

str = "arjun"
print(str[2:1:1])

list = [20, 20,1, 22, 33]
print(list[-3:-1])

list = [20, 20,1, 22, 33]
print(list[1:len(list)])   

list = [20, 20,1, 22, 33]
print(list[-3:-1])

list = [2,1,4,6]
list.append(8)
print(list.append(8))

list = [2,1,4,6]
list.sort()
print(list)

list = ["banana", "kiwi", "apple"]
list.sort()
print(list)

list = [2,1,4,6]
list.sort(reverse = True)
print(list)

list = [20,10,60,50]
list.reverse()
print(list)


list = [0,0,0, 20, 20]
list.insert(3,0)
print(list)


list = [0,0,0, 0, 20, 20]
list.remove(20)
print(list)


list = [0,0,0,0, 20]
list.pop(4)
print(list)

list = ["banana", True, 4, 55, "55", "666", 55]
list.append("apple")
print(list)

list = ["banana", True, 4, 55, "55", "666", 55]
list.insert(9, "Yasin")
print(list)

list = ["banana", True, 4, 55, "55", "666", 55]
list.remove("yasin")
print(list)

list = ["banana", True, 4, 55, "55", "666", 55]
list.pop(0)
print(list)

str = "MIETClass"
str = str.replace("MIET", "Miet")

print(str.replace("MIET", "Miet"))