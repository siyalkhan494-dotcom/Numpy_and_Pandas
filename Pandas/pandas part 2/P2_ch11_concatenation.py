# Concatenation in Pandas 
# vertical concatenation and horizontal concatenation
import pandas as pd

# Dataset 1: New York Office Employees
df_branch_A = pd.DataFrame({
    'emp_id': [101, 102, 103],
    'name': ['Alice', 'Bob', 'Charlie'],
    'role': ['Developer', 'Designer', 'Manager'],
    'salary': [85000, 75000, 95000]
})

# Dataset 2: London Office Employees
# Notice 'salary' is missing here, and we have 'hourly_rate' instead to make it challenging!
df_branch_B = pd.DataFrame({
    'emp_id': [201, 202],
    'name': ['David', 'Emma'],
    'role': ['Developer', 'Analyst'],
    'hourly_rate': [45, 40] 
})

print("--- Branch A ---")
print(df_branch_A)
print("\n--- Branch B ---")
print(df_branch_B)

# Vertical Concatenation: axis=0 means vertical concatenation (stacking rows)
df_vertical_concat = pd.concat([df_branch_A, df_branch_B], axis=0, ignore_index=True)
print("\n--- Vertical Concatenation ---")
print(df_vertical_concat)

# horizontal Concatenation: axis=1 means horizontal concatenation (adding columns)
df_horizontal_concat = pd.concat([df_branch_A, df_branch_B], axis=1, ignore_index=True)
print("\n--- Horizontal Concatenation ---")
print(df_horizontal_concat)