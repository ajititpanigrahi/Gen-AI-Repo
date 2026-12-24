# pandas
# ******
#     Data Analysis
#     Data Cleaning
#     Data manipulation
#     Working with tabular data (Ex. Excel Sheet / CSV FIle)
#
#     pip install pandas
#     pip install openpyxl (for reading and writing xls file)

import pandas as pd

#read xlsx , it will return data , we need to catch data
# df = pd.read_excel("Students.xlsx")
# print(df)
#    ID  Name  Marks
# 0   1  Std1     85
# 1   2  Std2     90
# 2   3  Std3     78

# df = df[df["Marks"]>80] #filter the data who got more than 80 , here df is the temp variable , we are doing manupulations on temp variables i.e. df
# df["Grade"] = "A++" #Grade is column added if marks greater than 80
# print(df)
# df.to_excel("top1.xlsx",index=False)
# res = pd.read_excel("top1.xlsx")
# print(res)



# data = {
#     "ID" : [1,2,3],
#     "Name" : ["Emp1","Emp2","Emp3"],
#     "Salary" : [10000,20000,30000]
# }

# df = pd.DataFrame(data)
# pd.read_excel("output.xlsx")
# print(df)
# df.to_excel("output.xlsx",index=False)
# print(df)
# df.to_excel("output1.xlsx",sheet_name="Employee",index=False)
# print(df)

# data = {
#     "Department" : ["IT","HR","IT","HR"],
#     "Salary" : [50000,40000,60000,45000]
# }
# df = pd.DataFrame(data)
# print(
#     df.groupby("Department")["Salary"].max()
# )
#output (Department wise max salary)
# Department
# HR    45000
# IT    60000
# Name: Salary, dtype: int64

# df = pd.read_csv("Book1.csv")
# print(df.sort_values("Marks",ascending=True))
#output
#    Name  Age  Marks
# 4  Std5   28     50
# 3  Std4   26     60
# 2  Std3   24     70
# 1  Std2   22     80
# 0  Std1   20     90
# # print(df)
# print(df.head())

# df["Pass"] = df["Marks"] > 70 #adding the column
# #delete the column Pass which we have added  axis = 1 represents column inplace=True means delete it permanently , axis = 0 represents row
# df.drop("Pass",axis=1,inplace=True)
# print(df)


# df.loc[0,"Marks"] = 99
# print(df)
#output (modified marks of 0th row to 99)
#    Name  Age  Marks
# 0  Std1   20     99
# 1  Std2   22     80
# 2  Std3   24     70
# 3  Std4   26     60
# 4  Std5   28     50


# df["Pass"] = df["Marks"] > 70
# print(df)
#output (Pass column added if condition satisfied True if not False
# Name  Age  Marks   Pass
# 0  Std1   20     90   True
# 1  Std2   22     80   True
# 2  Std3   24     70  False
# 3  Std4   26     60  False
# 4  Std5   28     50  False


# print(df[df["Age"]>25])
#output
#    Name  Age  Marks
# 3  Std4   26     60
# 4  Std5   28     50

# print(df)
# print(df.head()) #it will read all first 5 records
# print(df.tail()) #it will read all last 5 records
# print(df.shape) #(5, 3) it will display no of rows and columns
# print(df.columns) #Index(['Name', 'Age', 'Marks'], dtype='str') It will display name of the columns along with data type

# print(df.info()) #it will display the below output
#output
# <class 'pandas.DataFrame'>
# RangeIndex: 5 entries, 0 to 4
# Data columns (total 3 columns):
#  #   Column  Non-Null Count  Dtype
# ---  ------  --------------  -----
#  0   Name    5 non-null      str
#  1   Age     5 non-null      int64
#  2   Marks   5 non-null      int64
# dtypes: int64(2), str(1)
# memory usage: 252.0 bytes
# None

# print(df.describe()) #it will display statistics
# output
#              Age      Marks
# count   5.000000   5.000000
# mean   24.000000  70.000000
# std     3.162278  15.811388
# min    20.000000  50.000000
# 25%    22.000000  60.000000
# 50%    24.000000  70.000000
# 75%    26.000000  80.000000
# max    28.000000  90.000000

# print(df["Name"]) # it will print 1 column
# print(df[["Age","Marks"]]) # it will print 2 column
#output
#   Age  Marks
# 0   20     90
# 1   22     80
# 2   24     70
# 3   26     60
# 4   28     50

# print(df.loc[1]) #location based output label based
#output
# Name     Std2
# Age        22
# Marks      80
# Name: 1, dtype: object

# print(df.iloc[1]["Age"]) #position based output
# df.index=[101,102,103,104,105]
# print(df)
#output
#    Name  Age  Marks
# 0  Std1   20     90
# 1  Std2   22     80
# 2  Std3   24     70
# 3  Std4   26     60
# 4  Std5   28     50

# data = {
#     "Name" : ["Emp1","Emp2","Emp3"],
#     "Age" : [25,30,35],
#     "Salary" : [50000,60000,70000]
# }
# df = pd.DataFrame(data) #(dataframe means rows and columns like excel-sheet)
# print(df)

#output
#    Name  Age  Salary
# 0  Emp1   25   50000
# 1  Emp2   30   60000
# 2  Emp3   35   70000


# data = [10,20,30,40]
# res = pd.Series(data)
# print(res)
# print(pd.__version__) # 3.1.2
#output (left side indexes and right side values)
# 0    10
# 1    20
# 2    30
# 3    40
# dtype: int64
