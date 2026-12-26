#to perform mathmethical operation use numpy
import numpy as np
#to plot graph use matplotlib of pyplot
import matplotlib.pyplot as plt
#importing mathmatical formula y=mx+c using LinearRegression model
#suppose we have 10 records , 7records for training and 3 records for testing purpose
from sklearn.linear_model import LinearRegression
#use readymeddy methods train_test_split for training and testing the model
from sklearn.model_selection import train_test_split
# Features (input)
X = np.array([1,2,3,4,5,6]).reshape(-1,1)
# print(X)
#label (output)
y = np.array([3,5,7,9,11,13])
#Training data [1,3,4,6] Testing[2,5] if want the same sample data again than we need to pass the random_state=42
#there is no speciality for the 42 for AI Engineer the number is 42
X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.33,random_state=42)
print("X_train,X_test",X_train,X_test)
print("y_train,y_test",y_train,y_test)
# train ---
# model = LinearRegression()
# model.fit(X_train,y_train)
#
# y_pred = model.predict(X_test)
# print("Actula Salary :",y_test)
# print("Predicted Salary :",y_pred)
#
# new_sal = model.predict([[7]])
#plt.scatter(X,y,color="blue")
#plt.plot(X,y,color="red")
#plt.show()
# plt.plot(X,y,color="red")
# plt.show()
# plt.show()




