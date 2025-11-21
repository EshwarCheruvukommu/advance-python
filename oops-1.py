#                                                     #OOPS#
# class EshwarGoud:
#     name = "virat"
#     age = 36
# op = EshwarGoud()   #-->creating multiple objects from same class
# op1 = EshwarGoud()
# op2 = EshwarGoud()
# print(op)
# print(op1)
# print(op2)

# class Ala:
#     name="eshwar"
#     age=21
# op=Ala()
# op.name="hello"
# print(op.name)
# print(Ala().name)

# class Cricket:
#     name = "IPL"
#     format = "t20"
# op=Cricket()
# op.name="ct"
# op.format="odi"
# print(Cricket().name,Cricket().format)
# print(op.name,op.format)
# ###############################################################################################################
#                                             # CLASS AND OBJECTS #

# class App:
#     def __init__(a,name,color,category):
#         a.name=name
#         a.logo=color
#         a.category=category
#     def Appinfo(b):
#         print(f"{b.name},{b.logo},{b.category}")
# facebook=App("facebook","blue","social")
# cricbuzz=App("cric","green","cric_score")
# cricbuzz.Appinfo()
# facebook.Appinfo()


# class players:
#     def __init__(a,name,team,age,runs):
#         a.name = name
#         a.team = team
#         a.age = age
#         a.runs = runs
#     def playerinfo(b):
#         print(f"{b.name},{b.team},{b.age},{b.runs}")
# player1=players("virat","india",37,15000)
# player2=players("abd","south africa",40,14500)
# player3=players("salt","england",34,10000)
# player1.playerinfo()
# player2.playerinfo()
# player3.playerinfo()



# class Account:
#     def __init__(a,name,num,ifsc,branch,balance):
#         a.name = name
#         a.num = num
#         a.ifsc = ifsc
#         a.branch = branch
#         a.balance = balance
#     def deposit(a,damt):
#         a.balance+=damt
#     def withdrawl(a,want):
#         a.balance-=want
#     def balancecheck(a):
#         print(f"balance:{a.balance}")
# user1=Account("es",12,12,"med",5000)
# user1.balancecheck()
# user1.deposit(1000)
# user1.balancecheck()
# user1.withdrawl(5999)
# user1.balancecheck()
# ###############################################################################################################
#                                             #INHERITANCE#
# class Parent:
#     def Pmethod(a):
#         print("i am pmethod from parent class")          
#     def emethod(a):
#         print("i am emethod from parent class")
# class Child(Parent):
#     def cmethod(a):
#         super().Pmethod()
#         super().emethod()  #-->for accessing methods from parent/super/base class we use super() fn
#         print("i am cmethod from child class")
# op = Child()                #-->child/derived class
# op.cmethod()


# class Chiru:
#     def c_assets(an):
#         an.c_worth=100
#         print(f"chiru worth : {an.c_worth}")
# class Ram(Chiru):
#     def r_assets(an):
#         an.r_worth=50
#         print(f"ram worth : {an.r_worth}")  
#     def totalworth(an):
#         super().c_assets
#         total_worth= an.c_worth+an.r_worth
#         print(f"total worth : {total_worth}")
# op = Ram()
# op.c_assets()
# op.r_assets()
# op.totalworth()


# class MegaStar():
#     def m_assets(a):
#         a.m_worth=500
#         print(f"Megastar assets : {a.m_worth}")

# class PowerStar():
#     def p_assets(a):
#         a.p_worth=250
#         print(f"powerstar assets : {a.p_worth}")

# class MegaPowerstar(MegaStar,PowerStar):
#     def mp_assets(a):
#         a.mp_worth=25
#         print(f"megapowerstar assets : {a.mp_worth}")
#     def totalassets(a):
#         super().m_assets
#         super().p_assets
#         totl_worth=a.m_worth+a.p_worth+a.mp_worth
#         print(f"total worth : {totl_worth}")

# op = MegaPowerstar()
# op.m_assets()
# op.p_assets()
# op.mp_assets()
# op.totalassets()

# class parent:
#     def __init__(self,pname,pworth):
#         self.name=pname
#         self.worth=pworth
#         print(f"{pname} is the parent class")
#     def passets(self):
#         print(f"{self.name} assets are {self.worth} ")
# class child(parent):
#     def __init__(self, pname, pworth):
#         super().__init__(pname, pworth)



