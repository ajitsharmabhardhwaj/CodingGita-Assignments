# Question-1

# def display_welcome():
#     print("="*40)
#     print("   Welcome to python Programming")
#     print("        lets learn Function!")
#     print("="*40)
# display_welcome() 
# display_welcome()
# for i in range(1,4):
#     display_welcome()

# Question-2
# def display_student_card(name, age, course):
#     print("-"*25)
#     print("        STUDENT CARD")
#     print("-"*25)
#     print("Name  :", name)
#     print("Age   :", age)
#     print("Course:", course)
#     print("-"*25)

# display_student_card("Rahul","18","B.Tech")
# display_student_card("Priya","19","BCA")
# display_student_card("Aman","20","B.Sec")

# Question-3
# def calculate_square(number):
#     print(number**2)
# def calculate_cube(num):
#     print(num**3)
# def calculate_double(no):
#     print(no*2)
# calculate_square(4)
# calculate_cube(4)
# calculate_double(4)

# Question-4
# def calculate_simple_interest(principal, rate, time):
#     SI=(principal*rate*time)//100
#     amount=principal+SI
#     print("Princpal: ",principal)
#     print("Rate: ",rate)
#     print("Time: ",time,"year")
#     print("Simple Interset: ", SI)
#     print("Amount: ", amount)
# calculate_simple_interest(5000,5,2)

# # Question-5
# def check_even_odd(number):
#     if number%2==0:
#         print(number," is even ")
#     else:
#         print(number," is odd ")
# check_even_odd(10)

# Question-6
# def fing_largest():
#   no_1=int(input("Enter num1: "))
#   no_2=int(input("Enter num2: "))
#   if no_1>no_2:
#     print("1st is greater",no_1)
#   else:
#     print("2st is greater",no_2)
# fing_largest()

# Question-7
# def celsius_to_fahrenheit(celsius):
#     F = (celsius * 9 / 5) + 32
#     print(F)
# def fahrenheit_to_celsius(fahrenheit):
#     C = (fahrenheit * 5 / 9) - 32
#     print(C)

# fahrenheit = celsius_to_fahrenheit(0)
# print(fahrenheit)

# celsius = fahrenheit_to_celsius(98.6)
# print(celsius)

# Question-9
# def calculate_result(mark_1, mark_2, mark_3, mark_4, mark_5):
#     total = mark_1 + mark_2 + mark_3 + mark_4 + mark_5
#     percentage = (total/500)*100
#     print ("TOtal Marks: ", total)
#     print("Percentage: ",percentage)

# calculate_result(10, 20, 30, 40,50)

# Question-9
# def rectangle_details(length, breadth):
#     area = length*breadth
#     perameter=2*(length+breadth)
#     print("Area: ", area)
#     print("Peramter: ", perameter)
# rectangle_details(10,5)

# Question-11
# def greet_user(name, message="Welcome to Python!"):
#     print("Hello",name,"!")
#     print(message)
# greet_user("Rahul", "Good Morning!")
# greet_user("Priya")
# greet_user("Aman", message="Keep Learning!")

# Question-12
# def calculate_electricity_bill(units, rate=7):
#     bill = units*rate
#     print(bill)
# bill_1 = calculate_electricity_bill(100)
# bill_2 = calculate_electricity_bill(100, 8)
# bill_3 = calculate_electricity_bill(rate=6, units=100)

# # Question-13
# def calculate_salary(basic_salary, bonus=2000, deduction=500):
#     final_salary = basic_salary + bonus - deduction
#     print(final_salary)
# calculate_salary(25000)
# calculate_salary(25000, 3000)
# calculate_salary(25000, 3000, 1000)
# calculate_salary(basic_salary=25000, deduction=800, bonus=4000)

# Question-14

def count_digits(num):
    total=0
    digit=num%10
    total+=digit
    num=num//10
    print(total)
count = count_digits(4826)
print("Total digits:", count)
