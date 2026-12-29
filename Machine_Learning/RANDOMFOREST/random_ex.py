import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import LabelEncoder

#Randomforest is combination of multiple trees
#Randomforest is better than Decisiontree , DecisionTree may not give appropriate answer
# if want more data set we can search from google Weather data set for datascience it will provided by Kaggle company
#here we have taken 3 features , if we want we can take 4th features also
#if we have 10 samples and without suffling , we need to take as it is at the time we will go for Decision Tree
#if we want to convert into multiple subdata sets , because more accuracy is required , i.e. from dataset1 take result, dataset2 take result ... etc
#and calculate the final result than go for RandomForest
# RandomForest is suggested , Decision probality is not accurate

data = {
    "Outlook": ["Sunny","Sunny","Overcast","Rain","Rain","Rain","Overcast","Sunny"],   
    "Temperature":["Hot","Hot","Hot","Mild","Cool","Cool","Mild","Hot"],
    "Humidity":["High","High","High","High","Normal","Normal","Normal","High"],
    "Play":["No","No","Yes","Yes","Yes","No","Yes","No"]
}

df = pd.DataFrame(data) #arrange data in rows and columns

# print(df)
#     Outlook Temperature Humidity Play
# 0     Sunny         Hot     High   No
# 1     Sunny         Hot     High   No
# 2  Overcast         Hot     High  Yes
# 3      Rain        Mild     High  Yes
# 4      Rain        Cool   Normal  Yes
# 5      Rain        Cool   Normal   No
# 6  Overcast        Mild   Normal  Yes
# 7     Sunny         Hot     High   No

#create object to LabelEncoder()
#to convert to equal number we have LabelEncoder()
le = LabelEncoder()

for column in df.columns:
    df[column] = le.fit_transform(df[column])

X = df.drop("Play",axis=1)
#encoded data output
# print(X)
#    Outlook  Temperature  Humidity
# 0        2            1         0
# 1        2            1         0
# 2        0            1         0
# 3        1            2         0
# 4        1            0         1
# 5        1            0         1
# 6        0            2         1
# 7        2            1         0

y = df["Play"]
# print(y) # 0

#created object to DecisionTreeClassifier and pass cirterion as entropy
#
model = DecisionTreeClassifier(criterion="entropy")
#To train the model
model.fit(X,y)

#predict the result
res = model.predict([[0,0,0]])
print(res[0]) #0 means not play


