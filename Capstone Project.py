import numpy as np 
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print(sns.get_dataset_names())
df = sns.load_dataset('penguins')
print(df.head(10))
print(df.describe())
print(df.describe(include='all'))

sns.heatmap(df.corr(numeric_only=True), annot=True )
plt.show()

df.select_dtypes(include=[np.number]).plot(kind='box', subplots=True, layout=(2,3), figsize=(8,13), sharex=False, sharey=False)
plt.show()

print(df.sex.value_counts())
print(df.island.value_counts())
print(df.species.value_counts())

sns.pairplot(data = df, hue = 'species')
plt.show()

sns.countplot(x='species', data=df)
plt.show()

sns.countplot(x='island', data=df)
plt.show()

sns.countplot(x='sex', data=df)
plt.show()  

