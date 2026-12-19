
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

# Load historical data
df = pd.read_csv("canteen_data.csv")

# Convert categorical data into numerical data
day_mapping = {
    "Monday": 0,
    "Tuesday": 1,
    "Wednesday": 2,
    "Thursday": 3,
    "Friday": 4,
    "Saturday": 5
}

food_mapping = {
    "Idli": 0,
    "Fried Rice": 1,
    "Samosa": 2
}

df["Day_Code"] = df["Day"].map(day_mapping)
df["Food_Code"] = df["Food"].map(food_mapping)

# Input and target variables
X = df[["Day_Code", "Food_Code"]]
y = df["Sold"]

# Split historical data into 80% training and 20% testing
split = int(len(df) * 0.8)

X_train = X.iloc[:split]
X_test = X.iloc[split:]

y_train = y.iloc[:split]
y_test = y.iloc[split:]

# Create Random Forest model
model = RandomForestRegressor(
    n_estimators=100,
    max_depth=5,
    random_state=42
)

# Train the model
model.fit(X_train, y_train)

# Evaluate model performance
y_pred = model.predict(X_test)

mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

# Retrain using all available historical data
model.fit(X, y)

# Food demand prediction function
def predict_demand(day, food):

    input_data = pd.DataFrame({
        "Day_Code": [day_mapping[day]],
        "Food_Code": [food_mapping[food]]
    })

    prediction = model.predict(input_data)

    return round(prediction[0])


if __name__ == "__main__":

    print("Random Forest trained successfully!")

    print("Total Records:", len(df))
    print("Training Records:", len(X_train))
    print("Testing Records:", len(X_test))

    print("MAE:", round(mae, 2))
    print("R2 Score:", round(r2, 4))

    print("\nPredicted Food Demand:")

    print("Monday Idli:",
          predict_demand("Monday", "Idli"))

    print("Monday Fried Rice:",
          predict_demand("Monday", "Fried Rice"))

    print("Saturday Fried Rice:",
          predict_demand("Saturday", "Fried Rice"))
