#ARGS
student = ["ram", "raju","arjun", "giya"]
def name(*student):
    print(student)
name(*student)
print(type(student))

#KWARGS
def tina(**kwargs):
    print(kwargs)
tina(a = 21,str = "tina")