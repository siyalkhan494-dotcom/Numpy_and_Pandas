'''
1. select specific column
2. filter rows
3. combine multiple conditions
square brackets are used to select specific column and filter rows
filtering rows is done using boolean indexing 

selecting columns
subset = df['column name']
subset = df['column1', 'column2'. ....]

conditions
subset = df[df['salary'] > 50000]
subset = df[(df['salary'] > 50000) & (df['age'] > 20)]
'''
import pandas as pd
data = {
    'Name': ['siyal', 'hisham', 'asim', 'zubair', 'adnan', 'akil', 'amir', 'hazrat'],
    'Age': [20, 19, 18, 18, 20, 21, 20, 22],
    'address' : ['Peshawar', 'Peshawar', 'Lahore', 'Karachi', 'Islamabad', 'Rawalpindi', 'Faisalabad', 'Lahore'],
    'Salary' : [90000, 40000, 30000, 20000, 60000, 70000, 80000, 40000],
    'Performance score' : [90, 80, 70, 60, 50, 40, 30, 20]
}
df = pd.DataFrame(data)
print(f'Simple DataFrame:\n{df}')

print ("selecting specific column")
subset = df[['Name', 'address']] 
print (subset)

# filtering rows
print ("filtering rows single condition") 
sub = df[df['Age'] > 20]
print (sub)

print ("filtering rows multiple conditions")
subb = df[(df['Age']>19) & (df['Salary']>50000) | (df['Performance score']>60)]
print(subb)

# subb2 = df[(df['Age']>19) | (df['Performance score']>80)]
# print(subb2)