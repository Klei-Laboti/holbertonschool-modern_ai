#!/usr/bin/env python3
"""Build a decision tree classifier using Scikit-learn."""
from sklearn import tree


def build_decision_tree(min_samples_leaf, min_samples_split, random_state):
    """Create an untrained decision tree classifier.

    The tree uses the Gini impurity measure to score candidate splits and
    has no maximum depth, so it grows until the leaves are pure or another
    stopping criterion is reached.

    Args:
        min_samples_leaf: Minimum number of samples required to be at a
            leaf node.
        min_samples_split: Minimum number of samples required to split an
            internal node.
        random_state: Seed used by the random number generator for
            reproducibility.

    Returns:
        model: A Scikit-learn DecisionTreeClassifier instance.
    """
    return tree.DecisionTreeClassifier(
        min_samples_leaf=min_samples_leaf,
        min_samples_split=min_samples_split,
        random_state=random_state)
