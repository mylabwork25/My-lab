import csv
import numpy as np
import matplotlib.pyplot as plt

x_values = []
y_values = []


with open(r'D:\ai&ml lab var\00007\house_data1.csv', 'r') as file:
    reader = csv.DictReader(file)
    for row in reader:
        x_values.append(float(row['Size'].replace(',', '')))
        y_values.append(float(row['Price'].replace(',', '')))

x = np.array(x_values)
y = np.array(y_values)

x_mean = np.mean(x)
y_mean = np.mean(y)

numerator = np.sum((x - x_mean) * (y - y_mean))
denominator = np.sum((x - x_mean) ** 2)

m = numerator / denominator
b = y_mean - m * x_mean

print(f"Linear Regression Equation: y = {m:.2f}x + {b:.2f}")

y_pred = m * x + b

plt.scatter(x, y, color='blue', label='Original Data')
plt.plot(x, y_pred, color='red', label='Regression Line')
plt.xlabel('X')
plt.ylabel('Y')
plt.title('Linear Regression using CSV + NumPy')
plt.legend()
plt.grid(True)
plt.show()
