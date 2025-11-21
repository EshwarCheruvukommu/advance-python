                            # CLASS AND OBJECTS #

# class vehicle():
#     def __init__(self,model,fueltype,transmission):
#         self.fueltype=fueltype  
#         self.transmission=transmission
#         self.model=model
#     def display(self):
#         print("model:",self.model)
#         print("fueltype:",self.fueltype)
#         print("transmission:",self.transmission)
# car=vehicle('verna','hybrid','dct')
# car.display()
# print(car.transmission) #-->we can access outside class as it is a public data


# bike=vehicle('ducati scrambler','petrol','manual')
# bike.display()


##################################################################################################################

                                    # ENCAPSULATION #

# wrapping up of data inside a class or method so that it cannot be accessed directly

# three types of variables:
# public = it can be access directly
# private = it cannot be accessed directly
# protected = it can be accessed directly it is a just a naming convention


# class Bankaccount():
#     def __init__(self,name,balance):
#         self.name=name
#         self.__balance=balance

# c1 = Bankaccount('raju',120000)
# print(c1.__balance)     #-->it cant be accessed as it is a private data

################################################################################################################

                                    # POLYMORPHISM #

# functions with same name performing differently based on classes and objects

# 1.DUCK TYPING
# 2.METHOD OVERRIDING
# 3.METHOD OVERLOADING
# 4.OPERATOR OVERLOADING


                                            # DUCK TYPING #

# class Dog():
#     def speak(self):
#         print('dog barks')

#     def walk(self):
#         print('dog walks')

# class cat():
#     def speak(self):
#         print('cat meowms')

#     def walk(self):
#         print('cat walks')

# class Raju():
#     def speak(self):
#         print('raju speaks')
    
#     def walk(self):
#         print('raju walks')

# def checking(obj):
#     obj.speak()
#     obj.walk()
#     print('then it is an man')


# d1 = Dog()
# d2 = cat()
# d3 = Raju()

# checking(d1)
# checking(d2)
# checking(d3)


                                    # METHOD OVERRIDING WITHOUT INHERITANCE #

# class Akash():
#     def works(self):
#         print('works so hard')

# class Raju():
#     def works(self):
#         print('does household work')

# f1 = Akash()
# m1 = Raju()

# f1.works()
# m1.works()

                                    # METHOD OVERRIDING WITH INHERITANCE #

# class Vehicle():
#     def start(self):
#         print('vehicle has started')

# class Car(Vehicle):
#     def start(self):
#         print('car started')

# c1 = Car()
# c1.start()
# c2 = Vehicle()
# c2.start()



                                    # METHOD OVERLOADING #

# SIMULATING METHOD OVERLOADING USING DEFAULT ARGUMENTS

# class Maths():
#     def addition(self,a=1,b=2,c=3,d=4):
#         print(a+b+c+d)

# op = Maths()
# op.addition()
# op.addition(3,4)
# op.addition(6,5,4,3)

                                    # OPERATOR OVERLOADING #

# MAGIC METHODS:-
# THESE ARE USED TO OVERLOAD PERFORMANCE OF SYMBOLS AND SOME KEYWORDS

# add():-

# class Book():
#     def __init__(self,pages):
#         self.pages=pages

#     def __add__(self,otherbook):
#         return self.pages+otherbook.pages

# b1 = Book(25)
# b2 = Book(20)
# print(b1+b2)


# call():- it makes an object behaves as a function.

# class Hel():
#     def __init__(self,name):
#         self.name=name
    
#     def __call__(self):
#         print(f"hello {self.name} did you had your breakfadt!")
    
# op = Hel('eshwar')
# op()

# del():- it is used to delete an object.

# class Hel():
#     def __init__(self,name):
#         self.name=name
    
#     def __call__(self):
#         print(f"hello {self.name} did you had your breakfadt!")

#     def __del__(self):
#         print('this object is deleted')
    
# op = Hel('eshwar')
# del op
# op()


##############################################################################################################

                                # INHERITANCE #
# ACQIRING DATA AND METHODS FROM ONE CLASS TO ANOTHER CLASS I.E BASE CLASS TO DERIVED CLASS

# 1.SINGLE:-ONE PARENT CLASS IS INHERITED TO ONE CHILD CLASS

# class Animal():
#     def eat(self):
#         print('this animal eats')
    
# class Dog(Animal):
#     def speak(self):
#         print('this animal speaks')
    
# d1 = Dog()
# d1.eat()

# 2.MULTIPLE:-child class acquiring properties from multiple parent classes

# class Father():
#     def skill1(self):
#         print('father can repair electrical devices,can farm')
    
# class Mother():
#     def skill2(self):
#         print('mother can cook,weave,gardening')
    
# class Child(Father,Mother):
#     def skill3(self):
#         print('coding,teaching')
    
# op = Child()
# op.skill1()
# op.skill2()
# op.skill3()

# 3.MULTILEVEL:- inheritance takes places in a sequential order class1->class2->class3->class4

# class G():
#     def property(self):
#         print('g bought land')
    
# class P(G):
#     def house(self):
#         print('P bought house')
    
# class C(P):
#     def car(self):
#         print('c bought car')
    
# op=C()
# op.property()
# op.house()
# op.car()

# 4.HIERARICHAL:-more than 1 child classes inherited from single parent

# class Mother():
#     def features(self):
#         print('brown skin tone,big eyes')
    
# class Child1(Mother):
#     pass

# class Child2(Mother):
#     pass

# op = Child1()
# op1 = Child2()

# op.features()
# op1.features()


# 5.HYBRID:-combination of all 

# class A():
#     def methoda(self):
#         print('thos method belongs to class a')
    
# class B(A):
#     def methodb(self):
#         print('this method belongs to class b')

# class C(A):
#     def methodc(self):
#         print('thos method belongs to class c')
    
# class D(B,C):
#     def methodd(self):
#         print('hius method belongs to class d')

# op = D()
# op.methoda()
# op.methodb()
# op.methodc()
# op.methodd()


# SUPER():-

# class Student():
#     def __init__(self,name):
#         self.name=name

#     def info(self):
#         print(f"hi {self.name}")

# class Person(Student):
#     def __init__(self, name,id):
#         super().__init__(name)
#         self.id=id

#     def display(self):
#         super().info()
#         print(f"hello {self.name} and your id is {self.id}")

# op = Person('eshwar',22)
# op.display()


#############################################################################################################

                                        # ABSTRACTION #

# HIDING UNNECESSARY DETAILS FROM THE USER SO THAT THE USER CAN ONLY SEE THE DETAILS WHAT ARE REQUIRED.
# we need to import a class abc from module
# we cannot create an object for abstract class.all the methods declared in abstract class must be 
# defined in the class inheriting the abstarct class

# from abc import ABC,abstractmethod

# class Vehicle(ABC):
#     @abstractmethod
#     def mileage(self): #method declaration
#         pass

# class Bike(Vehicle):
#     def mileage(self):
#         print('16kmpl')
    
# class Car(Vehicle):
#     def mileage(self):
#         print('10kmpl')


