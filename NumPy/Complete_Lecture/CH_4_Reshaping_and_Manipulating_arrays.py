# Advance part of the NumPy tutorial: Reshaping and Manipulating arrays
# how to add, remove, stack, split, and transpose arrays in NumPy
import numpy as np
# np.insert() is used to insert values into an array at a specified index. syntax: np.insert(arr, index, values, axis=None)
arr = np.array([10, 20, 30, 40, 50])
print('Original array:')
print(arr)
new_arr = np.insert(arr, 2, 25)  # inserting 25 at index 2
print('Array after insertion:')
print(new_arr)

# insert in 2d array
arr_2d = np.array([[1, 2, 3], 
                   [4, 5, 6]])
#insert new row at index 1
new_arr_2d = np.insert(arr_2d, 1, [7, 8, 9], axis=0)  # inserting a new row at index 1
print('Array after insertion of a new row:')
print(new_arr_2d)

# Appending values to an array using np.append() function. syntax: np.append(arr, values, axis=None)
arr = np.array([10, 20, 30, 40, 50])
print('Original array:')
print(arr)
new_arr = np.append(arr, 60)  # appending 60 to the end of the array
print('Array after appending:')
print(new_arr)

# append in 2d array
arr_2d = np.array([[1, 2, 3], 
                   [4, 5, 6]])
# append new row at the end
new_arr_2d = np.append(arr_2d, [[7, 8, 9]], axis=0)  # appending a new row at the end
print('Array after appending a new row:')
print(new_arr_2d)


#concatenating arrays using np.concatenate() function. syntax: np.concatenate((arr1, arr2, ...), axis=0)
arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])
concatenated_arr = np.concatenate((arr1, arr2), axis=0)
print('Concatenated array:')
print(concatenated_arr)

# Removing values from an array using np.delete() function. syntax: np.delete(arr, index, axis=None)
arr = np.array([10, 20, 30, 40, 50])
print('Original array:')
print(arr)
new_arr = np.delete(arr, 2)  # deleting the element at index 2
print('Array after deletion:')
print(new_arr)  
# delete in 2d array
arr_2d = np.array([[1, 2, 3],
                   [4, 5, 6]])
new_arr_2d = np.delete(arr_2d, 1, axis=0)  # deleting the row at index 1
print('Array after deletion of a row:')
print(new_arr_2d)

# Stacking arrays using np.stack() function. syntax: np.stack((arr1, arr2, ...), axis=0)
# vstack() is used to stack arrays vertically (row-wise), while hstack() is used to stack arrays horizontally (column-wise).
arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])
stacked_arr = np.stack((arr1, arr2), axis=0)
print('Stacked array:')
print(stacked_arr)
# Stacking arrays horizontally
hstacked_arr = np.hstack((arr1, arr2))
print('Horizontally stacked array:')
print(hstacked_arr)
# Stacking arrays vertically
vstacked_arr = np.vstack((arr1, arr2))
print('Vertically stacked array:')
print(vstacked_arr)

# Splitting arrays using np.split() function. syntax: np.split(arr, indices_or_sections, axis=0)
# np.hsplit() is used to split arrays horizontally, while np.vsplit() is used to split arrays vertically.
arr = np.array([1, 2, 3, 4, 5,6])
split_arr = np.split(arr, 3)  # splitting the array into 3 equal parts
print('Split array:')
print(split_arr)
# Splitting arrays horizontally
arr_2d = np.array([[1, 2, 3, 4],
                   [5, 6, 7, 8]])
h_split_arr = np.hsplit(arr_2d, 2)  # splitting the array into 2 equal parts horizontally
print('Horizontally split array:')
print(h_split_arr)
# Splitting arrays vertically
v_split_arr = np.vsplit(arr_2d, 2)  # splitting the array into 2 equal parts vertically
print('Vertically split array:')
print(v_split_arr)