student = {
    "name" : "aman",
    "age" : 20,
    "class" : "first"
}
def student_info(student):
    print(student["name"])
    print(student["age"])
    print(student["class"])
student_info(student)

def get_user():
    return {
        "name": "Rahul",
        "age": 20
    }
print(get_user())

def create_user(user):
    print(user)
create_user({
        "name": "Rahul",
        "age": 20
})

def create_students(students):
    for student in students:
        print(student)
create_students([
    "Rahul",
    "Ankit",
    "Aman"
])

def get_numbers():
    return [10,20,30,40]
print(get_numbers())

def get_student():
    return {
        "id":1,
        "name":"Rahul"
    }
print(get_student())

#print VS return:
def add(a,b):
    print(a+b)  #only displays
    return a+b  #returns the value back
x = add(2,3)
print(x)