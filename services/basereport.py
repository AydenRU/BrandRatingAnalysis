from abc import ABC, abstractmethod


class BaseServices(ABC):

    def __init__(self, paths: list[str]):
        self.paths = paths

    @abstractmethod
    def activate_script(self):
        pass