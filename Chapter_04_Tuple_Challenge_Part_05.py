  #Challenge 1
 student = ("John", 21, "Python", "Germany")
 print(student[0])
 print(student[1])
 print(student[3])  #Is there any more smart way for challenge 1?


  #Challenge 2
 numbers = (10, 20, 30, 40, 50)
 print(numbers[0])
 print(numbers[4])
 print(numbers[0:3])
 print(numbers[-2:])
  
  #Challenge 3
 numbers = (1, 2, 2, 3, 4, 2, 5)
 print(numbers.count(2))
 print(numbers.index(4))
 
 
 #Challenge 4
 numbers = (10, 20, 30)

 numbers[1] = 50

 print(numbers)  

 #Challenge 5
 person = ("Alex", 25, "Developer")
 name, age, job = person
 print(name)
 print(age)
 print(job)
 
 #Challenge 6
 a = 100
 b = 200
 a, b = b, a
 print(a)
 print(b)
  
  
  #Challenge 7
 a =(10)     #integer
 a = (10,)     #tuple
 
 
 #Challenge 8
 person = ("John", 25, "Developer")
 name, age, job = person
 print(name)
 print(age)
 print(job)
 name, age = person   #cannot print, because there are more values to unpack
 print(name)
 print(age)