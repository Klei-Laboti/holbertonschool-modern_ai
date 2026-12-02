#!/usr/bin/env python3
"""Train a tree-based classifier on a dataset."""


def train_tree(clf, X, y):
    """Fit a tree-based classifier in place on the given data.

    The classifier is modified directly, so the caller keeps using the
    same instance it passed in.

    Args:
        clf: A Scikit-learn classifier instance.
        X: Input features.
        y: Target labels.

    Returns:
        None
    """
    clf.fit(X, y)
