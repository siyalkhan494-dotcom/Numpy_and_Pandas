import numpy as np
# shape function returns the dimensions of the array
array_2d = np.array([[1, 2, 3], 
                     [4, 5, 6]])
print(array_2d)
print('Shape of the array:')
print(array_2d.shape)

# size function returns the total number of elements in the array
print('Size of the array:')
print(array_2d.size)

# ndim function returns the number of dimensions of the array
print('Number of dimensions:')
print(array_2d.ndim)

# dtype function returns the data type of the elements in the array
print('Data type of the array:')
print(array_2d.dtype)

# astype function is used to change the data type of the array
array_float = array_2d.astype(float)

print('Array with float data type:')
print(array_float)
print('Data type of the array:')
print(array_float.dtype)

# operations on arrays
array_a = np.array([1, 2, 3])
array_b = np.array([4, 5, 6])
array_c = array_a + array_b
print('Element-wise addition of array_a and array_b:')
print(array_c)  

array_d = array_a * array_b
print('Element-wise multiplication of array_a and array_b:')
print(array_d)

print('Element-wise multiplication with a scalar:')
print(array_a * 2)  # element-wise multiplication with a scalar
print('Element-wise exponentiation:')
print(array_a ** 3)  # element-wise exponentiation
print('Element-wise square root:')
print(np.sqrt(array_a))  # element-wise square root
print('Sum of all elements in the array:')
print(np.sum(array_a))  # sum of all elements in the array
print('Mean of the elements in the array:')
print(np.mean(array_a))  # mean of the elements in the array
print('Maximum value in the array:')
print(np.max(array_a))  # maximum value in the array
print('Minimum value in the array:')
print(np.min(array_a))  # minimum value in the array
print('Standard deviation of the elements in the array:')
print(np.std(array_a))  # standard deviation of the elements in the array
print('Variance of the elements in the array:')
print(np.var(array_a))  # variance of the elements in the array
print('Element-wise addition with a scalar:')
print(array_a + 2)  # element-wise addition with a scalar   
print('Element-wise subtraction with a scalar:')
print(array_a - 1)  # element-wise subtraction with a scalar
print('Element-wise division with a scalar:')
print(array_a / 2)  # element-wise division with a scalar