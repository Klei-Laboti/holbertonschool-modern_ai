#!/usr/bin/env python3
"""Reduce the dimensionality of tabular data with PCA."""
from sklearn import decomposition


def Apply_PCA(X, n_components, random_state):
    """Project data onto its principal components.

    PCA finds the orthogonal directions along which the data varies
    most, then re-expresses every sample in those coordinates. Keeping
    only the leading components discards the directions that carry
    little variance, which compresses the data with modest loss.

    Args:
        X (numpy.ndarray): Tabular data of shape
            (n_samples, n_features).
        n_components (int | float | None): An int keeps that many
            components, a float between 0 and 1 keeps as many as are
            needed to preserve that fraction of the variance, and None
            keeps them all.
        random_state (int): Random seed for reproducibility.

    Returns:
        tuple: (X_pca, pca), the data transformed into principal
            component space and the fitted PCA instance.
    """
    pca = decomposition.PCA(n_components=n_components,
                            random_state=random_state)
    X_pca = pca.fit_transform(X)
    return X_pca, pca
