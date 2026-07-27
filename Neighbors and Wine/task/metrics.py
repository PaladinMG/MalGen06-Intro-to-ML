from operator import indexOf

import numpy as np


def precision_recall(y_pred, y_test):
    class_precision_recall = []
    # Here, we calculate the precision and recall for each unique class in the
    # testing sample.
    for c in np.unique(y_test):
        y_pred = np.array(y_pred)
        y_test = np.array(y_test)
        # Here we evaluate the number of TP for the class
        tp =  np.sum((y_pred == c) & (y_test == c))
        # Here we evaluate the number of FP for the class.
        fp =  np.sum((y_pred == c) & (y_test != c))
        # Here we evaluate the number of FN for the class.
        fn =  np.sum((y_pred != c) & (y_test == c))
        # Here we calculate the precision for the class.
        if (tp + fp) != 0:
            precision =  tp / (tp + fp)
        else:
            precision = 0
        # Here we calculate the recall for the class.
        if (tp + fn) != 0:
            recall =  tp / (tp + fn)
        else:
            recall = 0
        # Here, we append a tuple containing the class label and
        # its corresponding precision and recall scores to the results array.
        class_precision_recall.append((c, precision, recall))
    return class_precision_recall


def print_precision_recall(result):
    for c, precision, recall in result:
        print("class:", c, "\nprecision:", precision, "\nrecall:", recall, "\n")
