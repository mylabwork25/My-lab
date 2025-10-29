import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# Sample data
x = np.array([1, 2, 3, 4, 5]).reshape(-1, 1) 
y = np.array([2, 4, 5, 4, 5])              


model = LinearRegression()


model.fit(x, y)


y_pred = model.predict(x)


print("Slope (m):", model.coef_[0])
print("Intercept (c):", model.intercept_)

print(f"Equation of line: y = {model.coef_[0]:.2f}x + {model.intercept_:.2f}")

plt.scatter(x, y, color='blue', label='Actual data')
plt.plot(x, y_pred, color='red', label='Best fit line')
plt.xlabel("X - Independent Variable")
plt.ylabel("Y - Dependent Variable")
plt.title("Linear Regression Example")
plt.legend()
plt.show()