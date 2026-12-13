# def temperature():
#     Celsius = int(input("Enter your number: "))
#     Fahrenheit = (Celsius * (9 / 5)) + 32
#     print(Fahrenheit)
# temperature()


def temperature():
    Celsius = int(input("Enter Temperature: "))
    Fahrenheit = (Celsius * (9 / 5)) + 32
    return Fahrenheit
answer = temperature()
print(answer)