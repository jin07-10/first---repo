import pandas as pd 
df = pd.read_csv('train.csv') 
print(df.isnull().sum()) 
print(df.groupby('Sex')['Survived'].mean()) 
