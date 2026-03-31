# Declare three string variables
str1= "sahil"
str2 = 'sharma'
str3 = """from naluga"""

# Print all strings together
print(str1, str2, str3)

## To find length of each string
x = len(str1)  # length of 'sahil' => 5
print("length of string 1==>", x)

y = len(str2)  # length of 'sharma' => 6
print("lenght of string2==>", y)

z = len(str3)  # length of 'from naluga' => 11
print("length of string 3==>", z)

## To concatenate the strings into one
final_string = str1 + str2 + str3
print(final_string)  # prints combined string

# String for slicing and indexing
string = "APNA COLLEGE"
print(string[0])        # First character: 'A'

## Strings are immutable, but we can access parts
print(string[2])        # Third character: 'N'

# String slicing examples
print(string[1:4])      # Characters from index 1 to 3 => 'PNA'
print(string[0:4])      # Characters from index 0 to 3 => 'APNA'
print(string[1:])       # From index 1 to end => 'PNA COLLEGE'
print(string[-4:-1])    # Slicing using negative indexing => 'LLE'

# Check if string ends with 'er'
name = "i am a coder"
result = name.endswith("er")
print(result)           # True

# Capitalize the first letter of the string
value = name.capitalize()
print("after capitalizing", value)

# Find index of substring 'am'
a = name.find("am")
print("found or not", a)  # Index => 2

# Count how many times 'am' appears
b = name.count("am")
print(b)                 # Count => 1

print("-------------------------------")

# Replace 'o' with 'a' in the string
print(name.replace("o", "a"))

# Find index of character '0' (zero), which doesn't exist
print(name.find("0"))    # Returns -1 (not found)

# Count how many times 'from' appears
print(name.count("from"))  # Likely 0

# Ask user to input name and print its length
kid = str(input("ENTER NAME "))
print("enter your name :" , kid)
print(len(kid))  # Length of input

# Count the occurrence of '&' in a user-entered string
print("--------------------")
occur = input("enter a string ")
print(occur.count("&"))

## Conditional Statements

# Check if user is eligible to vote or drive
age = int(input("enter age"))

if age >= 18:
    print("your are eligible to vote and drive ")
else:
    print("not eligibel")

# Check whether number is even or odd
# Grade students based on marks
num = int(input("enter number"))

if num % 2 == 0:
    print("even number")
else:
    print("odd evenber")

print("----------------------")

# Find the largest among three numbers
num1 = int(input("enter first number"))
num2 = int(input("enter second number "))
num3 = int(input("enter third number "))

if num1 > num2 and num1 > num3:
    print("first number is greatest", num1)
elif num2 > num1 and num2 > num3:
    print("second number ", num2)
else:
    print("third number is largest ", num3)

# Check if a number is divisible by 7
print("----------------")
number = int(input("enter number "))
if number % 7 == 0:
    print("number is a multiple of 7")
else:
    print("not a multiple")
