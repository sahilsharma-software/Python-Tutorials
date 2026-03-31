str1= "sahil"
str2 = 'sharma'
str3 = """from naluga"""
print(str1,str2,str3)
## to find length
x=len(str1)
print("length of string 1==>",x)
y= len(str2)
print("lenght of string2==>",y)
z = len(str3)
print("length of string 3==>",z)
## to concatenate two string
final_string= str1 + str2 + str3
print(final_string)
string = "APNA COLLEGE"
print(string[0])
## you can't change string
print(string[2])
# indexing accessing is not allowed 
# but manipulation is allowed
print(string[1:4])
print(string[0:4])
print(string[1:])
print(string[-4:-1])

name= "i am a coder"
result = name.endswith("er")
print(result)
value=name.capitalize()
print("after capitalizing",value)

a= name.find("am")
print("found or not",a)
b= name.count("am")
print(b)
print("-------------------------------")
print(name.replace("o","a"))
print(name.find("0"))
print(name.count("from"))
# write a input user first name and print its length

kid = str(input("ENTER NAME "))
print("enter your name :" , kid)
print(len(kid))

# write a program to find the occurence of '& ' in a string
print("--------------------")
occur = input("enter a string ")
print(occur.count("&"))

## conditinal statement 
age = int(input("enter age"))

if age>=18:
    print("your are eligible to vote and drive ")
else:
    print("not eligibel")
    # grade students based on marks

num = int(input("enter number"))
if num%2==0:
    print("even number")
else:
    print("odd evenber")

print("----------------------")

num1 = int(input("enter first number"))
num2 = int(input("enter second number "))
num3 = int(input("enter third number "))

if num1>num2 and num1>num3:
    print("first number is greatest",num1)
elif num2> num1  and num2>num3:
    print("second number ",num2)
else:
    print("third number is largest ",num3)

    print("----------------")
number = int(input("enter number "))
if number%7==0:
    print("number is a multiple of 7")
else:
    print("not a multiple")



