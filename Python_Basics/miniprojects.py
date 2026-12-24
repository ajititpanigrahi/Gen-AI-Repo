import pandas as pd
df = pd.read_excel("sales.xlsx")
df["Total"] = df["Quantity"] * df["Price"]
daily_sales = df.groupby("Date")["Total"].sum()
# print(daily_sales)
best_product = df.groupby("Product")["Quantity"].sum().idxmin()
print(best_product)
monthly_rev = df["Total"].sum()
# print(df)
print(monthly_rev)


# import pandas as pd
# df = pd.read_excel("attendance.xlsx")
# df["Attendance%"] = (df["Present"] / df["Total_Classes"]) * 100
# print(df)
#output
# RollNo  Name  Total_Classes  Present  Attendance%
# 0     101  Std1            100       90         90.0
# 1     102  Std2            100       60         60.0
# low_attendance = df[df["Attendance%"]<75]
# print(low_attendance)
#output
#  RollNo  Name  Total_Classes  Present  Attendance%
# 1     102  Std2            100       60         60.0


# import pandas as pd
# df = pd.read_excel("transactions.xlsx")
# print(df)
#output
#    Date    Type    Category  Amount
# 0     1  Credit      Salary   50000
# 1     2   Debit        Food    2000
# 2     3  Credit      Salary  100000
# 3     4   Debit  Travelling   10000

# credits = df[df["Type"] == "Credit"]["Amount"].sum()
# print(credits) #150000
#
#
# debits = df[df["Type"] == "Debit"]["Amount"].sum()
# print(debits) #12000
#
# balance = credits - debits
# print(balance) #138000

# highest_expenses = df[df["Type"] == "Debit"].groupby("Category").sum().idxmin()
# highest_expenses = df[df["Type"] == "Debit"].groupby("Category").sum()
# print(highest_expenses)