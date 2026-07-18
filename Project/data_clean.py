import pandas as pd
import numpy as np

# loading dataset
df = pd.read_csv('employees.csv')
print(df.head())

# checking for missing values
print('\nMissing values in each column:')
print(df.isnull().sum())

print('\nFilling missing values...')
# FIXED: Removed inplace=True and fixed case-sensitivity for column names
df['Salary'] = df['Salary'].fillna(df['Salary'].mean())
df['Perf_rating'] = df['Perf_rating'].fillna(df['Perf_rating'].mode()[0])
df['Exp_Year'] = df['Exp_Year'].fillna(df['Exp_Year'].median())

# FIXED: Removed inplace=True to prevent df from becoming None
df = df.replace([np.inf, -np.inf], np.nan)

# FIXED: Select only numeric columns when calculating mean to avoid modern Pandas errors
numeric_cols = df.select_dtypes(include=[np.number]).columns
df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].mean())

# remove duplicates
df.drop_duplicates(inplace=True)

# replace negative values 
df['Salary'] = np.where(df['Salary'] < 0, df['Salary'].mean(), df['Salary'])

# handling threshold values (Outliers)
salary_mean = df['Salary'].mean()
salary_std = df['Salary'].std()
lower_bound = salary_mean - (3 * salary_std)
upper_bound = salary_mean + (3 * salary_std)

# remove rows where salary is too high or too low
df = df[(df['Salary'] >= lower_bound) & (df['Salary'] <= upper_bound)]

# Save the clean data
df.to_csv('Cleaned_employees_data.csv', index=False)

print('\nData cleaning completed. Here is the cleaned dataset:')
print(df.head(10))