
import pandas as pd
from sklearn.model_selection import train_test_split

# Read the dataset
file_name = "students.csv"

data = pd.read_csv(file_name)

print("Original Dataset:")
print(data)
data["Age"] = pd.to_numeric(data["Age"], errors="coerce")
data["Marks"] = pd.to_numeric(data["Marks"], errors="coerce")
data = data.dropna().copy()
data = pd.get_dummies(
    data,
    columns=["Gender", "City"],
    dtype=int
    )

print("\nEncoded Dataset:")
print(data)

    
X = data.drop(columns=["Name", "Marks"])
y = data["Marks"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42
    )
print("\nTraining Data:")
print(X_train)

print("\nTesting Data:")
print(X_test)
print("\nDataset splitting completed successfully!")
print("Training rows:", len(X_train))
print("Testing rows:", len(X_test))

