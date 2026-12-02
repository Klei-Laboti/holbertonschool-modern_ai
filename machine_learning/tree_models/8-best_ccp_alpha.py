#!/usr/bin/env python3
"""Select the best cost-complexity pruning alpha for a decision tree."""


def get_best_alpha(clfs, train_scores, test_scores, ccp_alphas):
    """Pick the pruning alpha that generalises best.

    The highest test accuracy wins. When several trees reach it, the one
    with the smallest gap between training and test accuracy is kept,
    since a narrow gap means less overfitting. If a tie remains, the
    largest alpha wins, because it gives the simpler, more regularised
    tree.

    Args:
        clfs: List of trained DecisionTreeClassifier instances, each
            trained with a different ccp_alpha.
        train_scores: List of training accuracy scores, one per
            classifier.
        test_scores: List of test accuracy scores, one per classifier.
        ccp_alphas: List or array of ccp_alpha values used to train the
            classifiers.

    Returns:
        tuple: (best_alpha, best_clf), the chosen ccp_alpha value and
            the classifier trained with it.
    """
    best_score = max(test_scores)
    candidates = [i for i, score in enumerate(test_scores)
                  if score == best_score]
    best_index = min(candidates,
                     key=lambda i: (train_scores[i] - test_scores[i],
                                    -ccp_alphas[i]))
    return ccp_alphas[best_index], clfs[best_index]
