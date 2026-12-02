#!/usr/bin/env python3
"""Display the decision rules of a trained decision tree."""
from sklearn import tree


def draw(clf, feature_names, class_names):
    """Print the textual structure of a trained decision tree.

    Each line shows the condition tested at that node, indented to match
    its depth, and each branch ends with the class predicted by its leaf.

    Args:
        clf: A trained DecisionTreeClassifier instance from Scikit-learn.
        feature_names: A list of the input feature names.
        class_names: A list of the target class names.

    Returns:
        None
    """
    print(tree.export_text(clf, feature_names=feature_names,
                           class_names=class_names))
