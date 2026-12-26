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

#Training data [1,3,4,6] Testing[2,5] if want the same sample data again again than we need to pass the random_state=42,100,0 and 10
#there is no speciality for the 42 for AI Engineer the number is 42,100,0 or 10
#out of 6 data one thrid is for testing i.e. is 33 percentage and 67 percentage is for training train_test_split will do this it is the one of the pre-definded method
X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.33,random_state=42)

# print("X_train",X_train)
# print("X_test",X_test)
# print("y_train,y_test",y_train,y_test)

# to train use the model object, don't pass test data, use train data
model = LinearRegression()
model.fit(X_train,y_train)

#when ever we pass X_test data it will give Y_pred data
#based on the below we will find the accuracy technically called as confusion matrix
y_pred = model.predict(X_test)
print("Actual Salary :",y_test)
print("Predicted Salary :",y_pred)


new_sal = model.predict([[7]])
# print(new_sal)
plt.scatter(X,y,color="blue")
# plt.plot(X,model.predict(X),color="red")
plt.plot(X,y,color="red")
plt.show()
# plt.plot(X,y,color="red")
# plt.show()
# plt.show()




