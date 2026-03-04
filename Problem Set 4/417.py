#########################################################################################################

'''
Problem 417: 510718. Radar Coverage
A radar is placed at point (0, 0) with coverage radius R. 
An airplane flies along a straight segment from point A(x_1, y_1) to point B(x_2, y_2). 
Find the length of the trajectory segment that lies inside (or on the boundary of) the radar circle.

Input format
The first line contains real number R. 
The second line contains x_1, y_1. 
The third line contains x_2, y_2.

Output format
Print one real number: the required length. Absolute or relative error of 10^(-6) is accepted.

Examples
Input
5
-10 0
10 0
Output
10.0000000000
Input
3
4 0
8 0
Output
0.0000000000
Input
4
0 0
3 0
Output
3.0000000000


'''

#########################################################################################################
import math

def solve():
    try:
        r = float(input())
        x1, y1 = map(float, input().split())
        x2, y2 = map(float, input().split())
    except EOFError:
        return

    dx = x2 - x1
    dy = y2 - y1
    
    # Коэффициенты квадратного уравнения at^2 + bt + c = 0
    # Находим пересечение прямой P(t) = A + t*D с окружностью x^2 + y^2 = R^2
    a = dx*dx + dy*dy
    b = 2 * (x1*dx + y1*dy)
    c = x1*x1 + y1*y1 - r*r
    
    if a == 0: # Точка, а не отрезок
        print(f"{math.isqrt(x1*x1 + y1*y1 <= r*r):.10f}")
        return

    # Дискриминант
    d = b*b - 4*a*c
    
    if d <= 0:
        # Либо касательная, либо вообще не пересекает
        print(f"{0.0:.10f}")
        return
    
    # Корни t - это моменты времени (от 0 до 1) входа и выхода
    t1 = (-b - math.sqrt(d)) / (2*a)
    t2 = (-b + math.sqrt(d)) / (2*a)
    
    # Нам нужен только тот участок [t1, t2], который попадает в [0, 1]
    t_start = max(0, t1)
    t_end = min(1, t2)
    
    if t_start < t_end:
        # Длина = часть пути * общую длину отрезка
        segment_len = math.sqrt(dx*dx + dy*dy)
        result = (t_end - t_start) * segment_len
        print(f"{result:.10f}")
    else:
        print(f"{0.0:.10f}")

solve()