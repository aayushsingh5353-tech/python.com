# #function definition
# def calc_sum(a, b):
#     sum=a+b
#     print(sum)
#     return sum

# calc_sum(3,5)    #function call arguments
# calc_sum(3,5)

# #print again and again

# def print_hello():
#     print("Hello")
    
# print_hello()
# print_hello()
# print_hello()
# print_hello()
# print_hello()



# #avg of 3 num
# def calc_avg(a, b, c):
#     sum =a+b+c
#     avg= sum/3
#     print(avg)
#     return avg

# calc_avg(23, 23, 11)
# calc_avg(54, 25, 56 )
# calc_avg(21, 42, 54)


# #Function in python


# #built in print() function

# print("aayush","singh")     

# print("aayush", end=" ")       #sep = " "        #same line print
# print("singh")       #end="\n"




# #calculate num
# def cal_prod(a, b=3):
#     print(a*b)
#     return(a*b)

# cal_prod(1)



# #WAF to print the length of a list. (list is the parameter)

# citi =["delhi", "mumbai", "sitamarhi", "aagra"]
# hero =["delhi", "mumbai", "sitamarhi", "aagra"]

# def print_len(list):
#     print(len(list))


# print_len(citi)




# #WAF to print the element of a list in a single line. (list is the parameter)



# citi =["delhi", "mumbai", "sitamarhi", "aagra"]
# hero =["delhi", "mumbai", "sitamarhi", "aagra"]

# def print_len(list):
#     print(len(list))
    
# def print_list(list):
#     for item in list:
#         print(item, end=" ")
        
        
# print_list(citi)








# #WAF to find the factorial of n. (n is the parameter)

# def cal_fact(n):
#     fact =1
#     for i in range(1, n+1):
#         fact *=i
#     print(fact)

# cal_fact(5)
    








# #WAF to convert USD to INR.

# def converter(usd_val):
#     inr_val =usd_val*38
#     print(usd_val, "USD=", inr_val, "INR")
    
# converter(1)
# converter(5)
# converter(10)




# #recursion function to find factorial of n
# def show(n):
#     if(n==0):
#         return 
#     print(n)
#     show(n-1)
# show(5)  
 



# def show(n):
#     if(n==0):
#         return 
#     print(n)
#     show(n-1)
#     print("END")

# show(5)  

# #WAF to find factorial of n using recursion
# def fact(n):
#     if(n==0 or n==1):
#         return 1
#     else:
#         return n*fact(n-1)
# print(fact(5))


# #writea recursive function to calculate sum of first n natural numbers
# def sum_n(n):
#     if(n==0):
#         return 0
#     else:
#         return n+sum_n(n-1)
# print(sum_n(5))


# #write a recursion to print all elements of a list
# def print_list_rec(lst, index):
#     if(index==len(lst)):
#         return
#     print(lst[index])
#     print_list_rec(lst, index+1)
# my_list =[1, 2, 3, 4, 5]
# print_list_rec(my_list, 0)


# #write a recursive function to calculate sum of first n even natural numbers
# def sum_even_n(n):
#     if(n==0):
#         return 0
#     else:
#         return 2*n + sum_even_n(n-1)
# print(sum_even_n(5))    




#WAF to find fibonacci of n using recursion 
def fib(n):
    if(n==0):
        return 0
    elif(n==1):
        return 1
    else:
        return fib(n-1)+fib(n-2)



print(fib(7))






#WAF to find GCD of two numbers using recursion
def gcd(a, b):
    if(b==0):
        return a
    else:
        return gcd(b, a%b)
print(gcd(48, 18))
#WAF to find LCM of two numbers using recursion
def lcm(a, b):
    def gcd(x, y):
        if(y==0):
            return x
        else:
            return gcd(y, x%y)
    return (a*b)//gcd(a, b)
print(lcm(4, 5))
#WAF to find power of a number using recursion
def power(base, exp):
    if(exp==0):
        return 1
    else:
        return base*power(base, exp-1)
print(power(2, 3))
#WAF to reverse a string using recursion
def reverse_string(s):
    if(len(s)==0):
        return s
    else:
        return s[-1]+reverse_string(s[:-1])
print(reverse_string("hello"))
#WAF to check if a string is palindrome using recursion
def is_palindrome(s):
    if(len(s)<=1):
        return True
    else:
        if(s[0]==s[-1]):
            return is_palindrome(s[1:-1])
        else:
            return False
print(is_palindrome("racecar"))
print(is_palindrome("hello"))
#WAF to find sum of digits of a number using recursion
def sum_of_digits(n):
    if(n==0):
        return 0
    else:
        return n%10 + sum_of_digits(n//10)
print(sum_of_digits(1234))
#WAF to find product of digits of a number using recursion
def product_of_digits(n):
    if(n==0):
        return 1
    else:
        return n%10 * product_of_digits(n//10)
print(product_of_digits(1234))
#WAF to find the length of a string using recursion
def length_of_string(s):
    if(s==""):
        return 0
    else:
        return 1 + length_of_string(s[1:])
print(length_of_string("hello"))
print(length_of_string(""))
#WAF to find the maximum element in a list using recursion
def max_in_list(lst):
    if(len(lst)==1):
        return lst[0]
    else:
        max_of_rest = max_in_list(lst[1:])
        return lst[0] if lst[0]>max_of_rest else max_of_rest
print(max_in_list([3, 1, 4, 1, 5, 9, 2, 6, 5]))
#WAF to find the minimum element in a list using recursion
def min_in_list(lst):
    if(len(lst)==1):
        return lst[0]
    else:
        min_of_rest = min_in_list(lst[1:])
        return lst[0] if lst[0]<min_of_rest else min_of_rest
print(min_in_list([3, 1, 4, 1, 5, 9, 2, 6, 5]))
#WAF to count occurrences of an element in a list using recursion
def count_occurrences(lst, elem):
    if(len(lst)==0):
        return 0
    else:
        count_in_rest = count_occurrences(lst[1:], elem)
        return (1 if lst[0]==elem else 0) + count_in_rest
print(count_occurrences([1, 2, 3, 2, 4, 2, 5], 2))
print(count_occurrences([1, 2, 3, 4, 5], 6))
#WAF to flatten a nested list using recursion
def flatten(nested_lst):
    if(len(nested_lst)==0):
        return []
    else:
        first, rest = nested_lst[0], nested_lst[1:]
        if(isinstance(first, list)):
            return flatten(first) + flatten(rest)
        else:
            return [first] + flatten(rest)
print(flatten([1, [2, [3, 4], 5], 6, [7, 8]]))
#WAF to find fibonacci of n using recursion
def fib(n):
    if(n==0):
        return 0
    elif(n==1):
        return 1
    else:
        return fib(n-1)+fib(n-2)
print(fib(7))
























































































































