import numpy as np
#addition operation on 1d-array
a = np.array([2,7,3])
print("sum is = ",a+2)
#subtraction operation on 1-d array
print("difference is = ",a-1)
#multiplication operation on 1-d array
print("product is = ",a*5)
#divison operation on 1-d array
print("division is = ",a/3)
#sorting function on 1-d array
print("sorted array = ",np.sort(a))
#zeroes and ones on 1-d array
print("zeros = ",np.zeros(2))
print("ones = ",np.ones(2))
#using arange() function on 1-d array
print("arranged order = ",np.arange(3,7))
#using slicing
print("sliced value = ",a[0:2])
#using index
print("index = ",a[0])
#using linspace() function on 1-d array
print("linspace = ",np.linspace(2,7,1))