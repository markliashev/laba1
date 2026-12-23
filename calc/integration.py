def function(func, i):
    match func:
        case 'ratio': return i/(i+1)
        case 'root': return (i**2+1)**0.5

def integrate(func, lbound, ubound, steps):
    result = 0
    step = (ubound-lbound)/steps
    for i in range(steps):
        result += function(func,lbound+step*i)*step
    return round(result, 4)