# class eshwar:
#     def e_assets(self):
#         self.e_worth = "1000 cr"
#         print(f"eshwar assets are {self.e_worth}")

# class lingam:
#       def l_assets(self):
#         self.l_worth = "500 cr"
#         print(f"lingam assets are {self.l_worth}")

# class eshu(eshwar,lingam):
#     def es_assets(self):
#         self.es_worth = "250 cr"
#         print(f"eshu assets are {self.es_worth}")

#     def total_assets(self):
#         total_worth = self.e_worth+self.l_worth+self.es_worth
#         print(total_worth)

# op = eshu()
# op.e_assets()
# op.l_assets()
# op.es_assets()
# op.total_assets()



# class School:
#     def details(self,s_name,h_m):
#         self.name = s_name
#         self.hm = h_m

# class Sub_c(School):
#     def details(self, s_name, h_m,p_name,age):
#         self.pname = p_name
#         selfage = age
#         super().details(s_name,h_m)
#         print(p_name)
#         print(age)
#         print(h_m)
#         print(s_name)

# ob = Sub_c()
# ob.details("hi","h","h",12)

#####################################################################################################################################
                                                        # multilevel inheritance #
# class Car:
#     def __init__(self,brand,body,color):
#         self.brand = brand
#         self.body = body
#         self.color = color

    
# class Japan(Car):
#     def __init__(self,year,brand,body,color):
#         self.year = year
#         super().__init__(brand,body,color)
        

# class Verna(Japan):
#     def __init__(self,type,year,brand,body,color):
#         self.type = type
#         super().__init__(year,brand,body,color)
        
#     def carinfo(self):
#         print(f"{self.type} {self.brand} {self.body} {self.color} {self.year}")


# s1 = Verna(type="diesel",brand="hyundai",body="sedan",year=2024,color="white")
# s1.carinfo()
# print(s1.brand)

# class Animal:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
    
#     def eat(self):
#         print(f"{self.name} is eating")
    
#     def sleep(self):
#         print(f"{self.name} is sleeping")

# class Mammal(Animal):
#     def __init__(self,furcolor,name,age):
#         self.furcolor = furcolor
#         super().__init__(name,age)

#     def givebirth(self):
#         print(f"{self.name} is giving birth")

# class Dog(Mammal):
#     def __init__(self,breed,furcolor,name,age):
#         self.breed = breed
#         super().__init__(furcolor,name,age)
    
#     def bark(self):
#         print(f"{self.name} and {self.breed} says woof woof!")

# s1 = Dog(breed="shitzu",furcolor="white and brown",name="gypsy",age="6 years")
# s1.eat()
# s1.sleep()
# s1.givebirth()
# s1.bark()
# print(s1.name,s1.age,s1.furcolor,s1.breed)


# class Vehicle:
#     def __init__(self,make,model):
#         self.make = make
#         self.model = model
    
#     def start_engine(self):
#         print(f"{self.make} {self.model} engine has started")

# class Car(Vehicle):
#     def __init__(self,num_doors, make, model):
#         super().__init__(make,model)
#         self.num_doors = num_doors
        

#     def drive(self):
#         print(f"{self.num_doors}-doors {self.model} are driving")

# class Electriccar(Car):
#     def __init__(self,battery_capacity_kwh, num_doors, make, model):
#         super().__init__(num_doors,make,model)
#         self.battery = battery_capacity_kwh
        

#     def Charge(self):
#         print(f"The {self.make} {self.model} is charging its {self.battery}kWh battery.")

# s1 = Electriccar("20kwh",5,"tesla","y")
# s1.start_engine()
# s1.drive()
# s1.Charge()
        

# class LibraryTeam:
#     def __init__(self,title,author):
#         self.title = title
#         self.author = author

#     def dispalyinfo(self):
#         print(f"{self.title} from {self.author}")

# class Book(LibraryTeam):
#     def __init__(self,isbn,title, author):
#         super().__init__(title,author)
#         self.isbn = isbn

#     def checkout(self):
#         print(f"book with the given isbn{self.isbn} has checkedout")

# s1=Book(123,"bahubali","rajamouli")
# s1.dispalyinfo()
# s1.checkout()

# class Employee:
#     def __init__(self,name,employee_id):
#         self.name = name
#         self.employee_id = employee_id

#     def get_details(self):
#         print(f"employee name is {self.name} and his/her id is {self.employee_id}")

