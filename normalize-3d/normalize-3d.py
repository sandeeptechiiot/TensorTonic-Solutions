import numpy as np

def normalize_3d(v: list) -> np.ndarray:
    """
    Returns a NumPy array with the same shape as v.
    """
    # Write code here

    x = np.array(v)

    if x.ndim>1:
        mag = np.sqrt(np.sum(np.square(x),axis=1))
        mag = mag.reshape(mag.shape[0],1)
        
    else:
         mag = np.sqrt(np.sum(np.square(x)))
    res = np.divide(x,mag,where=mag!=0)

    return res