import pandas as pd
df = pd.read_csv('employes.csv', encoding='latin1')
print(df.info())
data = {
    'Name': ['siyal', 'hisham', 'asim', 'zubair'],
    'Age': [20, 19, 18, 18],
    'address' : ['Peshawar', 'Peshawar', 'Lahore', 'Karachi'],
}
df_data = pd.DataFrame(data)
print(df_data.info())
