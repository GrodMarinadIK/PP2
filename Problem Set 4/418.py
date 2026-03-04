#########################################################################################################

'''
Problem 418: 510719. Mirror Reflection
A light ray starts at point A(x_1, y_1), reflects from the axis Ox (mirror), 
and then reaches point B(x_2, y_2). 
Find the reflection point on Ox that satisfies the law of reflection (angle of incidence equals angle of reflection).

Input format
The first line contains x_1, y_1 of point A. 
The second line contains x_2, y_2 of point B.

Output format
Print two real numbers x, y — the reflection point coordinates. 
For this problem, y = 0. Absolute or relative error of 10^-6 is accepted.

Examples
Input
0 2
4 2
Output
2.0000000000 0.0000000000
Input
-1 3
5 1
Output
3.5000000000 0.0000000000
Input
2 5
-2 1
Output
-1.3333333333 0.0000000000


'''

#########################################################################################################
def solve():
    try:
        # Читаем x1, y1
        x1, y1 = map(float, input().split())
        # Читаем x2, y2
        x2, y2 = map(float, input().split())
    except EOFError:
        return

    # Нам нужны абсолютные значения y, чтобы формула работала, 
    # даже если обе точки выше или ниже оси Ox
    y1_abs = abs(y1)
    y2_abs = abs(y2)
    
    # Формула из подобия треугольников
    # (x - x1) / y1_abs = (x2 - x) / y2_abs
    # x * y2_abs - x1 * y2_abs = x2 * y1_abs - x * y1_abs
    # x * (y1_abs + y2_abs) = x2 * y1_abs + x1 * y2_abs
    
    rx = (x2 * y1_abs + x1 * y2_abs) / (y1_abs + y2_abs)
    ry = 0.0
    
    print(f"{rx:.10f} {ry:.10f}")

solve()