#!/usr/bin/env python3
"""Search for the best pre-pruning hyperparameters of a decision tree."""
from sklearn import model_selection


def prepruning(X, y, clf):
    """Grid search the pre-pruning hyperparameters of a decision tree.

    Pre-pruning stops the tree from growing in the first place, by
    limiting its depth and by requiring a minimum number of samples
    before a node may split or become a leaf.

    Args:
        X: Input features.
        y: Target labels.
        clf: An untrained DecisionTreeClassifier instance.

    Returns:
        dict: The best combination of hyperparameters found during the
            grid search.
    """
    parameters = {
        "criterion": ["gini", "entropy"],
        "max_depth": range(2, 5),
        "min_samples_leaf": range(2, 5),
        "min_samples_split": range(2, 5),
    }
    grid_search = model_selection.GridSearchCV(clf, parameters)
    grid_search.fit(X, y)
    return grid_search.best_params_
