##
# Part 3: A Classifier: k-Nearest Neighbours
#   predicts a category. k-NN is the simplest algorithm: to classify
#   a new point, look at the k closest training points and take
#   a majority vote
# 
# Step 1: Load a Dataset
##
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.datasets import load_iris
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

iris = load_iris()
X, y = iris.data, iris.target   

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)


## 
# Step 2: Train and Evaluate
##
knn = KNeighborsClassifier(n_neighbors=5)
knn.fit(X_train, y_train)

y_pred = knn.predict(X_test)
print("Accuracy:", accuracy_score(y_test, y_pred))
print(confusion_matrix(y_test, y_pred))


##
# Step 3: Choose k
##
for k in [1, 3, 5, 7, 11, 15]:
    knn = KNeighborsClassifier(n_neighbors=k).fit(X_train, y_train)
    print(f"k = {k:2d} accuracy = {knn.score(X_test, y_test):.3f}")


##
# Step 4: Write k-NN from Scratch (extra)
##
from collections import Counter

def knn_predict(X_train, y_train, x_new, k=5):
    distances = np.sqrt(((X_train - x_new)**2).sum(axis=1)) # Euclidean
    nearest = np.argsort(distances)[:k]                     # k closest
    return Counter(y_train[nearest]).most_common(1)[0][0]   # majority vote

preds = [knn_predict(X_train, y_train, row, k=5) for row in X_test]
print("From-scratch accuracy:", accuracy_score(y_test, preds))
