import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    a=np.array(a)
    b=np.array(b)
    p=np.dot(a, b)
    if p==0:
        return p
    return p / (np.linalg.norm(a) * np.linalg.norm(b))
    # Write code here
    pass