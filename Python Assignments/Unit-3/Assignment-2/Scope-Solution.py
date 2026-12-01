# Question-1
# number = 100

# def show_number():
#     number = 50
#     print("Inside:", number)

# show_number() 50
# print("Outside:", number) 100

# Question-2
# def show_number():
#     number = 5
#     number = number + 1
#     print(number)

# show_number() # 6
# show_number() # 6

# Question-3
# college = "ABC College"

# def display():
#     print("Welcome to", college)

# display() # Welcome to ABC Collage
# print(college) # ABC Collage

# Question-4
# x = 10

# def demo():
#     print(x)
#     x = 20

# demo() # Error

# Question-5
# x = 10

# def demo():
#     print(x)
#     local_x = 20
#     print(local_x)

# demo() # 10 , 20
# print(x)# 10

# Question-6
# score = 15

# def update_score():
#     global score
#     score = score + 5
#     print("Inside:", score)

# update_score() # Inside 20
# print("Outside:", score) # 20

# Question-7
# def first():
#     value = 10
#     print(value)

# def second():
#     value = 25
#     print(value)

# first()# 10
# second()# 25
# first()#10

# Question-8
# if True:
#     message = "Python is easy"

# print(message) # Python is easy

# Question-9
# for number in range(4):
#     pass

# print(number) # 3

# Question-10
# number = 100

# for number in range(2, 5):
#     pass

# print(number) #4

# Question-11
# for count in range(0):
#     pass

# print(count) # error

# Question-12
# count = 1

# while count <= 4:
#     last_value = count * 2
#     count += 1

# print(last_value) # 8

# Question-13
# count = 5

# while count < 5:
#     result = count * 10

# print(result) # error

# Question-14
# def calculate():
#     for number in range(3):
#         pass

#     print(number)

# calculate() # 2

# Question-15
# def calculate():
#     result = 25
#     print(result)

# calculate()# 25
# print(result)# error 

# Question-16
# def outer():
#     number = 40

#     def inner():
#         print(number)

#     inner()

# outer()# 40

# Question-17
# value = 100

# def outer():
#     value = 50

#     def inner():
#         value = 20
#         print("Inner:", value)

#     inner()
#     print("Outer:", value)

# outer()
# print("Global:", value)

# Question-18
# def outer():
#     count = 5

#     def inner():
#         nonlocal count
#         count = count + 3
#         print("Inner:", count)

#     inner()#8
#     print("Outer:", count)

# outer()#8

# Question-19

# def greet_student():
#     student_name = "Rahul"
#     print("Welcome to python", student_name)
# greet_student()
# greet_student()

# Question-20
# def calculate(a,b):
#     sum = a+b
#     print(sum)
# def substration(a,b):
#     substraction = a-b
#     print(substraction)
# def multiplication(a,b):
#     multiplication=a*b
#     print(multiplication)
# def division(a,b):
#     division=a//b
#     print(division)
# calculate(10,5)
# substration(10,5)
# multiplication(10,5)
# division(10,5)

# Question-21
# def display_result(name,marks1,marks2,marks3):
#     total_marks = marks1+marks2+marks3
#     percentage = (total_marks/300)*100
#     print(name,total_marks,percentage)
# display_result("Lakshya",50,40,30)
# display_result("Harsh",90,25,30)
# display_result("Antim",80,90,100)

# Question-22
# visitor_count = 0
# def record_visit():
#     visitor_count<=5
#     global visitor_count
#     visitor_count+=1
#     print(visitor_count)
# record_visit()
# record_visit()
# record_visit()
# record_visit()
# record_visit()
# record_visit()
# total=visitor_count

# Question-23

