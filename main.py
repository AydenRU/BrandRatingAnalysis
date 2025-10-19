import argparse

from csv_d.read_csv import generator_read_csv_file


if __name__ == "__main__":
    command = argparse.ArgumentParser(description="Команда собирает N - file формата .csv. Сортирует и возвращает отчет.")
    command.add_argument("--files",
                         nargs="+",
                         type=str)
    command.add_argument("--report",
                         nargs="?",
                         type=str,
                         default="data.txt")
    flags = command.parse_args()
    read_file = generator_read_csv_file(flags.files[0])
    for i in read_file:
        print(i)







