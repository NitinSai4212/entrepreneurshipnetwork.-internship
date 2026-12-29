
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error


# Create dataset
data = {
    "Size": [800, 1000, 1200, 1400, 1600,
             1800, 2000, 2200, 2400, 2600],
    "Price": [25, 30, 35, 40, 45,
              50, 55, 60, 65, 70]
}

df = pd.DataFrame(data)


# Check dataset
def check_data(df):

    if "Size" not in df.columns or "Price" not in df.columns:
        return False

    if df[["Size", "Price"]].isnull().values.any():
        return False

    if (df[["Size", "Price"]] <= 0).values.any():
        return False

    if len(df) < 5:
        return False

    return True


# Train model
def train_model(df):

    X = df[["Size"]]
    y = df["Price"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = LinearRegression()
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    mse = mean_squared_error(y_test, predictions)

    return model, mse, y_test, predictions


# Main program
if check_data(df):

    model, mse, actual, predicted = train_model(df)

    print("Model trained successfully!")

    print("\nActual Prices:")
    print(list(actual))

    print("\nPredicted Prices:")
    print(predicted.round(2))

    print("\nMean Squared Error:", round(mse, 2))

    # Predict new house price
    size = input("\nEnter house size in sq.ft: ")

    if size.replace(".", "", 1).isdigit() and float(size) > 0:

        price = model.predict(pd.DataFrame({"Size": [float(size)]}))

        print("Predicted House Price:",
              round(price[0], 2), "Lakhs")

    else:
        print("Error: Please enter a valid positive number!")

else:
    print("Error: Invalid dataset!")
