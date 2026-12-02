#!/usr/bin/env python3
"""Train and evaluate decision trees across a range of pruning alphas."""
from sklearn import tree

train_tree = __import__('1-train').train_tree


def prune_and_evaluate_trees(X_train, y_train, X_test, y_test, ccp_alphas,
                             random_state, min_samples_leaf,
                             min_samples_split):
    """Train one pruned decision tree per alpha and score each of them.

    Comparing the training and testing accuracy across alphas shows how
    pruning trades memorisation of the training set for the ability to
    generalise.

    Args:
        X_train: Training features.
        y_train: Training labels.
        X_test: Testing features.
        y_test: Testing labels.
        ccp_alphas: A NumPy array of pruning alpha values to use for
            training different trees.
        random_state: Integer seed for reproducibility.
        min_samples_leaf: Minimum number of samples required at a leaf
            node.
        min_samples_split: Minimum number of samples required to split
            an internal node.

    Returns:
        tuple: (clfs, train_scores, test_scores) where clfs is the list
            of trained classifiers, one per alpha, and the two score
            lists hold their training and testing accuracy.
    """
    clfs = []
    train_scores = []
    test_scores = []

    for ccp_alpha in ccp_alphas:
        clf = tree.DecisionTreeClassifier(
            random_state=random_state,
            min_samples_leaf=min_samples_leaf,
            min_samples_split=min_samples_split,
            ccp_alpha=ccp_alpha)
        train_tree(clf, X_train, y_train)
        clfs.append(clf)
        train_scores.append(clf.score(X_train, y_train))
        test_scores.append(clf.score(X_test, y_test))

    return clfs, train_scores, test_scores
