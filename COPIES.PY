# import copy
# a = {'user':
#      {'name':'eshwar',    ##--> shallow copy only works for nested objects
#       'age':22 },
#       "gender":'male'
#       }

# b = copy.copy(a)
# c = copy.copy(a)
# 
# c['user']['name']='virat'
# print(c)
# print(a)
# print(b)

# import copy
# original_list = [10, 20, ['A', 'B']]
# shallow_copy = copy.copy(original_list)
# shallow_copy[0] = 99
# shallow_copy[2][0] = 'X'
# print(f"Original List: {original_list}")
# print(f"Shallow Copy:  {shallow_copy}")

## deep copy ####

# import copy
# a = {'user':
#      {'name':'eshwar',    ##--> shallow copy only works for nested objects
#       'age':22 },
#       "gender":'male'
#       }

# b = copy.deepcopy(a)
# c = copy.deepcopy(a)

# c['user']['name']='virat'
# print(c)
# print(a)
# print(b)




