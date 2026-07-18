import pandas as pd
# read the CSV file into a DataFrame
# df = pd.read_csv('employes.csv')
# print(df) # it works
# With encoding='utf-8' or 'latin1'
# encoding is important when reading CSV files that contain special characters or non-ASCII text. 
# If you encounter issues with reading the file, you can specify the encoding parameter in the read_csv function. 
# For example:
df = pd.read_csv('employes.csv', encoding='latin1')  
print(df)
# dff = pd.read_excel('data.xls')
# print(dff)
# dataframe = pd.DataFrame(data)
data = {
    'Name': ['siyal', 'hisham', 'asim', 'zubair'],
    'Age': [20, 19, 18, 18],
    'address' : ['Peshawar', 'Peshawar', 'Lahore', 'Karachi'],
}
df = pd.DataFrame(data)
# print(df)
# rmoving index column from the DataFrame
# convert the DataFrame to a CSV file without the index column
# df.to_csv('output.csv', index=False)
