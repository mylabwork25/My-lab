import numpy as np
import matplotlib.pyplot as plt

X = np.array([[1,1], [2,1], [4,3], [5,4]])

centroids = np.array([[1,1], [2,1]])

def get_clusters(X, centroids):
    distances = np.linalg.norm(X[:, np.newaxis] - centroids, axis=2)
    return np.argmin(distances, axis=1)

def get_new_centroids(X, labels, k):
    return np.array([X[labels == i].mean(axis=0) for i in range(k)])

for i in range(10):
    labels = get_clusters(X, centroids)
    new_centroids = get_new_centroids(X, labels, len(centroids))
    
    colors = ['r', 'g']
    plt.scatter(X[labels == 0, 0], X[labels == 0, 1], color='r', label='Cluster 1')
    plt.scatter(X[labels == 1, 0], X[labels == 1, 1], color='g', label='Cluster 2')
    plt.scatter(new_centroids[:, 0], new_centroids[:, 1], color='black', marker='X', s=200, label='Centroids')
    plt.title(f'Iteration {i+1}')
    plt.legend()
    plt.show()
    
    print(f"Iteration {i+1}:")
    print("Cluster assignments:", labels)
    print("Centroids:\n", new_centroids, "\n")
    
    if np.allclose(centroids, new_centroids):
        break
    centroids = new_centroids


print("Final Centroids:\n", centroids)