# class Manager(Employee):
#     def __init__(self,department, name, employee_id):
#         super().__init__(name,employee_id)
#         self.department = department

#     def get_details(self):
#         super().get_details()
#         print(f"department is {self.department}")

# class TeamLead(Manager):
#     def __init__(self,teamsize, department,name, employee_id):
#         super().__init__(department,name,employee_id)
#         self.teamsize = teamsize

#     def get_details(self):
#         super().get_details()
#         print(f"team size is {self.teamsize}")

# s1=TeamLead(4,"testing","eshwar",73)
# s1.get_details()


# class Person:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
    
#     def introduce(self):
#         print(f"hello my name is {self.name} and mu age is {self.age}")

# class Student(Person):
#     def __init__(self, name, age,student_id):
#         super().__init__(name,age)
#         self.student_id=student_id
    
#     def study(self):
#         print(f"{self.name} is currently studying")


# class Undergraduate(Student):
#     def __init__(self, name, age, student_id,major):
#         super().__init__(name, age, student_id)
#         self.major = major
#         print(f"My name is {self.name}, I am a {self.major} major, and my student ID is {self.student_id}.")

# ob = Undergraduate("eshwar",21,"218r1a1273","INFORMATION TECHNOLOGY")
# ob.introduce()
# ob.study()

# class Product:
#     def __init__(self,product_id,name,price):
#         self.product_id = product_id
#         self.name = name
#         self.price = price

#     def get_description(self):
#         print(f"Product ID: {self.product_id}, Name: {self.name}, Price: ${self.price}")

# class Electronic(Product):
#     def __init__(self, product_id, name, price,warranty_years):
#         super().__init__(product_id, name, price)
#         self.warranty_years=warranty_years

#     def get_description(self):
#         print(f"Product ID: {self.product_id}, Name: {self.name}, Price: ${self.price}, Warranty: {self.warranty_years} years")

# class Smartphone(Electronic):
#     def __init__(self, product_id, name, price, warranty_years,os):
#         super().__init__(product_id, name, price, warranty_years)
#         self.os = os

#     def get_specs(self):
#         print(f"Operating System: {self.os}")

# ob = Smartphone(101,"oneplus",30000,"5years","oxygen os")
# ob.get_description()
# ob.get_specs()



# class Employee:
#     def __init__(self,employee_id,name):
#         self.employee_id = employee_id
#         self.name = name

#     def get_details(self):
#         print(f" Employee ID: {self.employee_id}, Name: {self.name}")

# class Manager(Employee):
#     def __init__(self, employee_id, name,department):
#         super().__init__(employee_id, name)
#         self.department = department

#     def get_details(self):
#         print(f"Employee ID: {self.employee_id}, Name: {self.name}, Department: {self.department}")

# class Director(Manager):
#     def __init__(self, employee_id, name, department,bonus):
#         super().__init__(employee_id, name, department)
#         self.bonus = bonus

#     def get_bonus_info(self):
#         print(f"Bonus Amount: ${self.bonus}")

#     def get_bonus_info(self):
#         print("hello")

# ob = Director(121,"eshwar","it",5000)
# # ob.get_details()
# ob.get_bonus_info()

# class Calculator:
#     def add1(self, a):
#         print(a + 10)

#     def add(self, a, b):
#         print(a + b)

# calc = Calculator()
# calc.add1(5, 10)

# class Animal:
#     def speak(self):
#         print("Animal makes a sound")
    
# class Dog(Animal):
#     def speak(self):
#         print("woof")

# class Cat(Dog):
#     def speak(self):
#         print("meow")

# def animal_talk(animal_obj):
#     print(f"The animal says: {animal_obj.speak()}")

# ob = Animal()
# ob1 = Dog()
# ob2 = Cat()

# animal_talk(ob)
# animal_talk(ob1)
# animal_talk(ob2)

# class product:
#     def calculate_price(self,base_price,tax=0.05):
#         self.base_price = base_price
    
#     def calculate(self):
#         print(self.base_price+(self.base_price*self.tax))

# ob = product(1000)
# print(ob.tax)
####################################################################################################################################
                                                    # multiple inheritance #


# class Student:
#     def __init__(self,student_name,student_id):
#         self.student_name = student_name
#         self.student_id = student_id
    
#     def study(self):
#         print(f"{self.student_name} is studying")
#         print(f"{self.student_name} id is {self.student_id}")

