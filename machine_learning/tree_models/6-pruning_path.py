#!/usr/bin/env python3
"""Retrieve the cost-complexity pruning path of a decision tree."""


def get_pruning_path(clf, X, y):
    """Compute the cost-complexity pruning path for a decision tree.

    Each effective alpha is the smallest penalty at which pruning one
    more subtree becomes worthwhile, and the matching impurity is the
    total impurity of the leaves once that pruning is applied.

    Args:
        clf: A DecisionTreeClassifier instance.
        X: Input features.
        y: Target labels.

    Returns:
        tuple: (ccp_alphas, impurities), two NumPy arrays holding the
            effective alpha values used for pruning and the total leaf
            impurity at each corresponding alpha.
    """
    path = clf.cost_complexity_pruning_path(X, y)
    return path.ccp_alphas, path.impurities
