# Handling Missing Values in numpy arrays using np.nan(), np.isnan(), and np.nanmean()
# nan() is a special floating-point value that represents "Not a Number". It is used to indicate missing or undefined values in numpy arrays.
# np.isnan() is a function that checks if a value is NaN and returns a boolean array indicating which values are NaN.
# np.nanmean() is a function that calculates the mean of an array while ignoring any NaN values.
import numpy as np
arr = np.array([1, 2, np.nan, 4, 5, np.nan])
print("Original array:", arr)
print ("Is NaN:", np.isnan(arr))

# replacing NaN values with the number
# using np.nan_to_num() function
arr_rep = np.nan_to_num(arr, nan=10)
print("Array after replacing NaN values:", arr_rep)

# np.isinf() is a function that checks if a value is infinite and returns a boolean array indicating which values are infinite.
arr_inf = np.array([1, 2, np.inf, 4, -np.inf])
print("Original array with infinite values:", arr_inf)
print("Is Infinite:", np.isinf(arr_inf))
cleaned_arr = np.nan_to_num(arr_inf, posinf=100, neginf=-100)
print("Array after replacing infinite values:", cleaned_arr)

# np.nanmean() is a function that calculates the mean of an array while ignoring any NaN values.
mean_value = np.nanmean(arr)
print("Original array:", arr)
print("Mean value (ignoring NaN):", mean_value)