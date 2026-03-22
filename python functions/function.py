# def cal_sum(a,b):
#     return a + b
# sum = cal_sum(1,2)
# print(sum)

# def cal_avg(a,b,c):
#     sum = a + b + c
#     avg = sum/2
#     return avg
# print(cal_avg(1,2,3))

# def even_odd(nums):
#     if nums % 2 == 0:
#         return "Even"
#     else:
#         return "Odd"
# print(even_odd(81))



# def vowels(text):
#     words = "AEIOUaeiou"
#     count = 0
#     for char in text:
#         if char in words:
#             count += 1
#     return count
# print(vowels("Heloooo"))



# def reverse(text):
#     return text[::-1]
# print(reverse("helloo"))



# def greet(name = "Kabeer"):
#     print("hello", name)
# greet()
# greet(name="karan")


# def sum(n1,n2=9):
#     return n1 + n2
# print(sum(7))


# def mul(n1,n2):
#     return n1 * n2
# print(mul(2,3))
# print(mul(3,2)) 

# def calculator(a,b):
#     add = a + b
#     mul = a * b
#     div = a / b
#     sub = a - b
#     return add, mul, div, sub
# print(calculator(10,5))
    

# def greet(name = input("enter name: ")):
#     return "Hello " + name + "!!!!"
# print(greet())
# print(greet("karan"))


def cube(n):
    cube = lambda n : n ** 3
    return cube
print(cube(5))