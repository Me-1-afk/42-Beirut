import importlib
import os


def main() -> None:
    print("REAGENT STATUS: Loading reagents...\n")
    print("Checking dependencies:")
    reagents = {
        "pandas": "Data manipulation ready",
        "numpy": "Numerical computation ready",
    }
    all_present = True
    for name, description in reagents.items():
        try:
            module = importlib.import_module(name)
        except ImportError as error:
            print(f"[MISSING] {name} - {error}")
            all_present = False
        else:
            print(f"[OK] {name} ({module.__version__}) - {description}")

    print()
    print("pip vs Poetry:")
    print("requirements.txt declares what to install; pip resolves it at install time.")
    print("pyproject.toml declares the same constraints; and Poetry pins the resolved")
    print("versions in poetry.lock so every install is identical.")

    if all_present:
        print("\nAll reagents present and accounted for.")
    else:
        folder = os.path.dirname(os.path.abspath(__file__))
        print("\nChoose one installation method from this directory:")
        print(f'cd "{folder}"')
        print("With pip in your active virtual environment:")
        print("  python -m pip install -r requirements.txt")
        print("  python loading.py")
        print("With Poetry:")
        print("  poetry install")
        print("  poetry run python loading.py")


if __name__ == "__main__":
    main()
