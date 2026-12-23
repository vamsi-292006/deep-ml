import numpy as np

def cosine_similarity(v1, v2):
    """
    Calculate the cosine_similarity of two vectors.
    Args:
        vec1 (numpy.ndarray): 1D array representing the first vector.
        vec2 (numpy.ndarray): 1D array representing the second vector.
    Returns:
        The cosine_similarity of the two vectors.
    """
    # Implement your code here
    mod1=np.sqrt(np.sum(v1**2))
    mod2=np.sqrt(np.sum(v2**2))
    dot=0
    for i in range(0,len(v1)):
        dot+=v1[i]*v2[i]
    return dot/(mod1*mod2)