# class Employee:
#     def __init__(self,employee_name,employee_id):
#         self.employee_name = employee_name
#         self.employee_id = employee_id

#     def work(self):
#         print(f"{self.employee_name} is working")
#         print(f"{self.employee_name} id is {self.employee_id}")

# class StudentEmployee(Student,Employee):
#     def __init__(self, student_name, student_id,employee_name,employee_id):
#         Student.__init__(self,student_name, student_id)
#         Employee.__init__(self,employee_name,employee_id)

#     def doboth(self):
#         self.study()
#         self.work()

# s1 = StudentEmployee("eshwar",123,"akhiran",321)
# s1.doboth()

# class Product:
#     def __init__(self,name,price):
#         self.name = name
#         self.price = price

# class ShippableMixin:
#     def ship(self):
#         print("product is being shipped")

# class DownloadableMixin:
#     def download(self):
#         print("product is being downloaded")
        
# class ComboProduct(Product,ShippableMixin,DownloadableMixin):
#     def __init__(self, name, price):
#         super().__init__(name, price)

#     def sell(self):
#         self.ship()
#         self.download()
#         print(f"selling {self.name} for {self.price}")

# s1 = ComboProduct("face wash",250)
# s1.sell()


# class Car:
#     def __init__(self,fuel_type,max_spped):
#         self.fuel_type = fuel_type
#         self.max_speed = max_spped

# class Electric:
#     def __init__(self,battery_capacity,range):
#         self.battery_capacity = battery_capacity
#         self.range = range

# class Hybrid(Car,Electric):
#     def __init__(self, fuel_type, max_speed,battery_capacity,range,model):
#         # super().__init__(fuel_type, max_spped,range)
#         # self.model = model
#         Car.__init__(self,fuel_type,max_speed)
#         Electric.__init__(self,battery_capacity,range)
#         self.model = model

#     def info(self):
#         print(f"a car model {self.model} of {self.fuel_type} fuel type goes with a maximum speed of {self.max_speed} with battery capacity of{self.battery_capacity} with a range of {self.range} ")

# ob = Hybrid("diesel",220,"50kwh",450,"model y")
# ob.info()

################################################################################################################################################################
                                                    # MULTIPLE INHERITANCE #

        

# class Hello:
#     def __init__(self,name,age,address):
#         self.name = name
#         self.age = age
#         self.address = address

#     def Speak(self):
#         print(f"my name is {self.name}")

# class Hi(Hello):
#     def __init__(self, name, age, address,gender):
#         self.gender = gender
#         super().__init__(name,age,address)

#     def Spoke(self):
#         print(f"i am {self.age} of age and i am from {self.address}")

# class Hey(Hi):
#     def Speaking(self):
#         print(f"my name is {self.name} and i am {self.age} of age, i am from {self.address}, and i am {self.gender}")   

# op = Hey("eshwar",21,"medchal","male")
# op.Speaking()

# class Car:
#     def __init__(self,brand,model,fuel_type):
#         self.brand = brand
#         self.model = model
#         self.fuel_type = fuel_type

#     def Start(self):
#         print(f"{self.brand} produced 1000 cars in the year 2024")

# class Electric:
#     def __init__(self,range,battery_capacity):
#         self.range = range
#         self.battery_capacity = battery_capacity

#     def Kms(self):
#         print(f"the car has range of {self.range}")

# class Prototype(Car,Electric):
#     def __init__(self, brand, model, fuel_type,range,battery_capacity):
#             Car.__init__(self,brand,model,fuel_type)
#             Electric.__init__(self,range,battery_capacity)
    
#     def Type(self):
#             print("this is a prototype car")

# op = Prototype("land rover","range rover velar","diesel","500km","56kwh")
# op.Kms()
        

# class Shape():
#     def __init__(self,color):
#         self.color = color

#     def area(self):
#         pass

# class Square(Shape):
#     def __init__(self, color,side_length):
#         super().__init__(color)
#         self.side_length = side_length

#     def area(self):
#         return self.side_length**2
    
# op = Square('red',5)
# print(op.area())
# print(op.color)
        

class Person():
    def __init__(self,name,age):
        self.name=name
        self.age=age
    
    def display_info(self):
        print(f"his name is {self.name} and his age is {self.age}")

class Student(Person):
    def __init__(self, name, age,student_id):
        super().__init__(name, age)
        self.student_id=student_id

    def display_info(self):
        return super().display_info()
        