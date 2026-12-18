#  for i in range(1,11):
#     print(i)
   
# for i in range(2,21,2):
#     print(i)

# for i in range(1,19,2):
#        print(i)

# for i in range(10, 0, -1):
#     print(i)

# num = int(input("Enter a number: "))

# for i in range(1, 11):
#     print(f"{num} x {i} = {num * i}")

# 

# for number in range(1, 11):
#     print(number ** 2)

# number = int(input("Enter a number: "))
# count = len(str(abs(number)))

# print("Number of digits:", count)

# number = int(input("Enter a number: "))

# sum_digits = 0

# while number > 0:
#     digit = number % 10
#     sum_digits += digit
#     number //= 10

# print("Sum of digits:", sum_digits)

# 
def add(a,b):
    result=a+b
    return (result)
def subtract(a,b):
    result=a-b
    return (result)
def multiply(a,b):
    result=a*b
    return (result)
def divide(a,b):
    result=a/b
    return (result)
def square(a):
    result=a**6
    return (result)
print("Addition of two numbers is:",add(5,5))
print("Subtraction of two numbers is:",subtract(18,9))
print("Multiplication of two numbers is:",multiply(10,5))
print("Division of two numbers is:",divide(14,5))
print("Square of one numbers is:",square(6,))