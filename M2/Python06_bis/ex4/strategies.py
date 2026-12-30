from abc import ABC, abstractmethod
from ex3.creature import Creature
from ex3 import TransormCapability
import typing


class InvalidStrategyError(Exception):
    pass


class BattleStrategy(ABC):

    @abstractmethod
    def act(self, creature: Creature) -> list[str]:
        pass

    @abstractmethod
    def is_valid(self, creature: Creature) -> bool:
        pass


class NormalStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        return True

    def act(self, creature: Creature) -> list[str]:
        return [creature.attack()]


class AggressiveStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, TransormCapability)

    def act(self, creature: Creature) -> list[str]:
        if self.is_valid(creature):
            transformer = typing.cast(TransormCapability, creature)
            return [transformer.transform(), creature.attack(),
                    transformer.revert()]
        else:
            raise InvalidStrategyError("Invalid Creature "
                                       f"'{creature.get_name()}'"
                                       " for this aggressive strategy"
                                       )
