import numpy as np

def finite_difference_derivative(coefficients: list, x: float, h: float) -> tuple[float, float, float]:
    """
    Returns the value at x, the value at x plus h, and the estimated slope.
    """
    inp = np.array(coefficients)
    len_inp = len(inp)

    def cal_func(x):
        fx = 0 
        for i in range(len_inp):
            val = inp[i]*x**i
            fx = fx+ val  
        return fx

    fx = cal_func(x)
    fx_h = cal_func(x+h)

    slope = (fx_h - fx)/h

    return (fx,fx_h,slope)
    

    
        
