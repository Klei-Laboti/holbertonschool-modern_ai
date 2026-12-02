#!/usr/bin/env python3
"""Build a random forest classifier using Scikit-learn."""
from sklearn import ensemble


def random_forest(n_estimators, random_state):
    """Create an untrained random forest classifier.

    A random forest trains many decision trees on bootstrap samples of
    the data, each tree seeing a random subset of the features at every
    split, and combines their votes. Averaging over many decorrelated
    trees is what keeps the forest from overfitting the way a single
    unpruned tree does.

    Args:
        n_estimators: Number of trees in the forest.
        random_state: Seed used by the random number generator for
            reproducibility.

    Returns:
        model: A Scikit-learn RandomForestClassifier instance.
    """
    return ensemble.RandomForestClassifier(n_estimators=n_estimators,
                                           random_state=random_state)
