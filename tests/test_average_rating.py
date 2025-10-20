import pytest

from services.average_rating import AverageRating


class MockAverageRating(AverageRating):

    def read_files(self) -> None:
        data = [
            {"brand": "apple", "rating": '4.5'},
            {"brand": "apple", "rating": '4.6'},
            {"brand": "xiaomi", "rating": '3.5'},
            {"brand": "samsung", "rating": '5.5'},
            {"brand": "xiaomi", "rating": '3.0'},
        ]
        self.data_files = data

        self.read_files = lambda: None
        return

class MockAverageRatingValueError(AverageRating):

    def read_files(self) -> None:
        data = [
            {"brand": "apple", "rating": 'fgfda'},
        ]
        self.data_files = data

        self.read_files = lambda: None
        return

class MockAverageRatingKeyError(AverageRating):

    def read_files(self) -> None:
        data = [
            {"": "apple", "rating": '4.5'},
        ]
        self.data_files = data

        self.read_files = lambda: None
        return

@pytest.fixture()
def create_test_object():
    return MockAverageRating(paths=[])

@pytest.fixture()
def create_test_value_error():
    return MockAverageRatingValueError(paths=[])

@pytest.fixture()
def create_test_key_error():
    return MockAverageRatingKeyError(paths=[])

class TestAverageRating:
    def test_average_rating_name(self, create_test_object: MockAverageRating):

        func_test = create_test_object.activate_script()
        split_table = func_test.splitlines()
        assert "samsung" in split_table[3]
        assert "apple" in split_table[5]
        assert "xiaomi" in split_table[7]

    def test_average_rating_rating(self, create_test_object: MockAverageRating):

        func_test = create_test_object.activate_script()
        split_table = func_test.splitlines()
        assert "5.5" in split_table[3]
        assert "4.55" in split_table[5]
        assert "3.25" in split_table[7]

class TestAverageRatingException:

    def test_average_rating_exception_ValueError(self, create_test_value_error: MockAverageRatingValueError):

        with pytest.raises(ValueError):
            assert create_test_value_error.activate_script()

    def test_average_rating_exception_KeyError(self, create_test_key_error: MockAverageRatingKeyError):

        with pytest.raises(KeyError):
            assert create_test_key_error.activate_script()






