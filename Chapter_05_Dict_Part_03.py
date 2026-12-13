Challenge 2
car = {"brand": "Toyota",
       "model": "Corolla",
       "year": 2020,
       "color": "red"
}
car.pop("color")
car.update({"price": 15000})
print(car)
Challenge 3
person = {
    "name": "Alex",
    "age": 30
}
person.setdefault("country", "Germany")
person.pop("age")
person.setdefault("age", 35)
print(person)
Challenge 4
book = {
    "title": "Python Basics",
    "author": "John Smith",
    "pages": 250
}
print(book.keys())
print(book.values())
print(book.items())

Challenge 5
scores = {
    "math": 80,
    "english": 75,
    "science": 90
}
print(scores.get("math"))
print(scores.get("history"))
Challenge 6
user = {
    "username": "alex123",
    "email": "alex@example.com",
    "password": "abc123"
}
user.pop("password")
user.update({"country": "Germany", "email": "alex@gmail.com"})
print(user)
Challenge 7
shopping = {
    "apples": 5,
    "bananas": 3,
    "milk": 2
}
shopping.update({"apples": 10, "bread": 1})
shopping.pop("milk")
print(shopping)
challenge 8
student = {
    "name": "Tom",
    "age": 21
}
student.setdefault("grade", "A")
student.get("name")
student.get("grade")
print(student)
Challenge 9
employee = {
    "name": "Lisa",
    "age": 28,
    "job": "Designer",
    "city": "Munich"
}
employee.update({"age": 29, "job": "Developer", "country": "Germany"})
employee.pop("city")
print(employee)
Challenge 10
