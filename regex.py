import re
# regex =r"hello"
# ip = "hello world"
# a = re.match(regex,ip)
# print(a) 

# regex =r"hello"
# ip = "hey hello world "
# a = re.search(regex,ip)
# print(a) 

# regex =r"hello"
# ip = "hello world hello hey hello"
# a = re.findall(regex,ip)
# print(a) 

# regex =r"hello"
# ip = "hello world hello hello"
# a = re.search(regex,ip)
# # print(a) 
# if(a):
#     print('valid input')
# else:
#     print('please provide valid')


# . #
# regex=r'a.b' #--> 1 and last should be same remaing as ur wish if we give 3 it checks for 3 chars only
# op = re.match(regex,"a&b")
# print(op)

# ^ #
# regex=r"^abc|ABC"     #-->should starts with only abc and also it is case sensitive both should be same
# op = re.match(regex,'ABCeshwar')
# print(op)

# $ # #-->should ends with these
# regex=r"abc|ABC$"
# op = re.search(regex,'qweABC')
# if(op):
#     print('valid input')
# else:
#     print('invalid input')

# \d #
#-->any kind of digits

# regex = r"^abc|ABC\d+$"
# op = re.match(regex,'ABC123')
# print(op)

# [] # -->can contain multiple from a-z A-Z 1-100
# regex = r"[a-eA-F1-10]"
# ip = '0 12'
# op = re.search(regex,ip)
# if(op):
#     print('valid')
# else:
#     print('invalid')

# regex = r"(a-f)"        #-->i/p should contain this format
# ip = "cdea-fdsddsd"
# op = re.search(regex,ip)
# if(op):
#     print('valid')
# else:
#     print('invalid')

# regex = r"(virat)"        #-->i/p should contain this chars
# ip = "best cricketer award goes to Mr. virat kohli"
# op = re.search(regex,ip)
# if(op):
#     print('valid')
# else:
#     print('invalid')

# {} #
# {5}-->min len exactly 5
# {5,}-->min five max ur wish
# {5,10}-->min 5 max 10

# pancard #
# 5->upper case
# 4->numbers
# 1->upper case

# regex = r"^[A-Z]{5}[0-9]{4}[A-Z]{1}$"
# ip1 = "AGCPE7164P"
# ip2 = "ABCDE1234F"
# ip3 = "12CPERQWEE"
# op = re.search(regex,ip2)
# if(op):
#     print('valid')
# else:
#     print('invalid')

# indian number #
# "^(91)[6-9]{1}[0-9]{9}$""
# regex = r"^(\+91)\s[6-9]{1}[0-9]{9}$"    #\s white space
# op = re.search(regex,"+91 8919317381")
# if(op):
#     print('valid')
# else:
#     print('invalid')

 
# regex = r"^[1-9]{1}[0-9]{5}$"
# op = re.search(regex,"501401")
# if(op):
#     print('valid')
# else:
#     print('invalid')

# dob 2003-10-22 #
# regex = r"([0-9]{4}-[0-12]{2}-[0-31]{2})"
# op = re.search(regex,"2003-10-22")
# if(op):
#     print('valid')
# else:
#     print('invalid') 