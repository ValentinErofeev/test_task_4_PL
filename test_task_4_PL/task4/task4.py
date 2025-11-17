"""
Дан массив целых чисел nums.
Программа, выводит минимальное количество ходов, требуемых для приведения всех элементов массива к одному числу.
За один ход можно уменьшить или увеличить число массива на 1.
Имеется ограничение по максимальному количеству ходов – 20.
Необходимо вывести минимальное количество ходов. В случае, если за 20 ходов это сделать невозможно,
необходимо вывести соответствующее сообщение:
'20 ходов недостаточно для приведения всех элементов массива к одному числу'
"""

import sys


def numbers(file_path):
    nums = []
    with open(file_path, "r") as f:
        for line in f:
            line = line.strip()
            if line:
                nums.append(int(line))
    return nums


def amount_steps(nums):
    sort_nums = sorted(nums)
    n = len(sort_nums)

    median = sort_nums[n // 2]

    steps = sum(abs(x - median) for x in sort_nums)
    return steps


def main():
    nums_file = sys.argv[1]
    nums = numbers(nums_file)
    steps = amount_steps(nums)

    if steps > 20:
        print("20 ходов недостаточно для приведения всех элементов массива к одному числу")
    else:
        print(steps)


if __name__ == "__main__":
    main()

"""
примеры тестовых запусков
тест 1:
python3 task4.py numbers_1.txt
Ожидаемы результат: 8
Полученный результат: 8
тест 2:
python3 task4.py numbers_2.txt
Ожидаемы результат: 20 ходов недостаточно для приведения всех элементов массива к одному числу
Полученный результат: 20 ходов недостаточно для приведения всех элементов массива к одному числу
"""