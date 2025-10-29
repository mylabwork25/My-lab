import csv
import numpy as np
import matplotlib.pyplot as plt


def load_csv(filename):
    x = []
    y = []
    with open(filename) as file:
        reader = csv.reader(file)
        next(reader)
        for row in reader:
            x.append(float(row[0].replace(',', ''))) 
            y.append(float(row[1].replace(',', '')))
    return np.array(x), np.array(y)

def linear_regression(x, y):
    x_mean = np.mean(x)
    y_mean = np.mean(y)
    numerator = np.sum((x - x_mean) * (y - y_mean))
    denominator = np.sum((x - x_mean) ** 2)
    m = numerator / denominator
    c = y_mean - m * x_mean
    return m, c

def predict(x, m, c):
    return m * x + c



x, y = load_csv("D:\\ai&ml lab var\\00007\\house_data1.csv")
m, c = linear_regression(x, y)
print(f"Linear Regression Model: y = {m:.2f}x + {c:.2f}")
y_pred = predict(x, m, c)

plt.scatter(x, y, color='blue', label="Actual Data")
plt.plot(x, y_pred, color='red', label="Regression Line")
plt.xlabel("House Size (sq ft)")
plt.ylabel("House Price (Rs)")
plt.title("House Price Prediction using Linear Regression")
plt.legend()
plt.show()