import tabulate
from services.basereport import BaseServices


class AverageRating(BaseServices):

    def activate_script(self) -> str:
        """Генерация отчета с сортировкой по среднему рейтингу"""
        data = list()
        company = dict()

        self.read_files()

        for element in self.data_files:
            company.setdefault(element['brand'], []).append(float(element['rating']))

        for name, values in company.items():
            data.append((name, round(sum(values) / len(values), 2)))

        self.__sorted_output_file(data)
        return tabulate.tabulate(data, headers=('brand', 'rating'), showindex=range(1, len(data) + 1), tablefmt='grid')

    def __sorted_output_file(self, data: list[dict]) -> None:
        """Сортировка по среднему рейтингу от большего к меньшему"""
        return data.sort(key=lambda x: x[1], reverse=True)
