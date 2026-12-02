#!/usr/bin/env python3
"""Build boosting classifiers from several gradient boosting libraries."""
from sklearn import ensemble
import xgboost as xgb
import lightgbm as lgb


def compare_boosting_classifiers(name, n_estimators, random_state):
    """Create an untrained boosting classifier of the requested kind.

    Boosting trains trees one after another, each new tree correcting
    the mistakes of the ones before it, which is the opposite of a
    random forest where every tree is grown independently.

    Args:
        name: Name of the boosting algorithm. One of 'adaboost',
            'gradientboosting', 'xgboost' or 'lightgbm'.
        n_estimators: Number of boosting iterations, that is of trees.
        random_state: Random seed for reproducibility.

    Returns:
        An untrained instance of the selected boosting classifier.

    Raises:
        ValueError: If the model name is not one of the four supported
            names.
    """
    if name == "adaboost":
        return ensemble.AdaBoostClassifier(n_estimators=n_estimators,
                                           random_state=random_state)
    if name == "gradientboosting":
        return ensemble.GradientBoostingClassifier(
            n_estimators=n_estimators, random_state=random_state)
    if name == "xgboost":
        return xgb.XGBClassifier(n_estimators=n_estimators,
                                 random_state=random_state)
    if name == "lightgbm":
        return lgb.LGBMClassifier(n_estimators=n_estimators,
                                  random_state=random_state,
                                  verbose=-1)
    raise ValueError("Unknown model name '{}'".format(name))
