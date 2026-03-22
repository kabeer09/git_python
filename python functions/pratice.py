# def fact_cal(n):
#     fact = 1
#     for i in range(1, n+1):
#         fact *= i
#     print(fact)
# fact_cal(5)
        
        
# def fact(n):
#     if n == 0 or n == 1:
#         return 1
#     return n * fact(n-1)
# print(fact(5))


# def sqr(n):
    
#     return n ** 2
#     print(n)
   
# print(sqr(2))


# def even_odd(n):
#     if n % 2 == 0:
#         return "Even"
#     return "Odd"
# print(even_odd(5))


# def sum_list(nums):
#     total = 0
#     for i in nums:
#         total += i
#     return total
# print(sum_list([1,2,3,4]))


# def fact(n):
#     if n == 0 or n == 1:
#         return 1
#     return n * fact(n-1)
# print(fact(3))
    

# def palindrome(text):
#     return text == text[::-1]
# print(palindrome("kabir"))


# def max_num(a,b,c):
#     return max(a,b,c)
# print(max_num(1,2,3))


# def count(text):
#     count = 0
#     vowels = "aeiouAEIOU"
#     for char in text:
#         if char in vowels:
#             count += 1
#     return count
# print(count("kabeer"))




# def fib(n):
#     seq = []
#     a,b = 0,1
#     for i in range(n):
#         seq.append(a)
#         a, b = b, a + b
#     return seq
# print(fib(5)) 



# def str_rev(text):
#     result = ""
#     for char in text:
#         result = char + result
#     return result
# print(str_rev("oola"))



# def anagram(str1,str2):
#     return sorted(str1) == sorted(str2)
# print(anagram("madam","mamad"))



price = 1000
user_type = "premium"

if user_type == "premium":
    final_price = price * 0.8
else:
    final_price = price

print(final_price)