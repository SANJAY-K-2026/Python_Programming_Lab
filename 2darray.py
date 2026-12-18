import numpy as np
#addition operation on 2-d-array
a = np.array([[2,7,3],[9,8,4]])
print("sum is = ",a+2)
#subtraction operation on 2-d array
print("difference is = ",a-1)
#multiplication operation on 2-d array
print("product is = ",a*5)
#divison operation on 2-d array
print("division is = ",a/3)
#sorting function on 2-d array
print("sorted array = ",np.sort(a))
#zeroes and ones on 2-d array
print("zeros = ",np.zeros(2))
print("ones = ",np.ones(2))
#using arange() function on 2-d array
print("arranged order = ",np.arange(2,9))
#using slicing
print("sliced value = ",a[0:2])
#using index
print("index = ",a[0])
#using linspace() function on 2-d array
print("linspace = ",np.linspace(2,7,1))
print("linspace 2 = ",np.linspace(9,8,4))