##
# A model must be judged on data it has never seen. Otherwise it
# may just have memorised the training data (overfitting)
##
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# from previous part:
rng = np.random.default_rng(42)
x = rng.uniform(0, 10, 100)
y = 3*x + 4 + rng.normal(0, 2, 100)
# sklearn expects a 2D array: (samples, features)
X = x.reshape(-1, 1)    

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = LinearRegression()
model.fit(X_train, y_train)         # "training"

y_pred = model.predict(X_test)
print("slope     :", model.coef_[0])
print("intercept :", model.intercept_)
print("Test MSE  :", mean_squared_error(y_test, y_pred))
print("Test R^2  :", r2_score(y_test, y_pred))
