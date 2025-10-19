import argparse

from services.average_rating import AverageRating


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
    b = AverageRating(flags.files)
    print(b.activate_script())







