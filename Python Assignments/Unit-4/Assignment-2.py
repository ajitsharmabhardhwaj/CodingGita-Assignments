# Question-1
# text = "python"

# print("p" in text)
# print("P" in text)
# print("tho" in text)
# print("java" in text)

# Question-2
# numbers = [10, 20, 30, 40, 50]

# print(10 in numbers) # True
# print(25 in numbers) # False
# print(50 in numbers)# True
# print(10 not in numbers)#False

# Question-3
# a = "Good"
# b = "Morning"

# print(a + b) # GoodMoring
# print(a + " " + b) # Good Moring

# Question-4
# first = [1, 2]
# second = [3, 4]

# result = first + second

# print(result) # [1,2,3,4]
# print(first)
# print(second)

# Question-5
# numbers = []

# numbers.append(10)
# numbers.append(20)
# numbers.append(30)

# print(numbers)#[10,20,30]
# print(len(numbers))#3

# Question-6
# details = []

# details.append("Aarav")
# details.append(18)
# details.append(True)
# details.append(75.5)

# print(details)
# print(type(details[1])) # int
# print(type(details[2])) # bool

# Question-7
# a = 10
# b = a

# b += 1

# print(a)#10
# print(b)#11

# Question-8
# first = [1, 2, 3]
# second = first

# second += [4]

# print(first)# [1,2,3,4]
# print(second)# [1,2,3,4]
# print(first is second)# True

# # Question-9
# first = [5, 10, 15]
# second = first

# second.append(20)

# print(first)# [5,10,15,20]
# print(second)# [5,10,15,20]
# print(id(first) == id(second)) # True

# Question-10
# first = [1, 2, 3]
# second = first.copy()

# second.append(4)

# print(first)# [1,2,3]
# print(second)# [1,2,3,4]
# print(first is second)#False
# print(first == second)#False

# Question-11
# first = ["red", "green", "blue"]
# second = first.copy()

# print(first == second)# True
# print(first is second)# False
# print(id(first) == id(second))#False

# Question-12
# numbers = [10, 30, 40]

# numbers.insert(1, 20)
# numbers.insert(0, 5)

# print(numbers)#[5,10,20,30,40]

# Question-13
# numbers = [0, 1]

# numbers.insert(5, 2)

# print(numbers)#[0, 1, 2]
# print(numbers[2])# 2

# Question-14
# first = [1, 2]
# second = [3, 4]

# first.extend(second)

# print(first)#[1,2,3,4]
# print(second)#[3,4]

# Question-15
# numbers = []

# numbers.extend([1, 2])
# numbers.extend([[3, 4]])

# print(numbers)# [1,2,[3,4]]
# print(len(numbers))#3
# print(numbers[2])#[3,4]

# Question-16
# numbers = [10, 20, 30, 40]

# removed = numbers.pop()

# print(numbers)#[10,20,30]
# print(removed)#40

# Question-17
# numbers = [10, 20, 30, 40, 50]

# removed = numbers.pop(1)

# print(numbers)#[10,30,40,50]
# print(removed)#20

# Question-18
# numbers = [1, 2, 2, 3, 2, 4]

# numbers.remove(2)

# print(numbers)#[1,2,3,2,4]
# print(numbers.count(2))#2

# Question-19
# numbers = [10, 20, 30, 40, 50]

# del numbers[1]

# print(numbers)#[10,30,40,50]

# Question-20
# numbers = [10, 20, 30, 40, 50, 60]

# del numbers[1:4]

# print(numbers)#[10,50,60]

# Question-26
# word = input("Enter a word: ")
# char = input("Enter a chr: ")
# print(char in word)

# Question-27
# numbers = [12, 25, 38, 45, 50, 63]

# num = int(input("Enter number: "))

# print(num in numbers)

# Question-28

# first = input("Enter 1st name :")
# second = input("Enter 2nd name :")
# print(first+" "+second)

# Question-29
# first = [10, 20, 30]
# second = [40, 50, 60]
# print(first)
# print(second)
# print(first+second)

# Question-30
# num = []
# run = int(input("Enter how many time rum? :"))
# for i in range(1,run+1):
#     number = int(input("Enter number :"))
#     num.append(number)

# print(num)

# Question-31
# name = []
# run = int(input("Enter how many time ? :"))
# for i in range(1,run+1):
#     nam = input("Enter name :")
#     name.append(nam)
# print(name)

# Question-32
# num = []
# run = int(input("How many time? :"))
# for i in range(0,run):
#     number = int(input("Enter number:"))
#     num.append(number)
# print(num)

# Question-33
# first = [10, 20, 30]
# second = first
# second.append(40)

# print(first)
# print(second)
# print(first is second)

# Question-34
# original = [2, 4, 6, 8]
# copy_list = original.copy()
# copy_list.append(10)
# print(original)
# print(copy_list)
# print(original is copy_list)

# Question-36
# numbers = [10, 20, 40, 50]
# numbers.insert(2,30)
# print(numbers)

# Question-37
# names = ["Riya", "Aman", "Karan"]
# names.insert(0,"Neha")
# print(names)

# Question-38
# morning_batch = ["Aarav", "Riya", "Kabir"]
# evening_batch = ["Meera", "Dev"]

# morning_batch.extend(evening_batch)
# print(morning_batch)
# print(evening_batch)

# Question-40
# numbers = [10, 20, 30, 40, 50]
# remove = numbers.pop()
# print(remove)
# print(numbers)

# Question-41
# numbers = [5, 10, 15, 20, 25, 30]
# remove = numbers.pop(2)
# print(remove)
# print(numbers)

# Question-42
# numbers = [10, 20, 30, 20, 40, 20]
# numbers.remove(20)
# print(numbers)

# Question-43
