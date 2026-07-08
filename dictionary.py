dict = {
"name" : "ravi",
"cgpa" : "8.2",
"marks" : 88
}
print(dict)
dict["name"] = "raj"
print(dict["name"])
dict["cgpa"] = "9.8"
print(dict["cgpa"])
print(dict["marks"])
print(dict)

# print(dict[0])

null_dict = {}
print(null_dict)

null_dict["name"] = "yasin"
print(null_dict)


student = {
    "name" : "Avleen",
    "age" : 20,
    "score" : {
        "c" : 98,
        "Cyber" : 56
    }
}
# print(student)

# print(student["score"]["c"])

print(list(student.keys()))

print(list(student.values()))
print(list(student.items()))
pairs = list(student.items())

#print(pairs[0])
#print(pairs[2][1])

[('name', 'Avleen'), ('age', 20), ('score', {'c': 98, 'Cyber': 56})]

jatin = list(pairs[2][1].items())
print(jatin)
#print(jatin[0])
#print(jatin[1])
print(student.get("name"))
print(student["name"])
#print(student.get("name2"))
#print(student)
#print(student["name2"])
#print(student)


student.update({"city" : "Jammu"})
print(student)