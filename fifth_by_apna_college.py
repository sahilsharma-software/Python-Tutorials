counting = 1
while counting<=7:
    print("sahil is learning ai using python")
    counting+=1
    # print from one to 100
    cout = 1
    while cout<=10:
        print(cout,end=" ")
        cout+=1 
 # print from 100 to one
    i=10
    while i>=0:
        print(i,end=" ")
        i-=1
num=7
i = 1
while i<=10:
        print(num*i,end=" ")
        i+=1
    
# print below patter
num =1
while num<=10:
     print(num*num,end=" ")
     num+=1

     
## search for number x in the tupple using loop
nums =(1,2,3,4,5,6,7,8,9,34,12,3,5,8,90,123)
idx = 0
x=34
while(idx <len(nums)):
     if nums[idx]==x:
          print("\n")
          print("element found")
          break 
     idx+=1
else:
          print("not found")
          
print("===for loop starting ===")
list = [2,3,4,5,6]
#some work
for el in list:
      print(el)
string = ["sahil ","sharma","nalunga","kids ","sardar university"]
for char in string:
      print(char)
else:
      print("end")


number = [1,4,9,16,25,36,49,64,81,100]
for el in number:
      print(el,end=" ")
# search for number  in list

key=36
idx = 0
for el in number:
      if el==key:
          print("found at index",idx)
          break
      idx+=1
else:
      print("element not found")


for el in range(0,5):
      print(el)

seq = range(8)

for element in seq:
      print(element)

# print number from 0 to 100 using for loop and range functions
for i in range(0,100):
      print(i,end=" ")
print("---------------------------------------------------")
for i in range(100,1):
      print(i,ends=" ")
print("======================")
n=6
for i in range(1,11):
      print(n*i)

      ## use of pass statement
      #let write a program to find sum of first n number (using while)

number = 10 
sum = 0
i = 1
while i<=number:
      sum+=i
      i+=i
      print(sum) 

#find factorial

n = 5
fact = 1
i = 1
while(i<=n):
      fact*=i
      i+=1
      print("factorial:",fact)
