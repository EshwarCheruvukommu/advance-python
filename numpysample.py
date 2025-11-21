import numpy as np
# import time

# start = time.time()
# for i in range(100000):
#     i*2
# print('time taken',time.time()-start)

# start=time.time()
# arr = np.arange(100000)*2
# print('numpy time',time.time()-start)


# print([1,2,3,4,5])

##########################################################################################################

                                        # NUMPY METHODS #

# 1.array():-
# arr1 = np.array((1,2,3,4,5))
# print(arr1)

# 2.arange():-
# print(np.arange(5000))
# print(np.arange(2,100,2))

# print(np.array([1,2]))  ---> 1d matrix
# print(np.array([[1,2],[3,4]])) --> 2d matrix


# 3.zeros():-
# print(np.zeros(3))
# print(np.zeros(9,dtype=int))
# print(np.zeros((3,3),dtype=int))

# 4.ones()-:
# print(np.ones((3,4),dtype=int))

# 5.linspace():-
# print(np.linspace(2,101,50))  #-->  (start,end,step=divides) divides into parts based on your requiement

# 6.sum():-
# print(np.sum([1,2,3,4,5]))

# 7.mean():-
# print(np.mean([1,2,3,4,5,6,7,8,9,10]))
# print(np.mean([[1,2]
#              ,[3,4],
#               [5,6]],
#               axis=1))

# 8.median():-
# print(np.median([1,2,3,4,5]))   #-->gives middle element of a list

# 9.shape():-
# a = np.array([[1,2,3],[4,5,6]])
# b = np.array([[
#     [1,2],
#     [3,4],
#     [5,6]
#     ]])
# print(np.shape(a))

# 10.ndim():-
# print(np.ndim(b))

# 11.reshape():-
# d = np.array([1,2,3,4,5,6,7,8,9,10,11,12])
# print(np.reshape(d,(2,6)))

# 12.flatten():-
# a = ([[1,2,3,4],[5,6,7,8],[9,10,11,12]])
# print(np.array(a).flatten())

# 13.concatenate():-
# a = np.array([[1,2],[5,6]])
# b = np.array([[3,4],[7,8]])
# print(np.concatenate((a,b),axis=1))

# 14.indexing():-
# a = np.array([1,2,3,4,5,6,7,8])
# print(np.where(a>5))
# print(np.where(a%2==0))

# print([1,2,3]*3)        -->scalar calcs
# print(np.array([1,2,3])*2)            ->vector calculations


# 15.unique():-
# a = np.unique([1,2,1,2,3,4,5,5,3])
# print(a)


# 16.dot(.):-

# 17.transpose():-
# print(np.transpose([[1,2],
#                     [3,4]]))

# 18.linalg.inverse():-

# print(np.linalg.inv([[1,2,3],[4,5,6],[7,8,9]]))


# 19.random():-
# print(np.random.rand(10))
# print(np.random.randint(1,2,20))

# 20.size():-
# print(np.array([1,2,3,4,5,6,7,8,9,10]).size)



