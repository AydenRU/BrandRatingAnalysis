import csv

from typing import Generator


def generator_read_csv_file(path: str) -> Generator[dict, None, None]:
    """Читает .csv_d file и возвращает объект генератор (Построчно выводит строку в формате dict)"""
    try:
        if not path.endswith(".csv"):
            type_file = path[-4:]
            raise csv.Error(type_file)
        with open(path, 'r') as csv_file:
            file = csv.DictReader(csv_file)
            for row in file:
                yield row

    except FileNotFoundError as error:
        text = f"Файл не был найден или не существует : {error}"
        raise FileNotFoundError(text)
    except csv.Error as error:
        text = f"Данный файл не соответствует формату .csv: {error}"
        raise csv.Error(text)
    except Exception as error:
        raise Exception(error)
