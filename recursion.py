# def openbox(n):
#     if n>1:
#         print(f"{n} opened")
#         openbox(n-1)
#     else:
#         print("gift found")
# openbox(5)

# def factorial(n):
#     fact=1
#     if n==0 or n==1:
#         return(fact)
#     else:
#         fact=n*factorial(n-1)
#         return(fact)
# print(factorial(5))

a = [1,2,3,[4,5,6,[1,2,3]],[7,8,9]]
sum = 0 
for i in a:
    if isinstance(i,list):
        for j in i:
            sum+=j

    else:
        sum+=i
print(sum)