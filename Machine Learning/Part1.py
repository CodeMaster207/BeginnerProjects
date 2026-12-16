## 
# Step 1: Create Some Data
#   We invent data that follows y=3x+4 plus random noise. The
#   model does not know this, so it has to discover it
##
import numpy as np
import matplotlib.pyplot as plt

# create reproducible results with seed
rng = np.random.default_rng(42)

# 100 inputs between 0 and 10
x = rng.uniform(0, 10, 100)
y = 3*x + 4 + rng.normal(0, 2, 100)
# generate a true line but with some noise

plt.scatter(x, y)
plt.xlabel('x'); plt.ylabel('y')
plt.show()


##
# Step 2: Define the Model
#   A straight line with two parameters, a slope w and an 
#   intercept b
##
def predict(x, w, b):
    return w*x + b


##
# Step 3: Define the Loss
#   Mean Squared Error (MSE): the average of the squared diff
#   between prediction and truth. 
##
def mse(y_true, y_pred):
    return np.mean((y_true - y_pred) ** 2)


##
# Step 4: Train with Gradient Descent
#   The derivatives of MSE with respect to w and b tells us which
#   way to move:
w, b = 0.0, 0.0         # start with a bad guess
lr = 0.01               # learning rate (step size)
epochs = 1000           # number of passes

for epoch in range(epochs):
    y_pred = predict(x, w, b)
    error = y_pred - y

    dw = 2 * np.mean(error*x)   # slope of loss w.r.t. w
    db = 2 * np.mean(error)     # slope of loss w.r.t. b

    w -= lr * dw                # step downhill
    b -= lr * db

    if epoch % 100 == 0:
        print(f"epoch {epoch:4d} loss={mse(y, predict(x, w, b)):.3f}")

print(f"Learned: w = {w:.2f}, b = {b:.2f} (true value: 3, 4)")


##
# Step 5: Visualise the Result
##
plt.scatter(x, y, label="data")
xs = np.linspace(0, 10, 100)
plt.plot(xs, predict(xs, w, b), color="red", label="learned line")
plt.legend(); plt.show()
