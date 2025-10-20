from abc import ABC, abstractmethod

from csv_d.read_csv import generator_read_csv_file


class BaseServices(ABC):

    def __init__(self, paths: list[str]):
        self.paths = paths               # атрибут хранящий путь к указанным в параметре --files - .csv файлы
        self.data_files = list()         # атрибут хранящий в себе прочитанные данные из .csv файла

    @abstractmethod
    def activate_script(self):
        pass

    def read_files(self) -> None:
        "Запись данных с файла в атрибут класса"
        for file in self.paths:
            read = generator_read_csv_file(file)
            for element in read:
                self.data_files.append(element)
        return None