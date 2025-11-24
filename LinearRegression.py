import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
import matplotlib.pyplot as plt

data_url = "http://lib.stat.cmu.edu/datasets/boston"
raw_df = pd.read_csv(data_url, sep="\s+", skiprows=22, header=None)

data = np.hstack([ raw_df.values[::2, :], raw_df.values[1::2, :2] ])
target = raw_df.values[1::2, 2]

X = data
y = target


X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)


def linear_regression_sklearn(X_train, X_test, y_train, y_test):
    model = LinearRegression()
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    mse = mean_squared_error(y_test, y_pred)
    print(f"Linear Regression (scikit-learn) Mean Squared Error: {mse:.4f}")
    plt.figure(figsize=(8, 6))
    plt.scatter(y_test, y_pred, color='blue', edgecolor='black')
    plt.xlabel("Actual Values")
    plt.ylabel("Predicted Values")
    plt.title("Linear Regression (scikit-learn) - Predicted vs Actual")
    plt.show()

def linear_regression_normal_equation(X_train, X_test, y_train, y_test):
    X_train_bias = np.c_[np.ones((X_train.shape[0], 1)), X_train]
    X_test_bias = np.c_[np.ones((X_test.shape[0], 1)), X_test]
    theta = np.linalg.inv(X_train_bias.T.dot(X_train_bias)).dot(X_train_bias.T).dot(y_train)
    y_pred = X_test_bias.dot(theta)
    mse = mean_squared_error(y_test, y_pred)
    print(f"Linear Regression (Normal Equation) Mean Squared Error: {mse:.4f}")
    plt.figure(figsize=(8, 6))
    plt.scatter(y_test, y_pred, color='green', edgecolor='black')
    plt.xlabel("Actual Values")
    plt.ylabel("Predicted Values")
    plt.title("Linear Regression (Normal Equation) - Predicted vs Actual")
    plt.show()


print("Using scikit-learn's Linear Regression:")
linear_regression_sklearn(X_train, X_test, y_train, y_test)

print("\nUsing Normal Equation for Linear Regression:")
linear_regression_normal_equation(X_train, X_test, y_train, y_test)
