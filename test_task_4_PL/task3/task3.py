"""
На вход в качестве аргументов программы поступают три пути к файлу
values.json содержит результаты прохождения тестов с уникальными id
tests.json содержит структуру для построения отчета на основе прошедших тестов
report.json - сюда записывается результат
Программа, формирует файл report.json с заполненными полями value для структуры tests.json на основании values.json.
"""

import sys
import json


def fill_values(node, values_dict):
    if isinstance(node, dict):
        if "id" in node and "value" in node:
            node["value"] = values_dict.get(str(node["id"]), None)
        for key in node:
            fill_values(node[key], values_dict)
    elif isinstance(node, list):
        for item in node:
            fill_values(item, values_dict)


def main():
    values_file = sys.argv[1]
    tests_file = sys.argv[2]
    report_file = sys.argv[3]

    with open(values_file, "r", encoding="utf-8") as f:
        values_data = json.load(f)

    values_list = values_data["values"]

    values_dict = {str(item["id"]): item["value"] for item in values_list}

    with open(tests_file, "r", encoding="utf-8") as f:
        tests_data = json.load(f)

    fill_values(tests_data, values_dict)

    with open(report_file, "w", encoding="utf-8") as f:
        json.dump(tests_data, f, indent=4, ensure_ascii=False)


if __name__ == "__main__":
    main()


"""
пример тестового запуска
python3 task3.py values.json tests.json report.json
Ожидаемы результат:
формирование файла report.json с заполненными полями value
Полученный результат:
формирование файла report.json с заполненными полями value
"""
