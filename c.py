import pandas as pd 
import matplotlib.pyplot as plt 
df = pd.read_csv('train.csv') 
df.groupby('Sex')['Survived'].mean().plot(kind = 'bar',color=['#e74c3c','#3498db']) 
plt.title('Survival Rate by Sex') 
plt.ylabel('Survival Rate') 
plt.savefig('survival.png') 
plt.show() 
