# Challenge 1
# python = {"John", "Sarah", "Alex", "Mike", "Tom"}
# java = {"Alex", "Mike", "David", "Emma"}
# print(python & java)
# print(python - java)
# print(java - python)
# print(java | python)
# print(java.symmetric_difference(python))
# Challenge 2
# shop_a = {"milk", "bread", "eggs", "cheese", "coffee"}
# shop_b = {"bread", "eggs", "coffee", "tea", "juice"}
# print(shop_a & shop_b)
# print(shop_a - shop_b)
# print(shop_b - shop_a)
# print(shop_a.symmetric_difference(shop_b))
# Challenge 3
# completed = {"Python", "SQL", "Git", "HTML"}
# required = {"Python", "SQL", "Git", "Docker"}
# print(required.issubset(completed))
# print(required - completed)
# print(completed - required)
# #Challenge 4
# football = {"John", "Sarah", "Alex", "Mike", "Tom"}
# basketball = {"Alex", "Mike", "David", "Emma"}
# tennis = {"Sarah", "Alex", "David", "Tom"}
# print(football & basketball)
# print(football & tennis)
# print(football & basketball & tennis)
# print(football - basketball - tennis)
# Challenge 5
# a = {1, 2, 3, 4}
# b = {3, 4, 5, 6}
# c = {4, 5, 6, 7}
# print(a & b) {3, 4}
# print(b & c) {4, 5, 6}
# print(a | b) {1, 2, 3, 4, 5, 6}
# print(a - b) {1, 2}
# print(b - a) {5, 6}
# print(a ^ b) 1, 2, 5, 6}
# # Challenge 6
# students = {"John", "Sarah", "Alex"}

# if students.issubset({"John", "Sarah", "Alex", "Mike"}):
#     print("All students are registered")
# else:
#     print("Some students are missing")
# * technically logical doesn't make sense, what about Mike, is he not part of class?
# Challenge 7
morning = {"John", "Sarah", "Alex", "Mike", "Tom"}
afternoon = {"Alex", "Mike", "David", "Emma", "Tom"}
evening = {"Sarah", "Alex", "David", "Tom", "Lisa"}
# print(morning & afternoon & evening) #1
all_three = morning & evening & afternoon
two_or_more = (morning & afternoon) | (afternoon & evening) | (evening & morning)
exactly_two = two_or_more - all_three
print(exactly_two) # 2
only_morning = morning - afternoon - evening
only_afternoon = afternoon - evening - morning
only_evening = evening - morning - afternoon
only_one = only_morning | only_afternoon | only_evening
print(only_one) # 3
print(morning - (morning & afternoon)) # 4
print(morning | afternoon | evening) # 5




