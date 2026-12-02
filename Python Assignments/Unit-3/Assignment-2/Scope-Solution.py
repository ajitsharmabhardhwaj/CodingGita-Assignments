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
# Question-22
# visitor_count = 0
# def record_visit():
#     global visitor_count
#     visitor_count += 1
#     print("Vissitor Count: ",visitor_count)

# record_visit()
# record_visit()
# record_visit()
# record_visit()
# record_visit()
# print("Total number of visitor:", visitor_count)

# Question-23
# total_amount = 0
# def add_item(price):
#     global total_amount
#     total_amount+=price
#     print("Total Amount",total_amount)

# add_item(100)
# add_item(100)
# add_item(100)
# add_item(100)

# print("Total",total_amount)

# Question-25

# def find_largest(num1,num2,num3):
#     if num1>num2 and num1>num3:
#         print("Greater num is ", num1)
#     elif num2>num1 and num2>num3:
#         print("Greater num is ", num2)
#     else:
#         print("Greater num is ", num3)

# find_largest(5,6,9)
# find_largest(15,6,9)
# find_largest(5,6,2)

# Question-26

# def calculate_salary(basic_salary):
#     Hra = basic_salary*(20//100)
#     travel = basic_salary//10
#     total = basic_salary+Hra+travel
#     print("Total salary",total)

# calculate_salary(50000)
# calculate_salary(65000)
# calculate_salary(85000)

# Question-27
# attempt_count = 0
# def record_attempt():
#     global attempt_count
#     attempt_count+=1
#     print("Total attempt:", attempt_count)
# record_attempt()
# record_attempt()
# record_attempt()
# record_attempt()
# print("total attempt",attempt_count)

# # Question-28
# def local_system():
#     user_name = "Antim"
#     password = "Antim@24012007"
#     def check_credentials(user_name,password):
        
#         if user_name == "Antim" and password == "Antim@24012007":
#             print("Login successful")
#         else:
#             print("Invalid username or password")
#         # print(check_credentials())

#     check_credentials("laskhya","12345")
#     check_credentials("ewcfe","cweww")
#     check_credentials("Antim","Antim@24012007")


# local_system()

# Question-29
# def bank_account():
#     balance = 2500
#     deposite = 2500
#     def show_balance():
#         # nonlocal balance
#         print(balance)
#     show_balance()
#     total = balance+deposite
#     print(total)
# bank_account()


# Question-31

# def analyze_student(name,marks1,marks2,marks3):
#     def calculate_total():
#         total = marks1+marks2+marks3
#         print("Total: ",total)
#         return total
#     calculate_total()
#     def calculate_average():
#         avg = (marks1+marks2+marks3)//3
#         print("Average",avg)
#         return avg
#     calculate_average()
#     def display_report():
#         print("Name: ",name)
#         print("Total: ",marks1+marks2+marks3)
#         print("Average: ",(marks1+marks2+marks3)//3)
#     display_report()
# analyze_student("lakshya",50,50,50,)

# Question-32
# def digital_wallet():
#     balance = 5000
#     def add_money(amount):
#         nonlocal balance
#         balance+=amount
#         print("Add amount: ",balance)
#     def spend_money(amount):
#         nonlocal balance
#         balance-=amount
#         print("Spend balace", balance)
#     def show_balance():
#         nonlocal balance
#         print(balance)
#     add_money(2000)
#     spend_money(3000)
#     add_money(1000)
#     spend_money(2000)
#     show_balance()
# digital_wallet()
