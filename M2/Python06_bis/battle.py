from ex3 import TransformFactory, FlameFactory, CreatureFactory


def test_factories(factory: CreatureFactory) -> None:
    base = factory.create_base()
    evolved = factory.create_evolved()

    print("Testing factory")
    print(base.describe())
    print(base.attack())
    print(evolved.describe())
    print(evolved.attack())


def test_battle(factory1: CreatureFactory, factory2: CreatureFactory) -> None:
    base1 = factory1.create_base()
    base2 = factory2.create_base()

    print("Testing battle")
    print(base1.describe())
    print(" vs.")
    print(base2.describe())
    print("] fight!")

    print(base1.attack())
    print(base2.attack())


def battle() -> None:
    test_factories(FlameFactory())
    test_factories(TransformFactory())
    test_battle(FlameFactory(), TransformFactory())


if __name__ == "__main__":
    battle()
