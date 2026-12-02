#!/usr/bin/env python3
"""Compute the feature importances of a trained random forest."""
import numpy as np


def feature_importance(rf):
    """Return the feature importances of a forest and their ranking.

    Each importance is the total reduction in impurity that a feature
    brings, averaged over every tree in the forest, so the scores sum
    to one. The indices are sorted ascending, which puts the least
    useful feature first and the most useful last, ready to be plotted
    as a horizontal bar chart.

    Args:
        rf: A trained Scikit-learn RandomForestClassifier instance.

    Returns:
        tuple: (importances, indices), a NumPy array of feature
            importance scores and a NumPy array of feature indices
            sorted from least to most important.
    """
    importances = rf.feature_importances_
    indices = np.argsort(importances)
    return importances, indices
