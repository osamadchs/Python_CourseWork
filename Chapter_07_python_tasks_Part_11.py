# # Task 1
# for i in range(1, 11):
#     print(i)

# # Task 2
# for i in range(1, 21):
#     if i % 2 == 0:
#         print(i)

# # Taks 3
# user_number = int(input("Enter a number: "))

# for i in range(1, 11):
#     print(user_number, "x", i, "=", user_number * i)


                  

# Task 4
# numbers = [12, 3, 25, 7, 18, 4, 30]
# for number in numbers:
#     if number > 10:
#         print(number)

# Taks 5
# numbers = [5, 10, 15, 20]
# basic = 0
# for number in numbers:
#     basic += number
# print(basic)

# # Task 6
# numbers = [2, 7, 4, 9, 12, 15, 20, 3]
# count = 0
# for number in numbers:
#     if number % 2 == 0:
#         count += 1
# print(count)

# Task 7

# correct_password = "python123"
# for attempt in range(3):
#     user_password = input("Enter password: ")
#     if user_password == correct_password:
#         print("Correct password!")
#         break

#     else: 
#         print("Wrong password!")
# else:
#     print("Too many attempts.")

# Task 8
# secret = 7
# guess = int(input("Enter your guess: "))
# while guess != secret:
#     if guess > secret:
#         print("Too high!")
#     else:
#         print("Too low!")
#     guess = int(input("Enter your guess"))
# print("You got it!")

# other method for Task 8
# secret = 7
# while True:
#     guess = int(input("Enter your guess: "))
#     if guess > secret:
#         print("Too high!")
#     elif guess < secret:
#         print("Too low!")
#     else:
#         print("You got it")
#         break

# Task 9
# first_number = int(input("Enter first number: "))
# second_number = int(input("Enter second number: "))
# operation = input("Choose an operation(+, /, *, -): ")
# addition = first_number + second_number
# multipication = first_number * second_number
# division = first_number / second_number
# subtraction = first_number - second_number
# if operation == "+":
#     print(addition)
# elif operation == "-":
#     print(subtraction)
# elif operation == "/":
#     print(division)
# elif operation == "*":
#     print(multipication)
# else:
#     print("Invalid operation")




#Task 10
grades = [72, 85, 91, 64, 88, 55, 93]

# 1. Print every grade
for grade in grades:
    print(grade)

# 2. Calculate the average
total = 0

for grade in grades:
    total += grade

average = total / len(grades)
print("Average:", average)

# 3. Find the highest grade
highest = grades[0]

for grade in grades:
    if grade > highest:
        highest = grade

print("Highest:", highest)

# 4. Find the lowest grade
lowest = grades[0]

for grade in grades:
    if grade < lowest:
        lowest = grade

print("Lowest:", lowest)

# 5. Count grades that are 80 or higher
count = 0

for grade in grades:
    if grade >= 80:
        count += 1

print("Grades 80 or higher:", count)