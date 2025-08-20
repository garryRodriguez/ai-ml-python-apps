import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


#1.load dataset
cal = fetch_california_housing(as_frame=True)
X = cal.data        #features (DataFrame)
y = cal.target      # target: median house value (Series)

print("Features shape:", X.shape)
print("Target shape:", y.shape)
print(X.head())

#2. quick train/test split (80% train, 20% test)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

#3. Create and train model
model = LinearRegression()
model.fit(X_train, y_train)

#4. Predict
y_pred = model.predict(X_test)

#5. Evaluate
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)

print(f"MAE: {mae:.3f}")
print(f"RMSE: {rmse:.3f}")
print(f"R^2: {r2:.3f}")

#6. Plot actual vs predicted (visual check)
plt.figure(figsize=(6, 6))
plt.scatter(y_test, y_pred, alpha=0.5)
plt.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], lw=2)
plt.xlabel("Actual Median Value")
plt.ylabel("Predicted Median Value")
plt.title("Actual vs Predicted (Linear Regression)")
plt.tight_layout()
plt.show()