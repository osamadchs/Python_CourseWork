a = input("Enter your name: ")
b = input("Enter the Date: ")
print(f"Letter = '''\n\tDear {a},\n\tYou are selected!\n\t{b}\n\t'''")






letter = '''Dear <|Name|>,
You are selected!
<|Date|> '''

print(letter.replace("<|Name|>", "Harry").replace("<|Date|>", "6/6/2020"))

