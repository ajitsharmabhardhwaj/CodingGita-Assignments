# Question-1
# def show_details(name, age):
#     print("Name:", name)
#     print("Age:", age)


# show_details("Riya", 19)
# Name: Riya
# Age: 19
# show_details("Aman", 20)

# Question-2
# def calculate_sum(a, b):
#     return a + b


# answer = calculate_sum(12, 8) 
# print("Answer:", answer) # Answer: 20
# print(calculate_sum(5, 7)) # 12

# Question-3
# def multiply(a, b):
#     result = a * b
#     return result


# multiply(4, 5)
# print("Function completed") # Function completed

# Question-4
# def square(number):
#     return number * number


# result = square(5)
# final_result = result + 10

# print(result) # 25 
# print(final_result) # 35

# Question-5
# def calculate(number):
#     return number + 5, number * 2


# first, second = calculate(10)

# print(first) # 15
# print(second)# 20
# print(first + second)# 35

# Question-6
# def get_price(price, quantity):
#     return price * quantity


# bill_1 = get_price(50, 3)
# bill_2 = get_price(20, 4)

# print("Bill 1:", bill_1) # 150
# print("Bill 2:", bill_2) # 80
# print("Total:", bill_1 + bill_2) # 230

# Question-7
# def add(a, b):
#     return a + b


# def double(number):
#     return number * 2


# answer = double(add(5, 3))
# print(answer) # 16

# Question-8
# def rectangle(length, breadth):
#     area = length * breadth
#     perimeter = 2 * (length + breadth)
#     return area, perimeter


# a, p = rectangle(6, 4)

# print("Area:", a)#24
# print("Perimeter:", p)#20

# Question-9
# def get_discount(price):
#     return price * 10 / 100


# discount = get_discount(500)
# final_price = 500 - discount

# print("Discount:", discount)#50
# print("Final price:", final_price) #450
# print("Double discount:", discount * 2)#100

# Question-10
# def first_function(number):
#     print(number * 2)


# def second_function(number):
#     return number * 2


# result_1 = first_function(6)
# result_2 = second_function(6)

# print("First result:", result_1) #None
# print("Second result:", result_2)#12

# Question-11
# def greet(name, message="Welcome"):
#     print(message, name)


# greet("Rohan") # Welcome Rohan
# greet("Meera", "Good Morning")#Good Morning Meera

# Question-12
# def calculate_bill(units, rate=5):
#     return units * rate


# print(calculate_bill(10)) # 50
# print(calculate_bill(10, 8))# 80
# print(calculate_bill(5))# 25

# Question-13
# def calculate_salary(basic, bonus=1000, deduction=500):
#     return basic + bonus - deduction


# print(calculate_salary(20000)) #20500
# print(calculate_salary(20000, 3000)) # 22500
# print(calculate_salary(20000, 3000, 1000))# 22000

# Question-14
# def calculate_total(price, quantity=2):
#     total = price * quantity
#     return total


# amount = calculate_total(150)
# print(amount) # 300

# amount = calculate_total(150, 4)
# print(amount) # 600

# Question-15
# def make_message(name, course="Python", institute="ABC College"):
#     return name + " is learning " + course + " at " + institute


# print(make_message("Asha")) # Asha is learning Python course at ABC Collage
# print(make_message("Kabir", "Java")) # Kabir is learning Java course at ABC Collage
# print(make_message("Neha", "C++", "XYZ Institute")) # Neha is learning C++ course at XYZ Institute

# Question-16
# def student(name, age, course):
#     print(name) # Arjun
#     print(age) # 18
#     print(course) # B.Tech


# student(age=18, course="B.Tech", name="Arjun")

# Question-17
# def calculate(a, b, c):
#     return a + b * c


# print(calculate(c=4, a=2, b=3)) # 14
# print(calculate(b=5, c=2, a=10)) # 20

# Question-18
# def calculate_amount(price, quantity, discount):
#     total = price * quantity
#     return total - discount


# amount = calculate_amount(discount=50, quantity=3, price=200)
# print("Payable amount:", amount) # 550

# Question-19
# def order(item, quantity=1, price=100):
#     return quantity * price


# print(order("Pen")) # 100
# print(order("Notebook", 3))# 300
# print(order("Bag", 2, 500))# 1000

# Question-20
# def introduce(name, age, city):
#     print(name, "is", age, "years old and lives in", city)


# introduce("Rahul", city="Ahmedabad", age=19) # Rahul is 19 years old and lives in Ahmedabad

