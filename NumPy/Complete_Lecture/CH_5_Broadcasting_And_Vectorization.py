# Broadcasting is a powerful mechanism that allows NumPy to work with arrays of different shapes during arithmetic operations.
# Without using loops, we can perform operations on arrays of different sizes and shapes, and NumPy will automatically "broadcast" the smaller array across the larger one to make their shapes compatible.
# The smaller array is "broadcast" across the larger array so that they have compatible shapes.
'''
print("Simple method without broadcasting:")
prices = [100, 200, 300]
discount = 10 # 10% discount
for price in prices:
    discounted_price = price * (1 - discount / 100)
    print(discounted_price)
'''
print("\nUsing broadcasting:")
import numpy as np
prices = np.array([100, 200, 300])
discount = 10 # 10% discount
discounted_prices = prices * (1 - discount / 100)
print(discounted_prices)

# Operation 1: Array + Scalar (1D)
print("\nOperation 1: Array + Scalar (1D)")
array_1d = np.array([1, 2, 3])
scalar = 5
result = array_1d + scalar
print(result)
result2 = array_1d * scalar
print(result2)

# Operation 2: 2D Array + 1D Array:
print("\nOperation 2: 2D Array + 1D Array")
array_2d = np.array([[1, 2, 3], [4, 5, 6]])
array_1d = np.array([10, 20, 30])
result = array_2d + array_1d
print(result)

# Operation 3: 2D Array (Column) + 2D Array (Row):
print("\nOperation 3: 2D Array (Column) + 2D Array (Row)")
array_2d_col = np.array([[1], [2], [3]])  # Shape: (3, 1)
array_2d_row = np.array([[10, 20, 30]])   # Shape: (1, 3)
result = array_2d_col + array_2d_row
print(result)

# Vectorization is the process of performing operations on entire arrays rather than individual elements, which can lead to more efficient and faster code.
# By using vectorized operations, we can take advantage of NumPy's optimized C and Fortran code under the hood,
#  which can significantly improve performance compared to using loops.
print("\nWithout Vectorization:")
list1 = [1, 2, 3, 4, 5]
list2 = [10, 20, 30, 40, 50]
result = [a + b for a, b in zip(list1, list2)]
print(result)

print("\nWith Vectorization:")
array1 = np.array([1, 2, 3, 4, 5])
array2 = np.array([10, 20, 30, 40, 50])
result = array1 + array2
print(result)

print("\n Multiplying array by a scalar:")
multiplied_array = array1 * 2
print(multiplied_array)