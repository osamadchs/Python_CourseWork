student = ("John", 25, "Developer")
print(student, type(student))
print(student[1])
print(student[-1])
print(student[0:3])


student[0] = 100
print(student)
print(student.index(67))
print(student.count("john"))


name, age, job = student      #Tuple unpacking
print(name)
print(age)
print(job)


 #Swapping Variable
a = 10
b = 20
a, b = b, a
print(a, b)