# Question-21
# def calculate_sum(a, b):
#     return a + b

# num_2 = int(input("Enter second number: "))
# num_1 = int(input("Enter first number: "))

# result = calculate_sum(num_1, num_2)
# print("Sum:", result)

# Question-22
# def calculate_total(price, quantity):
#     return price * quantity

# total = calculate_total(50,4)
# print("Total:", total)

# Question-23
# def calculate_square(number):
#     print(number * number)
# calculate_square(6)

# Question-24
# def calculate_price(price,quantity=1):
#     return price * quantity

# print(calculate_price(100))
# print(calculate_price(100, 3))

# Question-25
# def calculate_total(price, quantity):
#     return price * quantity

# result = calculate_total(price=80, quantity=5)
# print("Total:", result)

# Question-26
# def display_student(name, age, course):
#     print("Name:", name)
#     print("Age:", age)
#     print("Course:", course)

# display_student(name="Riya",age = 19, course="B.Tech")

# Question-27

# def calculate_bill(amount, tax=5):
#     tax_amount = amount * tax / 100
#     return amount + tax_amount

# print("Bill:", calculate_bill(1000))

# Question-28
# def calculate_final_price(price, discount):
#     discount_amount = price * discount / 100
#     return price - discount_amount

# price = 1000
# discount = 10

# result = calculate_final_price( price,discount)
# print("Final price:", result)

# Question-29
# def calculate_delivery(amount, delivery_charge=40):
#     return amount + delivery_charge

# total = calculate_delivery(amount=500,delivery_charge=60)
# print("Final amount:", total)

# Question-30
# def calculate_marks(mark_1, mark_2, mark_3):
#     total = mark_1 + mark_2 + mark_3
#     average = total / 3
    
#     return total, average

# total, average = calculate_marks(70, 80, 90)

# print("Total:", total)
# print("Average:", average)

# Question-31
# def calculate_bill(price, quantity):
#     total_bill = price * quantity
#     return total_bill

# print(calculate_bill(50,3))
# print(calculate_bill(120,2))
# print(calculate_bill(75,4))

# Question-32
# def convert_time(total_minutes):
#     hours = total_minutes//60
#     minutes = total_minutes%60
#     return hours, minutes
# print(convert_time(135))
# print(convert_time(60))
# print(convert_time(245))

# Question-33
# def calculate_marks(mark_1, mark_2, mark_3):
#     total = mark_1 + mark_2 + mark_3
#     average = total//3
#     print("Total Marks: ", total)
#     print("Average Marks: ",average)
# calculate_marks(70,80,90)
# calculate_marks(45,55,65)
# calculate_marks(100,80,90)

# Question-34
# def calculate_final_price(price, discount):
#     discount_amount = price * discount / 100
#     final_price = price - discount_amount
#     return discount_amount, final_price

# print(calculate_final_price(1000,10))
# print(calculate_final_price(2500,20))
# print(calculate_final_price(800,5))

# Question-35
# def calculate_ticket_price(number_of_tickets, price_per_ticket=200):
#     total = number_of_tickets*price_per_ticket
#     return total
# print(calculate_ticket_price(2))
# print(calculate_ticket_price(4))
# print(calculate_ticket_price(3, 250))
# print(calculate_ticket_price(5, 150))

# Question-36
# def calculate_salary(basic_salary, bonus=1500, deduction=500):
#     final_salary = basic_salary+bonus-deduction
#     return(final_salary)
# print(calculate_salary(20000))
# print(calculate_salary(25000,3000,))
# print(calculate_salary(30000,4000,1000))

# Question-37
# def display_profile(name, age, city, course):
#     print("--------- STUDENT PROFILE ---------")
#     print("Name   :",name)
#     print("Age    :",age)
#     print("City   :",city)
#     print("Course :",course)
#     print("-----------------------------------")
# display_profile("Riya",18,"Ahmedabad","B.Tech")
# display_profile("Aman",20,"Surat","BCA")
# display_profile("Neha",19,"Vadodara","B.Sc")

# Questio-38
# def recharge_details(customer_name, amount, validity=28, data_per_day=1.5):
#     print("Customer: ",customer_name)
#     print("Amount: ",amount)
#     print("Validity: ",validity)
#     print("Data per day: ",data_per_day)
# recharge_details("Rohan",299,)
# recharge_details("Priya",399,56)
# recharge_details("Aman",199,28,2)
# recharge_details("Neha",599,84,3)

# Question-39
def create_order(item_name, quantity, price_per_item=100, delivery_charge=40):
    