import random
import math

def euclidean_distance(point1, point2):
    """Calculate Euclidean distance between two points."""
    return math.sqrt(sum((x - y) ** 2 for x, y in zip(point1, point2)))

def kmeans(data, k, max_iterations=100):
    """Basic K-Means clustering implementation using only Python standard libraries."""
    # Randomly choose initial centroids
    centroids = random.sample(data, k)
    for iteration in range(max_iterations):
        clusters = [[] for _ in range(k)]
        # Assign each data point to the nearest centroid
        for point in data:
            distances = [euclidean_distance(point, centroid) for centroid in centroids]
            min_index = distances.index(min(distances))
            clusters[min_index].append(point)
        # Save old centroids for convergence check
        old_centroids = centroids[:]
        # Update centroids by calculating the mean of points in each cluster
        for i in range(k):
            if clusters[i]:  # Avoid division by zero
                centroids[i] = [sum(dim)/len(clusters[i]) for dim in zip(*clusters[i])]
        # Check for convergence (no change in centroids)
        if all(euclidean_distance(c, o) < 1e-4 for c, o in zip(centroids, old_centroids)):
            break
    return clusters, centroids

# Example usage
if __name__ == "__main__":
    # Sample 2D data
    data = [
        [1.0, 2.0], [1.5, 1.8], [5.0, 8.0], [8.0, 8.0],
        [1.0, 0.6], [9.0, 11.0], [8.0, 2.0], [10.0, 2.0],
        [9.0, 3.0]
    ]
    k = 3
    clusters, centroids = kmeans(data, k)
    print("Centroids:")
    for idx, centroid in enumerate(centroids):
        print(f"Cluster {idx}: {centroid}")
    print("\nClusters:")
    for idx, cluster in enumerate(clusters):
        print(f"Cluster {idx}: {cluster}")