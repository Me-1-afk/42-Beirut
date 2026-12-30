#!/usr/bin/env python3
from ex3 import FlameFactory, CreatureFactory, TransformFactory
from ex3.creature import Creature
from ex4 import (
    AggressiveStrategy,
    BattleStrategy,
    InvalidStrategyError,
    NormalStrategy,
)


def run_action(
    strategy: BattleStrategy,
    creature: Creature,
) -> None:
    for line in strategy.act(creature):
        print(line)


def run_tournament(
    opponents: list[tuple[CreatureFactory, BattleStrategy]],
) -> None:
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")
    print()
    creatures: list[tuple[Creature, BattleStrategy]] = []
    for factory, strategy in opponents:
        creatures.append((factory.create_base(), strategy))
    for i in range(len(creatures)):
        for j in range(i + 1, len(creatures)):
            creature1, strategy1 = creatures[i]
            creature2, strategy2 = creatures[j]
            print("* Battle *")
            print(creature1.describe())
            print(" vs.")
            print(creature2.describe())
            print(" now fight!")
            try:
                run_action(strategy1, creature1)
                run_action(strategy2, creature2)
            except InvalidStrategyError as error:
                print(f"Battle error, aborting tournament: {error}")
                return
            print()


def main() -> None:
    print("Tournament 0 (basic)")
    print("[ (Flameling+Normal), (Shiftling+Aggressive) ]")
    run_tournament([
        (FlameFactory(), NormalStrategy()),
        (TransformFactory(), AggressiveStrategy()),
    ])
    print("Tournament 1 (error)")
    print("[ (Shiftling+Aggressive), (Flameling+Aggressive) ]")
    run_tournament([
        (TransformFactory(), AggressiveStrategy()),
        (FlameFactory(), AggressiveStrategy()),
    ])


if __name__ == "__main__":
    main()
