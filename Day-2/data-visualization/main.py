
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_csv("students.csv")

print("Dataset loaded successfully!")
print(data)

required_columns = ["Study_Hours", "Attendance", "Marks"]

# 1. Scatter plot - Study Hours vs Marks
plt.figure(figsize=(7, 5))
sns.scatterplot(data=data, x="Study_Hours", y="Marks")
plt.title("Study Hours vs Marks")
plt.show()

# 2. Correlation heatmap
plt.figure(figsize=(7, 5))
sns.heatmap(
    data[required_columns].corr(),
    annot=True,
    cmap="coolwarm"
)
plt.title("Feature Correlation")
plt.show()

# 3. Distribution curve of Marks
plt.figure(figsize=(7, 5))
sns.histplot(data["Marks"], kde=True)
plt.title("Marks Distribution")
plt.xlabel("Marks")
plt.show()

