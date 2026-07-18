import pandas as pd
data = {
    'Name': ['siyal', 'hisham', 'asim', 'zubair', 'adnan', 'akil', 'amir', 'hazrat', None],
    'Age': [20, 19, 18, 18, None, 21, 20, 22, None],
    'address' : ['Peshawar', 'Peshawar', 'Lahore', 'Karachi', 'Islamabad', 'Rawalpindi', 'Faisalabad', 'Lahore', None],
    'Salary' : [90000, 40000, None, 20000, 60000, 70000, 80000, 40000, None],
    'Performance score' : [90, None, 70, 60, 50, 40, 30, 20, None]
}
df = pd.DataFrame(data)
print(df)

print('''syntax for summary statistics is as follows:
    1. df.describe() - provides a quick overview of the central tendency, dispersion, and shape of the dataset's distribution
    2. df['column_name'].mean() - calculates the mean of a specific column
    3. df['column_name'].median() - calculates the median of a specific column
    4. df['column_name'].mode() - calculates the mode of a specific column
    5. df['column_name'].std() - calculates the standard deviation of a specific column
    6. df['column_name'].var() - calculates the variance of a specific column
    7. df['column_name'].min() - finds the minimum value in a specific column
    8. df['column_name'].max() - finds the maximum value in a specific column
    9. df['column_name'].sum() - calculates the sum of all values in a specific column
    10. df['column_name'].count() - counts the number of non-null values in a specific column''')

print('Summary Statistics:')
print(df.describe())

print('Mean of Age:', df['Age'].mean())
print('Median of Age:', df['Age'].median())
print('Mode of Age:', df['Age'].mode().iloc[0] if not df['Age'].mode().empty else None)
print('Standard Deviation of Age:', df['Age'].std())
print('Variance of Age:', df['Age'].var())
print('Minimum of Age:', df['Age'].min())
print('Maximum of Age:', df['Age'].max())
print('Sum of Age:', df['Age'].sum())
print('Count of Age:', df['Age'].count())
