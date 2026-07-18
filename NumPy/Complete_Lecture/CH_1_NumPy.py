import numpy as np
x = np.array([1, 2, 3, 4, 5])
print('Creating a NumPy array:')
print(x)
print('Type of the array:')
print(type(x))
y = [6, 7, 8, 9, 10]
print('Creating a Python list:')
print(y)
print('Type of the list:')
print(type(y))

z = np.array(y)
print('Converting the Python list to a NumPy array:')
print(z)
print('Type of the converted array:')
print(type(z))

# creating an array of zeros
zeros_array = np.zeros((3, 4))
print('Array of zeros:')
print(zeros_array)
print('Shape of the zeros array:')
print(zeros_array.shape)

# creating an array of ones
ones_array = np.ones((2, 5))
print('Array of ones:')
print(ones_array)
print('Shape of the ones array:')
print(ones_array.shape)

# creating an array with random values
random_array = np.random.rand(3, 3)
print('Array with random values:')
print(random_array)
print('Shape of the random array:')
print(random_array.shape)

# creating an array filled with a specific value
filled_array = np.full((4, 4), 7)
print('Array filled with a specific value:')
print(filled_array)

# creating identity matrix
identity_matrix = np.eye(5)
print('Identity matrix:')
print(identity_matrix)

#creating sequence of numbers
sequence_array = np.arange(0, 10, 2)
print('Sequence of numbers:')
print(sequence_array)

