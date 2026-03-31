#class is a blueprint for creating objects
class student:
    name ="sahil sharma"
    age = 20
    # creating object (instance)
s1 = student()
print(s1.name)
s2 = student()
print(s2.name)
class car:
    color = "black"
    brand = "mercedes"
car1 = car()
print(car1.color)
print(car1.brand)

## constructor is used as in__it__
class stud:
    def __init__(self,full_name,age):
        self.name = full_name
        self.age=age

stu = stud("not everywhere",21)
print(stu.name)
print(stu.age)
# methods are function that belongs to objects

class parent:
  

    def __init__(self,full_name,age,linet):
        self.name = full_name
        self.age=age
        self.linet=linet

    def hello(self):
        print("hello",self.name)

p1 = parent("sahil sharma",56,"want to become a successful person")
p1.hello()
print(p1.linet)
print(p1.age)
#  question practice

class Study:
    def __init__(self, name, phy, chem, maths):
        self.name = name            # use the name passed in argument
        self.phy = phy
        self.chem = chem
        self.maths = maths

    def get_avg(self):
        total = self.phy + self.chem + self.maths
        avg = total / 3
        print("Hi", self.name, "your average is", avg)

# Creating object
st = Study("Sahil Sharma", 56, 34, 78)
st.get_avg()
        