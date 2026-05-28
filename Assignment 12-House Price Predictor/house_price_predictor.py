# House Price Predictor using Linear Regression

from sklearn.linear_model import LinearRegression
import numpy as np

# Dataset
# House Size (sq ft)
X = np.array([[500], [700], [900], [1100], [1300], [1500]])

# House Prices
y = np.array([150000, 200000, 250000, 300000, 350000, 400000])

# Creating Linear Regression model
model = LinearRegression()

# Training the model
model.fit(X, y)

# Predicting prices for existing data
predictions = model.predict(X)

print("===== HOUSE PRICE PREDICTIONS =====")

for size, price in zip(X, predictions):
    print(f"House Size: {size[0]} sq ft --> Predicted Price: ₹{price:.2f}")

# Testing with new input
new_size = int(input("\nEnter new house size in sq ft: "))

predicted_price = model.predict([[new_size]])

print(f"Predicted price for {new_size} sq ft house is ₹{predicted_price[0]:.2f}")