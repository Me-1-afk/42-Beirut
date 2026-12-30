from abc import ABC, abstractmethod
from .capabilities import TransormCapability


class Creature(ABC):
    def __init__(self, name: str, type: str) -> None:
        self._name = name
        self._type = type

    def get_name(self) -> str:
        return self._name

    @abstractmethod
    def attack(self) -> str:
        pass

    def describe(self) -> str:
        return f"{self.get_name()} is a {self._type} type Creature"


class Flameling(Creature):
    def __init__(self) -> None:
        Creature.__init__(self, "Flameling", "Fire")

    def attack(self) -> str:
        return f"{self.get_name()} uses Ember!"


class Pyrodon(Creature):
    def __init__(self) -> None:
        Creature.__init__(self, "Pyrodon", "Fire/Flying")

    def attack(self) -> str:
        return f"{self.get_name()} uses Flamethrower!"


class Shiftling(Creature, TransormCapability):
    def __init__(self) -> None:
        Creature.__init__(self, "Shiftling", "Normal")
        TransormCapability.__init__(self)

    def attack(self) -> str:
        if self._transform:
            return f"{self.get_name()} performs a boosted strike!"
        else:
            return f"{self.get_name()} attacks normally."

    def transform(self) -> str:
        self._transform = True
        return f"{self.get_name()} shifts into a sharper form!"

    def revert(self) -> str:
        self._transform = False
        return f"{self.get_name()} returns to normal"


class Morphagon(Creature, TransormCapability):
    def __init__(self) -> None:
        Creature.__init__(self, "Morphagon", "Normal/Dragon")
        TransormCapability.__init__(self)

    def attack(self) -> str:
        if self._transform:
            return f"{self.get_name()} unleashes a devastating morph strike!"
        else:
            return f"{self.get_name()} attacks normally."

    def transform(self) -> str:
        self._transform = True
        return f"{self.get_name()} morphs into a dragonic battle form!"

    def revert(self) -> str:
        self._transform = False
        return f"{self.get_name()} stabilizes its form."
