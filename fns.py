# def virat():
#     print('rcb')
# print(type(virat))

# a = 'virat'
# print(a)

# a fn can be called as object
# we can give fn as a value to a variable
# we can also use a fn in a data structure(list,tuple,set,dict)
# we can pass fn 1 as a parameter in  fn2 
# we can pass fn 1 as a argument in  fn2 
# we can return one fn using another fn

        #HIGHER ORDER FUNCTION#
# IF A FN TAKES ANOTHER FN AS AN ARGUMENT OR RETURNS ANOTHER FN IT
#  IS CALLED HIGHER ORDER FN

        #CALLBACK FUNCTION#
#THE FN WHICH WE PASSS AS A PARAMETER INTO ANOTHER FN IT IS CALLED CALLBACK FN

# def add(a,b):
#     sum=a+b
#     return sum

# def sub(a,b):
#     s=a-b
#     return s

# add=lambda a,b:a+b
# sub=lambda a,b:a-b


# def cal(fun,a,b):
#     o=fun(a,b)
#     return o

# print(cal(lambda a,b:a+b,5,8))
# print(cal(lambda a,b:a-b,9,5))


# def sq(x):
#     return x**2

# def cube(x):
#     return x**3

# def process(fun,li):
#     result=[]
#     for i in li:
#         op=fun(i)
#         result.append(op)
#     print(result)

# process(sq,[1,2,3,4])
# process(cube,[1,2,3,4])

# def sq(x):
#     return x**2

# def cube(x):
#     return x**3

# def process(fun,li):
#     result=[]
#     for i in li:
#         op=fun(i)
#         result.append(op)
#         return result

# op1=map(lambda x:x**2,[1,2,3,4])
# op2=map(lambda x:x**3,[1,2,3,4])
# print(list(op1))
# print(list(op2))

    
#here the process fn is iterating every element in the list and calling the fn for every element

# ip=['sita','ram']
# op1=map(lambda x:'hi-'+x,ip)
# print(list(op1))

