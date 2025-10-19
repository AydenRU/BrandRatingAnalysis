from abc import ABC, abstractmethod

from csv_d.read_csv import generator_read_csv_file


class BaseServices(ABC):

    def __init__(self, paths: list[str] = None):
        self.paths = paths
        self.data_files = list()

    @abstractmethod
    def activate_script(self):
        pass

    @abstractmethod
    def __sorted_output_file(self, data):
        pass

    def read_files(self) -> None:
        """Запись данных с файла"""
        for file in self.paths:
            read = generator_read_csv_file(file)
            for element in read:
                self.data_files.append(element)
        return None