#!/usr/bin/env python3
"""Evaluate K-Means clustering quality across a range of k values."""
from sklearn import metrics

K_Means = __import__('2-k_means').K_Means


def optimal_k(X, max_clusters, random_state):
    """Score K-Means for every k between 2 and max_clusters.

    Two measures are collected. Inertia is the total squared distance
    between each sample and its centroid. It always falls as k grows,
    so it is read by looking for the elbow where the drop slows down.
    The silhouette score compares how close each sample sits to its
    own cluster against the nearest other cluster, and there the
    highest value wins.

    Args:
        X (numpy.ndarray): Tabular data of shape
            (n_samples, n_features).
        max_clusters (int): Maximum number of clusters to evaluate,
            at least 2.
        random_state (int): Random seed for reproducibility.

    Returns:
        tuple: (ks, inertia_values, silhouette_values), the evaluated
            cluster numbers, the inertia of each for the elbow method
            and the silhouette score of each for cluster quality.
    """
    ks = list(range(2, max_clusters + 1))
    inertia_values = []
    silhouette_values = []

    for k in ks:
        model = K_Means(X, n_clusters=k, random_state=random_state)
        inertia_values.append(model.inertia_)
        silhouette_values.append(
            metrics.silhouette_score(X, model.labels_))

    return ks, inertia_values, silhouette_values
