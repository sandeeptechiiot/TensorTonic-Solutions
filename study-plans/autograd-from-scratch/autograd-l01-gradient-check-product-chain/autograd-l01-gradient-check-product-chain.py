import numpy as np

def gradient_check_product_chain(
    a: float,
    b: float,
    c: float,
    f: float,
    h: float,
) -> tuple[float, list, list, float]:
    """
    Returns loss, analytic gradients, numerical gradients, and maximum error.
    """

    l=(a*b+c)*f
    out1 = (a*b+c)*f
    out2 = [b*f,a*f,f,a*b+c]

    dla = ((((a+h)*b+c)*f) - l )/h

    dlb = ((((b+h)*a+c)*f) - l )/h
    
    dlc = (((a*b+c+h)*f) - l )/h

    dlf = (((a*b+c)*(f+h)) - l )/h
    out3 = [dla,dlb,dlc,dlf]

    out3 = np.array(out3)
    out2 = np.array(out2)

    out4 = np.max(np.abs(np.subtract(out3, out2)))

    return (out1,out2,out3,out4)