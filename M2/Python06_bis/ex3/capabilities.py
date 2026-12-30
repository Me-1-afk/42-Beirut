from abc import ABC, abstractmethod


class TransormCapability(ABC):
    def __init__(self) -> None:
        self._transform = False

    @abstractmethod
    def transform(self) -> str:
        pass

    @abstractmethod
    def revert(self) -> str:
        pass
