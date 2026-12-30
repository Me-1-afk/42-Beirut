from ex3 import TransformFactory, TransormCapability
import typing


def capacitor() -> None:
    print("Testing Creature with transform capability")
    print(" base:")
    base = TransformFactory().create_base()
    print(base.describe())
    print(base.attack())
    base_transformer = typing.cast(TransormCapability, base)
    print(base_transformer.transform())
    print(base.attack())
    print(base_transformer.revert())

    print(" evolved:")
    base_evolved = TransformFactory().create_evolved()
    print(base_evolved.describe())
    print(base_evolved.attack())
    base_evolved_transformer = typing.cast(TransormCapability, base_evolved)
    print(base_evolved_transformer.transform())
    print(base_evolved.attack())
    print(base_evolved_transformer.revert())


if __name__ == "__main__":
    capacitor()
