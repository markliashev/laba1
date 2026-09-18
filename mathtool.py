a = int(input())
b = int(input())
c = int(input())
d=0

if all([abs(a)<=10000,abs(b)<=10000,abs(c)<=10000]):
    x1 = (-b + (b**2 - 4*a*c))/2*a
    x2 = (-b - (b**2 - 4*a*c))/2*a
    print(x1)
    print(x2)