import pandas as pd

# Dataset 1: Employees
employees_data = {
    'emp_id': [101, 102, 103, 104, 105],
    'name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva'],
    'dept_id': [1, 2, 5, 3, None],  # Eva doesn't have a department yet
    'salary': [70000, 80000, 65000, 90000, 50000]
}
df_employees = pd.DataFrame(employees_data)

# Dataset 2: Departments
departments_data = {
    'dept_id': [1, 2, 4],  # Note: Department 3 (David's) is missing, and Dept 4 has no employees yet
    'dept_name': ['HR', 'Engineering', 'Marketing'],
    'location': ['New York', 'San Francisco', 'Chicago']
}
df_departments = pd.DataFrame(departments_data)

print("--- Employees DataFrame ---")
print(df_employees)
print("\n--- Departments DataFrame ---")
print(df_departments)

inner_merge = pd.merge(df_employees, df_departments, on='dept_id', how='inner') # Inner merge will only include rows with matching dept_id in both DataFrames
print("\n--- Inner Merge DataFrame ---")
print(inner_merge)

outer_merge = pd.merge(df_employees, df_departments, on='dept_id', how='outer') # Outer merge will include all rows from both DataFrames, filling in NaN for missing matches
print("\n--- Outer Merge DataFrame ---")
print(outer_merge)

right_merge = pd.merge(df_employees, df_departments, on='dept_id', how='right') # Right merge will include all rows from the right DataFrame (departments) and matching rows from the left DataFrame (employees)
print("\n--- Right Merge DataFrame ---")
print(right_merge)

left_merge = pd.merge(df_employees, df_departments, on='dept_id', how='left') # Left merge will include all rows from the left DataFrame (employees) and matching rows from the right DataFrame (departments)
print("\n--- Left Merge DataFrame ---") 
print(left_merge)

cross_merge = pd.merge(df_employees, df_departments, how='cross') # Cross merge will create a Cartesian product of both DataFrames
print("\n--- Cross Merge DataFrame ---")
print(cross_merge)
