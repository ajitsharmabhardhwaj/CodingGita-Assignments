# Question-1

# student_details = ["Aarav", 18, "B.Tech", 1]
# print(type(student_details))
# count=0
# for i in range(0,len(student_details)):
#     count+=1
# print(count)

# Question-2
# languages = ["Python", "Java", "C", "C++", "JavaScript", "PHP"]
# print("First Element: ",languages[0])
# print("Third element: ",languages[2])
# print("Last element: ",languages[-1])
# print("second element: ",languages[-2])
# print(languages[-4])

# Question-3
# cities = ["Delhi", "Mumbai", "Pune", "Jaipur", "Surat", "Kolkata"]
# cities[1]="Ahmedabad"
# cities[-1]="Chennai"
# print(cities)

# Question-4
# numbers = [10, 20, 30, 40, 50, 60, 70, 80]
# print("First Four: ",numbers[0:4])
# print("Index 2 to 5: ",numbers[2:6])
# print("First Four: ",numbers[5:8])
# print("Alternate :",numbers[0:9:2])
# print("Reversed :",numbers[::-1])

# Question-5
# numbers = [8, 12, 16, 20, 24]

# for i in range(0,len(numbers)):
#     print("Index",i,numbers[i])

# i=0
# while i<len(numbers):
#     print("index",i,numbers[i])
#     i+=1

# Question-6
# marks = [78, 85, 92, 66, 89]
# count = 0
# for i in range(0,len(marks)):
#     count+=marks[i]
# avg = count//5
# print(count,avg)

# Question-7
# digits = [1, 2, 3, 4, 5, 6]
# string = ""
# for i in range(len(digits)-1,-1,-1):
#     string+=str(digits[i])
# # print(digits[::-1])
# print(string)

# Question-8
# numbers = [1, 2, 3, 4, 5, 6, 7, 8]
# string = ""
# for i in range(len(numbers)-1,-1,-2):
#     string+=str(numbers[i])
# print(string)

# Question-9
# numbers = [10, -4, 0, 8, -2, 0, 5]
# positive = 0
# negitive = 0
# zero = 0
# for i in range(0,len(numbers)):
#     if numbers[i]>0:
#         positive+=1
#     elif numbers[i]<0:
#         negitive+=1
#     else:
#         zero+=1
# print("Positive:", positive)
# print("Negitive:",negitive)
# print("Zero:", zero)

# Question-10
# numbers = [3, 8, 1, 6, 9, 4]
# even = []
# odd = []
# for i in range(0,len(numbers)):
#     if numbers[i]%2==0:
#         even.append(numbers[i])
#     else:
#         odd.append(numbers[i])
# print(even)
# print(odd)

# Question-11
# numbers = [14, 5, 29, -3, 18, 10]
# largest = numbers[0]
# smallest = numbers[0]
# for i in numbers:
#     if i > largest:
#         largest = i
#     if i < smallest:
#         smallest = i
# print("Largest: ",largest)
# print("Smallest; ",smallest)

# Question-12
# first = [1, 2, 3, 2, 1]
# second = [1, 2, 2, 3]
# print("First list is a palindrome:",first[::-1]==first[::1])
# print("second list is a palindrome:",second[::-1]==second[::1])

# Question-13
# first = [10, 20, 30, 40]
# second = [10, 20, 30, 40]
# third = [10, 20, 40, 30]

# print(first == second)
# print(second == third)
# print(first == third)

# Question-14
