#!/usr/bin/env python3
"""Group tabular data with agglomerative hierarchical clustering."""
from sklearn import cluster
from sklearn import metrics

Apply_PCA = __import__('1-pca').Apply_PCA


def Agglomerative_Clustering(X, n_clusters, random_state, n_components,
                             use_pca_data=True):
    """Cluster data bottom up with Ward linkage, optionally after PCA.

    Agglomerative clustering starts with every sample in its own
    cluster and repeatedly merges the closest pair. Ward linkage picks
    the merge that adds the least within-cluster variance, which tends
    to produce compact groups of similar size.

    Args:
        X (numpy.ndarray): Tabular data of shape
            (n_samples, n_features).
        n_clusters (int): Number of clusters.
        random_state (int): Random seed for reproducibility.
        n_components (int): Number of PCA components to reduce the
            data to, used only when use_pca_data is True.
        use_pca_data (bool): Whether to apply PCA before clustering.

    Returns:
        tuple: (model, X_used, score), the fitted clustering instance,
            the data it was fitted on, and the silhouette score of the
            result, which is None when n_clusters is 1.
    """
    if use_pca_data:
        X_used, _ = Apply_PCA(X, n_components=n_components,
                              random_state=random_state)
    else:
        X_used = X

    model = cluster.AgglomerativeClustering(n_clusters=n_clusters,
                                            linkage="ward")
    model.fit(X_used)

    score = None
    if n_clusters > 1:
        score = metrics.silhouette_score(X_used, model.labels_)

    return model, X_used, score
