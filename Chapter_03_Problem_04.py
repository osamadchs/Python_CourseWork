# replace the double spaces with single space
name = "Harry is  a  good  boy  and  "
print(name.replace("  ", " "))
#strings are immutable which means that you cannot change them
#by runnning functions on them, so when
print(name) #is run, it will print the original string, not the modified one. To modify the string, you need to assign the modified string to a new variable or overwrite the original variable.

