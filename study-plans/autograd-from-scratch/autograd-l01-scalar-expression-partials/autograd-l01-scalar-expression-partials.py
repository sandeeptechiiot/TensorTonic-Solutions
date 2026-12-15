def scalar_expression_partials(a: float, b: float, c: float, h: float) -> tuple[float, float, float, float]:
    """
    Returns the expression value and numerical partials for a, b, and c.
    """
    out1 = a*b+c
    out2 = (((a+h)*b+c) - out1)/h
    out3 = (((b+h)*a+c) - out1)/h
    out4 = ((a*b+c+h)- out1)/h
    return (out1,out2,out3,out4)
        
        
        
        
