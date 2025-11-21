# from abc import ABC,abstractmethod

# class Polygon(ABC):
#     @abstractmethod
#     def area(self):
#         pass

#     @abstractmethod
#     def perimeter(self):
#         pass

# class Rectangle(Polygon):
#     def __init__(self,length,breadth):
#         self.length = length
#         self.breadth = breadth
    
#     def area(self):
#         print(self.length*self.breadth)

#     def perimeter(self):
#         print(2*(self.length+self.breadth))

# class Square(Polygon):
#     def __init__(self,side):
#         self.side = side

#     def area(self):
#         print(self.side**2)

#     def perimeter(self):
#         print(4*self.side)

# op1 = Rectangle(2,3)
# op1.area()
# op1.perimeter()

# op2 = Square(5)
# op2.area()
# op2.perimeter()

from abc import ABC,abstractmethod

class Angle(ABC):
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass

class Triangle(Angle):
    def __init__(self,a,b,c):
        self.a=a
        self.b=b
        self.c=c

    def area(self):
        print(1/2*self.b*self.c)

    def perimeter(self):
        print(self.a+self.b+self.c)

op = Triangle(2,4,6)
op.area()        
