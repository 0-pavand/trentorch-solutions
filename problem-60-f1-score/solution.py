import numpy as np

def solve(precision, recall):
    if precision+recall==0 :
        return 0
    else:
        return float((2*precision*recall)/(precision+recall))
    pass
