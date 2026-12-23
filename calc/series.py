def function(func, i):
    match func:
        case 'third': return 1/(3*(i+1))*(-1)**i
        case 'sqplus': return 1/((i+1)**2 + 1)*(-1)**i

def series(func, method, arg):
    result = 0
    match method:
        case 'terms':
            for i in range(arg):
                result += function(func, i)
        case 'eps':
            i = 0
            while True:
                addend = function(func, i)
                result += addend
                i += 1
                if abs(addend) < arg: break
    return round(result,4)