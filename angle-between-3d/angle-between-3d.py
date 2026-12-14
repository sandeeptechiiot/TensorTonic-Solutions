import numpy as np

def angle_between_3d(v: list, w: list) -> float:
    """
    Returns the angle as a float.
    """
    # Write code here
    v = np.array(v)
    w = np.array(w)

    num = np.dot(v,w)
    mag_v = np.sqrt(np.sum(np.square(v))) 
    mag_w = np.sqrt(np.sum(np.square(w))) 

    if mag_v == 0 or mag_w ==0:
        return np.nan

    c = num/(mag_v*mag_w)

    return np.arccos(c)
    
        

    