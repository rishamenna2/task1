
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df=sns.load_dataset("tips")
print("STRUCTURE OD DATASET")
print(df.head(5))
print("___________________________________")
print(df.info())
print("___________________________________")
print(df.columns)
print("___________________________________")
print(df.shape)
print("___________________________________")
print(df.describe())
print("___________________________________")


print("DATA ISSUES")
print("nulls are",df.isnull().sum())
print("___________________________________")
print("duplicate values are",df.duplicated().sum())
print("___________________________________")



sns.scatterplot(x="total_bill",y="tip",data=df,hue="smoker")
plt.show()
#insight:positive correlation between bill,tip,there is outliers(higher outlier->smoker)
#there is more consistency->non smokers 
#high variance(at higher bill amounts,the tip become inconsistent)

sns.boxplot(x="day",y="tip",data=df)
plt.show()
#insight:highest outliers are on saturday,wider spread(high variance)on sunday,higher median->sunday
#least variance->friday


sns.boxplot(y="total_bill",data=df)
plt.show()#to detect outlier

sns.countplot(x="smoker",data=df)
plt.show()#there is slight imbalance(the majority of the customers are non-smokers)

print(df["smoker"].value_counts())

sns.countplot(x="sex",data=df)
plt.show()#there is imbalance(the majority of the customers are male)

print(df["sex"].value_counts())














