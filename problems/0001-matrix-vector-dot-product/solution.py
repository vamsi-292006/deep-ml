import numpy as np
def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    if np.shape(a)[1]==np.shape(b)[0]:
        return np.dot(a,b)
    else:
        return -1