#if, else elde
a = int(input("Enter your age: "))
if(a>=18):
    print("You are above the age of consent")
    print("You are eligible")

elif(a<0): 
    print("You are entering an invalid age")

elif(a==0):
    print("You are too old for this position")

else:
    print("You are below the age of consent")

    # Challenge 
age = int(input("Enter your age: "))
if(age>=18):
    print("yes you are eligible")

else:
    print("you are under age")


