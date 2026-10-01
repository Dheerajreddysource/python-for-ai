import json
def square(number):
    return number*number

def cube(n):
    return n*n*n


student={
    "name":"Dheeraj",
    "age":20,
    "skills":["python","cpp","java"]
}


dump=json.dumps(student)
print(dump)
print(type(student))
print(type(dump))   
original=json.loads(dump)
print(original)
print(type(dump))
print(type(original))
with open("notes.json","w")as file:
    json.dump(student,file)
with open("notes.json","r")as file:
    x=json.load(file)
print(x)
print(type(x))    


