#!/usr/bin/env python3
"""Cluster tabular data with K-Means."""
from sklearn import cluster


def K_Means(X, n_clusters, random_state):
    """Fit a K-Means model that partitions the data into k clusters.

    K-Means places k centroids and assigns every sample to the nearest
    one, then moves each centroid to the mean of the points assigned to
    it, repeating until the assignments settle. Because it works on
    distances, the input should normally be standardized first.

    Args:
        X (numpy.ndarray): Tabular data of shape
            (n_samples, n_features).
        n_clusters (int): Number of clusters to find.
        random_state (int): Random seed for reproducibility.

    Returns:
        sklearn.cluster.KMeans: The K-Means instance fitted on the
            input data.
    """
    kmeans = cluster.KMeans(n_clusters=n_clusters,
                            random_state=random_state)
    kmeans.fit(X)
    return kmeans
