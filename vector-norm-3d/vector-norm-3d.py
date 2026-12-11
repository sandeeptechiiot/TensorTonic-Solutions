import numpy as np

def vector_norm_3d(v: list) -> float | np.ndarray:
    """
    Returns a float or a NumPy array.
    """
    # Write code here

    v = np.array(v)
    if v.ndim>1:
        res = np.sqrt(np.sum(np.square(v),axis=1))
    else:
        res = np.sqrt(np.sum(np.square(v)))

    return res
