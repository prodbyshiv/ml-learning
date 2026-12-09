from sklearn.datasets import load_iris 
# Loads the built-in dataset

iris = load_iris()

# Contains all input measurements
X = iris.data
# Contains correct flower categories
y = iris.target

print("Features:")
print(X[:5])

print("Labels:")
print(y[:5])

print("Feature names:")
print(iris.feature_names)

print("Target names:")
print(iris.target_names)

print("Shape of X:", X.shape)
print("Shape of y:", y.shape)
print()