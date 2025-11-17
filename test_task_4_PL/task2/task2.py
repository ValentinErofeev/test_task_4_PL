"""
Программа, которая рассчитывает положение точек относительно эллипса.
Координаты центра эллипса и его радиусы считываются из файла 1.
Координаты точек считываются из файла 2.
соответствия ответов:
○ 0 - точка лежит на окружности
○ 1 - точка внутри
○ 2 - точка снаружи.
"""

import sys
from decimal import Decimal, getcontext

getcontext().prec = 80


def ellipse(file_path):
    with open(file_path, "r") as f:
        x0, y0 = f.readline().split()
        a, b = f.readline().split()
    return Decimal(x0), Decimal(y0), Decimal(a), Decimal(b)


def dot(file_path):
    points = []
    with open(file_path, "r") as f:
        for line in f:
            if line.strip():
                x, y = line.split()
                points.append((Decimal(x), Decimal(y)))
    return points


def point_of_view(x0, y0, a, b, x, y):
    ellipse_formula = ((x - x0) ** 2) / (a ** 2) + ((y - y0) ** 2) / (b ** 2)
    if ellipse_formula == 1:
        return 0
    elif ellipse_formula < 1:
        return 1
    else:
        return 2


def main():
    circle = sys.argv[1]
    points = sys.argv[2]

    x0, y0, a, b = ellipse(circle)
    points = dot(points)

    for x, y in points:
        print(point_of_view(x0, y0, a, b, x, y))


if __name__ == "__main__":
    main()


"""
пример тестового запуска
python3 task2.py circle.txt dot.txt
Ожидаемы результат:
0
1
2
Полученный результат:
0
1
2
"""
