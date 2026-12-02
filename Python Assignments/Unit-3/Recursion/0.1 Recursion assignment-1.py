# Question-1
# def show(n):
#     if n == 0:
#         print("Stop")
#         return

#     print(n)
#     show(n - 1)
#     print(n)

# show(2) # 2 1 stop 1 2

# Question-2
# def total(n):
#     if n == 0:
#         return 0

#     return n + total(n - 1)
# print(total(5)) #15

# Question-3
# def count(n):
#     if n == 0:
#         return
#     # print(n)
#     count(n - 1)
# print(count(2))

# Question-4
# def answer(n):
#     if n == 0:
#         return 0

#     return (n + answer(n - 1))

# print(answer(3)) # 6

# Question-5
# def countdown(n):
#     if n==0:
#         print("Done !")
#         return
#     print(n)
#     countdown(n-1)
# countdown(3)

# Question-6
# def count_up(n):
#     if n==5:
#         return
#     print(n)
#     count_up(n+1)
# count_up(1)

# Question-7

# def sum_to(n):
#     if n==0:
#         return 0
#     return n + sum_to(n-1)
#     sum_to(n-1)
# print(sum_to(5))
# print(sum_to(0))

# Question-8

# def product_to(n):
#     if n==0:
#         return 1
#     return n*product_to(n-1)
#     product_to(n-1)
# print(product_to(4))
# print(product_to(0))

# Question-9

# def digit_sum(n):
#     if n == 0:
#         return 0
#     return n % 10 + digit_sum(n//10)
# print(digit_sum(583))  # 16
# print(digit_sum(7))    # 7
# print(digit_sum(0))    # 0

# Question-10
# def power(base, exponent):
#     return base**exponent
# print(power(2, 5))  # 32
# print(power(9, 0))  # 1
# print(power(3, 1))  # 3

# Question-11
def count_digits(n):
    count=0
    if n<0:
        digit = n%10
        count+=1
        print(count)
    count_digits(n//10)
count_digits(5846)
    
    