import numpy as np
import matplotlib.pyplot as plt
import math

X = np.array([[1,1], [2,1], [4,3], [5,4]])

centroids = np.array([[1,1], [2,1]])

def get_clusters(X, centroids):
    distances = np.linalg.norm(X[:, np.newaxis] - centroids, axis=2)
    return np.argmin(distances, axis=1)

def get_new_centroids(X, labels, k):
    return np.array([X[labels == i].mean(axis=0) for i in range(k)])

max_iter = 10
snapshots = []

# Run K-means and record snapshots
for i in range(max_iter):
    labels = get_clusters(X, centroids)
    new_centroids = get_new_centroids(X, labels, len(centroids))
    
    snapshots.append((i+1, labels.copy(), new_centroids.copy()))
    
    if np.allclose(centroids, new_centroids):
        break
    centroids = new_centroids

# ---- Plot all snapshots dynamically ----
n_plots = len(snapshots)
cols = min(5, n_plots)  # up to 5 plots per row
rows = math.ceil(n_plots / cols)

fig, axes = plt.subplots(rows, cols, figsize=(4 * cols, 4 * rows))
axes = np.array(axes).reshape(-1)  # flatten to 1D array

for ax, (i, labels, new_centroids) in zip(axes, snapshots):
    ax.scatter(X[labels == 0, 0], X[labels == 0, 1], color='r', label='Cluster 1')
    ax.scatter(X[labels == 1, 0], X[labels == 1, 1], color='g', label='Cluster 2')
    ax.scatter(new_centroids[:, 0], new_centroids[:, 1], color='black', marker='X', s=120, label='Centroids')
    ax.set_title(f'Iteration {i}')
    ax.legend(loc='best')

# Hide any unused subplots (if early convergence)
for j in range(len(snapshots), len(axes)):
    axes[j].axis('off')

plt.tight_layout()
plt.show()

print("Final Centroids:\n", centroids)
