#!/usr/bin/env python3
"""Generate predictions from a trained tree-based classifier."""


def generate_predictions(clf, X):
    """Predict the class label of every sample in a feature matrix.

    Args:
        clf: A trained Scikit-learn classifier instance.
        X: Feature matrix, a NumPy array or a pandas DataFrame.

    Returns:
        numpy.ndarray: The predicted class labels for the input samples.
    """
    return clf.predict(X)
