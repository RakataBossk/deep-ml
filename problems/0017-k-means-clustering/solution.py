import numpy as np

def k_means_clustering(points: list[tuple[float, ...]], k: int, initial_centroids: list[tuple[float, ...]], max_iterations: int) -> list[tuple[float, ...]]:
    # Your code here

    points_copy = np.array(points, dtype=float)
    centroids = np.array(initial_centroids, dtype=float)

    for _ in range(max_iterations):

      euclidian_distance = np.linalg.norm(points_copy[:, None, :]- centroids[None, :, :], axis=2)

      assigne = np.argmin(euclidian_distance, axis=1)

      new_centroids = np.zeros_like(centroids)

      for i in range(k):
        cluster_points = points_copy[assigne == i]

        if len(cluster_points) > 0:
          new_centroids[i] = np.mean(cluster_points, axis=0)
        else :
          new_centroids[i] = centroids[i]


      centroids = new_centroids

    return [tuple(c) for c in centroids]