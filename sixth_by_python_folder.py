# ======================= 1. Function to calculate sum of two numbers =======================
def calc_sum(a, b):
    sum = a + b
    print("Sum:", sum)
    return sum

calc_sum(5, 10)         # Output: 15
calc_sum(45, 100)       # Output: 145
sum = calc_sum(1, 2)    # Output: 3
print(sum)              # Printing returned value: 3

# ======================= 2. Function to print "hello" five times using a loop =======================
def print_hello():
    for i in range(5):
        print("hello")

print_hello()

# ======================= 3. Function to calculate average of three numbers =======================
def avg(a, b, c):
    total = a + b + c
    average = total / 3
    return average

ans = avg(99, 89, 80)
print("Average of numbers is", ans)  # Output: 89.333...

# ======================= 4. Function with product of two numbers (default parameter can be added) =======================
def cal_pro(a, b):
    print("Product of numbers:", a * b)
    return a * b

cal_pro(1, 1)    # Output: 1
cal_pro(7, 7)    # Output: 49

# ======================= 5. Working with lists and printing elements =======================
heroes = ["delhi", "noida", "pune", "mumbai", "chennai"]

def print_len(mylist):
    for item in mylist:
        print(item, end=" ")
    print()  # Move to the next line after printing all elements
    print("Full list:", mylist)

print_len(heroes)

# ======================= 6. Function to calculate factorial using a loop =======================
def calc_fact(n):
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    print("Factorial is:", fact)

calc_fact(5)  # Output: 120

# ======================= 7. Function to check whether a number is even or odd =======================
def even_odd(num):
    if num % 2 == 0:
        print("Number is even")
    else:
        print("Number is odd")

even_odd(45)  # Output: odd

# ======================= 8. Function to convert USD to INR =======================
def convertor(usd_val):
    inr_value = usd_val * 83  # Assuming 1 USD = 83 INR
    print("Value in INR:", inr_value)

convertor(1)  # Output: 83

# ======================= 9. Recursion: Print numbers from n to 1 =======================
print("++++++++++++++++++++++ Recursion Example +++++++++++++++++++++++++++++")

def show(n):
    if n == 0:
        return
    print(n)
    show(n - 1)

show(10)  # Output: 10 to 1

# ======================= 10. Recursive function to calculate factorial =======================
def fact(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * fact(n - 1)

print("Factorial of a number is:")
print(fact(4))  # Output: 24






    









    

 





