import numpy as np
import matplotlib.pyplot as plt

X = np.array([[1,1], [2,1], [4,3], [5,4]])

centroids = np.array([[1,1], [2,1]])

def get_clusters(X, centroids):
    distances = np.linalg.norm(X[:, np.newaxis] - centroids, axis=2)
    return np.argmin(distances, axis=1)

def get_new_centroids(X, labels, k):
    return np.array([X[labels == i].mean(axis=0) for i in range(k)])

# Number of iterations
max_iter = 10

# Create subplots (adjust cols and rows as needed)
rows, cols = 2, 5  # 2x5 grid for 10 iterations
fig, axes = plt.subplots(rows, cols, figsize=(15, 7))

axes = axes.flatten()  # Make it easier to index

for i in range(max_iter):
    labels = get_clusters(X, centroids)
    new_centroids = get_new_centroids(X, labels, len(centroids))
    
    # Plot on the i-th subplot
    ax = axes[i]
    ax.scatter(X[labels == 0, 0], X[labels == 0, 1], color='r', label='Cluster 1')
    ax.scatter(X[labels == 1, 0], X[labels == 1, 1], color='g', label='Cluster 2')
    ax.scatter(new_centroids[:, 0], new_centroids[:, 1], color='black', marker='X', s=100, label='Centroids')
    ax.set_title(f'Iteration {i+1}')
    ax.legend(loc='best')
    
    if np.allclose(centroids, new_centroids):
        break
    centroids = new_centroids

plt.tight_layout()
plt.show()

print("Final Centroids:\n", centroids)
