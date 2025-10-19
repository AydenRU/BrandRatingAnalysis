from services.basereport import BaseServices

from csv_d.read_csv import generator_read_csv_file

class AverageRating(BaseServices):

    def activate_script(self):
        "Генерация отчета"
        answer = list()
        for file in self.paths:
            read = generator_read_csv_file(file)
            for element in read:
                answer.append(element)
        self.__sorted_output_file(answer)
        return answer

    def __sorted_output_file(self, data: list[dict]):
        """Сортировка конечного списка"""
        return data.sort(key=lambda x: x["rating"])