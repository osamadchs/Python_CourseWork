import sys
a = input("Enter you age: ")
# if statement no: 1
if not a.isdigit():
   print("it's not a number")
   sys.exit()
a = int(a)
if(a%2==0):
    print("a is even") # independent if
# if statement no: 2
if(a>=18):
    print("You are above the age of consent")
    print("You are eligible")
elif(a<0): 
    print("You are entering an invalid age")
# seprate
elif(a==28):
    print("You are too old for this position") # two same operators (==) cannot work in same program
else:
    print("You are below the age of consent")

# statement no: 3
print("end of program")









