# Slicing and indexing in Python
import numpy as np
# indexing is used to access individual elements of an array
array_1d = np.array([10, 20, 30, 40, 50])
print('Indexing:')
print(array_1d[0])  # accessing the first element through index 0
print(array_1d[2])  # accessing the third element through positive index 2
print(array_1d[-1])  # accessing the last element through negative index -1
print(array_1d[-2])  # accessing the second-to-last element through negative index -2
# print(array_1d[5])  # this will raise an IndexError because index 5 is out of bounds beacuse the array has only 5 elements (index 0 to 4)

print('Slicing:')
# slicing is used to access a range of elements in an array
# slicing syntax: array[start:stop:step]
print(array_1d[1:4])  # slicing from index 1 to index 3 (stop index is exclusive)
print(array_1d[:3])  # slicing from the beginning to index 2 (start index is default to 0)
print(array_1d[2:5])  # slicing from index 2 to index 4
print(array_1d[::2])  # slicing with a step of 2 (accessing every second element)
print(array_1d[::-1])  # slicing with a negative step (reversing the array) 

# filtering data using boolean indexing
print('Filtering or Boolean Indexing:')
print(array_1d[array_1d > 25])  # filtering elements greater than 25
print(array_1d[array_1d % 20 == 0])  # filtering elements that are multiples of 20
print(array_1d[(array_1d > 15) & (array_1d < 45)])  # filtering elements between 15 and 45

# reshaping and  manipulating arrays helps to reshape arrays without changing their data (if dimensions match)
# reshape function is used to change the shape of an array
# We have to use reshape function to change the shape of an array without changing its data
print('Reshaping:')
array_2d = array_1d.reshape(5, 1)  # reshaping the 1D array to a 2D array with 5 rows and 1 column
print(array_2d)

# flatten function is used to convert a multi-dimensional array into a 1D array
# .ravel() is another function that can be used to flatten an array, but it returns a view of the original array whenever possible,
#  while flatten() always returns a copy of the data.
arr_2d = np.array([[1, 2, 3], 
                   [4, 5, 6]])
print('Flattening:')
print(arr_2d.ravel())  # flattening the 2D array to a 1D array using ravel()
print(arr_2d.flatten())  # flattening the 2D array to a 1D array using flatten()
# Difference between ravel() and flatten():
# ravel() returns a view of the original array whenever possible, while flatten() always returns a copy of the data.
# This means that if you modify the array returned by ravel(), it may affect the original array, 
# while modifying the array returned by flatten() will not affect the original array.

print("End of the chapter 3")