# class A:
#     def __init__(self,name,age):
#         self.name = name
#         self.__age = age

#     def Hi(self):
#         return(f"name is {self.name} and his age is {self.__age}")
    
#     # def set_age(self,new_age):
#     #     self.__age=new_age
    
# ob=A("eshwar",21)
# print(ob.Hi())
# ob.set_age(22)
# print(ob.Hi())

# class Account:
#     def __init__(self,name,balance):
#         self.name = name
#         self.__balance = balance

#     def Withdraw(self,withdraw_amount):
#         if(self.__balance > withdraw_amount):
#             self.__balance -= withdraw_amount
#             print("withdraw successful")

#         else:
#             print("insufficient balance")

#     def Deposit(self,deposit_amount):
#         self.__balance+=deposit_amount
#         print(f"amount deposited is {deposit_amount}")

#     def Check_balance(self):
#         print(f"current balance:{self.__balance}")



# ob = Account("eshwar",5000)
# ob.Check_balance()
# ob.Withdraw(2500)
# ob.Check_balance()
# ob.Deposit(2500)
# ob.Check_balance()
# ob.Deposit(1000)
# ob.Withdraw(6000)
# ob.Check_balance()
#####################################################################################################################

# class Eshwar:
#     ab = 20
#     cd = 10
#     def __init__(self):
#         self.name = "virat"
#         self.address = "medchal"

#     def info(self):                 #-->instance method
#         print(f"{self.name} {self.address}")

#     @classmethod                    #-->class method
#     def data(cls):
#         print(f"{cls.ab} {cls.cd}")

#     @staticmethod                   #-->static method
#     def war():
#         print("hello")
    
# ob = Eshwar()
# print(ob.name)      #-->through class we can acess class variables
# print(Eshwar.name)  #-->through class we cant access instance method variables
# print(ob.ab)        #-->through object we can acccess everything
# ob.info()           #-->we can access instance method with object
# Eshwar.info()       #-->we cant access instace method with class
# ob.data()           #-->we can access class method with aobject
# Eshwar.data()       #-->we can access class method with class
# ob.war()            #-->we can access static method with object 
# Eshwar.war()        #-->we can access static method with class



# num = int(input("enter a number :"))
# count = 0
# for i in range(1,num+1):
#     if(num%i==0):
#         count+=1
# if(count==2):
#     print(num,"is prime")
# else:
#     print(num,"is not a prime number")

# num = int(input("enter a number :"))
# for i in range(2,num):
#     if(num%i==0):
#          print(num,"is not a prime number")
#          break
# else:
#     print(num,"is a prime number")


# class Details:
#     def __init__(self,name,age,balance):
#         self.name = name
#         self.age = age
#         self.__balance = balance

#     def Info(self):
#         print(f"my name is {self.name} and i am {self.age} of age")

#     def Bal(self):
#         print({self.__balance})
        
# op = Details("eshwar",21,50000)
# op.Info()
# print(op.__balance)

    