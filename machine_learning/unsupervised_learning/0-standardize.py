#!/usr/bin/env python3
"""Standardize tabular data before unsupervised learning."""
from sklearn import preprocessing


def Standardize(X):
    """Rescale every feature to zero mean and unit variance.

    Distance-based and variance-based methods such as k-means and PCA
    compare features directly, so a column measured in hundreds would
    otherwise dominate one measured in decimals. Standardizing puts
    every feature on the same footing.

    Args:
        X (numpy.ndarray): Tabular data of shape
            (n_samples, n_features).

    Returns:
        numpy.ndarray: The standardized version of the input data, with
            the same shape as X.
    """
    return preprocessing.StandardScaler().fit_transform(X)
