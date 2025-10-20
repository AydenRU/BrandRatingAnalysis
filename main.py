import argparse

from core.reports import reports

if __name__ == "__main__":
    command = argparse.ArgumentParser(description="Команда собирает N - file формата .csv. Сортирует и возвращает отчет.")
    command.add_argument("--files",
                         nargs="+",
                         type=str)
    command.add_argument("--report",
                         nargs="?",
                         type=str)
    flags = command.parse_args()
    try:
        if flags.report in reports:
            service = reports[flags.report](flags.files)
            print(service.activate_script())
        else:
            raise Exception("Error: Данного report не существует")
    except Exception as error:
        print(error)









