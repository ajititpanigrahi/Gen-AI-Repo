# Seaborn is a Python library for drawing statistical charts. It is built on top of Matplotlib and works directly with Pandas tables,
# so you get good-looking charts with little code.
# Why it is used in machine learning: before training a model, you need to understand your data.
# Seaborn helps you see patterns, outliers and relationships.
#pip install seaborn
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np


# Tips is a small practice dataset that Seaborn can load for you.
# It records restaurant bills and the tips customers left, with 244 rows (one per bill) and 7 columns.
# df = sns.load_dataset("tips") #tips is dataset available in google
# print(df.head())
# sns.lineplot(x="day",y="total_bill",data=df)
# plt.show()

# print(sns.get_dataset_names())
#it will provide list of dataset available in the google
#['anagrams', 'anscombe', 'attention', 'brain_networks', 'car_crashes', 'diamonds', 'dots', 'dowjones', 'exercise', 'flights', 'fmri', 'geyser',
# 'glue', 'healthexp', 'iris', 'mpg', 'penguins', 'planets', 'seaice', 'taxis', 'tips', 'titanic']


# data = pd.DataFrame({
#     "Month":["Jan","Feb","Mar","April"],
#     "Marks":[70,75,80,90]
# })
# sns.lineplot(x="Month",y="Marks",data=data)
# plt.show()

# data = pd.DataFrame({
#     "Subject":["Sub1","Sub2","Sub3","Sub4","Sub5"],
#     "Marks":[80,85,90,95,90]
# })
# sns.barplot(x="Subject",y="Marks",data=data)
# plt.show()

# data = pd.DataFrame({
#     "Hours":[1,2,3,4,5],
#     "Marks":[50,60,70,80,90]
# })
# sns.scatterplot(x="Hours",y="Marks",data=data)
# plt.show()

# data = np.random.randint(40,100,100) #starting number 40 ending number 100 how many numbers required 100
# sns.histplot(data,bins=10) #numbers of bins created 10
# plt.show()

# data = pd.DataFrame({
#     "Math":[80,90,70],
#     "Science":[85,88,72],
#     "English":[75,92,68]
# })
# sns.heatmap(data,annot=True,cmap="YlGnBu")
#heatmap represent data in colorfull table,camp is used to color code combinations
#here Y stands for yellow,G stands for Green,B stands for Blue
# plt.show()

# data = pd.DataFrame({
#     "Class":["A","A","A","B","B","B"],
#     "Marks":[70,80,90,60,80,85]
# })
# sns.boxplot(x="Class",y="Marks",data=data)
# plt.show()