#########################################################################################################

'''
Problem 419: 510720. Shortest Path Around Circle
There is a circular lake centered at (0, 0) with radius R. 
A person starts at point A(x_1, y_1) and wants to reach point B(x_2, y_2) without entering the circle. 
The path may touch the boundary. Points A and B are guaranteed to be on or outside the circle. 
Find the length of the shortest possible path.

Input format
The first line contains real number R. 
The second line contains x_1, y_1. 
The third line contains x_2, y_2.

Output format
Print one real number: the shortest path length. Absolute or relative error of 10^-6 is accepted.

Examples
Input
1
-5 0
5 0
Output
10.2006748127
Input
2
-5 3
5 3
Output
10.0000000000
Input
3
-10 0
-8 0
Output
2.0000000000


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

    # Дистанция между точками (длина прямой)
    dist_ab = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
    
    # Расстояния от центра до точек
    l1 = math.sqrt(x1*x1 + y1*y1)
    l2 = math.sqrt(x2*x2 + y2*y2)
    
    # Расстояние от центра (0,0) до отрезка AB
    # Используем формулу высоты треугольника или проекцию
    # Но проще проверить через углы
    
    # Угол между OA и OB
    dot_product = (x1*x2 + y1*y2) / (l1*l2)
    # Ограничиваем для acos из-за погрешностей
    dot_product = max(-1.0, min(1.0, dot_product))
    gamma = math.acos(dot_product)
    
    # Углы касательных
    alpha1 = math.acos(r / l1)
    alpha2 = math.acos(r / l2)
    
    # Если угол между точками меньше суммы углов касательных, 
    # значит озеро не преграждает путь прямой линии
    if gamma <= alpha1 + alpha2:
        print(f"{dist_ab:.10f}")
    else:
        # Идем в обход
        s1 = math.sqrt(l1*l1 - r*r)
        s2 = math.sqrt(l2*l2 - r*r)
        arc_angle = gamma - alpha1 - alpha2
        arc_len = r * arc_angle
        print(f"{s1 + s2 + arc_len:.10f}")

solve()