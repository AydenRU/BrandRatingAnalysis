import csv

import pytest

from csv_d.read_csv import generator_read_csv_file


class TestGeneratorReadCsvFile:

    @pytest.mark.parametrize(
        ("path", 'types'),
        [
            ("", pytest.raises(csv.Error)),
            (".csv", pytest.raises(FileNotFoundError))
        ]
    )
    def test_generator_read_csv_file(self,
                                     path: str,
                                     types):
        with types:
            next(generator_read_csv_file(path))

