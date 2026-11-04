"""Team Toolkit - menu-driven program. Features are auto-loaded from features."""

import importlib
import pkgutil
import features


def load_features():
    loaded = []

    for info in pkgutil.iter_modules(features.__path__):
        module = importlib.import_module(f"features.{info.name}")

        if hasattr(module, "NAME") and hasattr(module, "run"):
            loaded.append(module)

    return sorted(loaded, key=lambda m: m.NAME)


def main():
    while True:
        items = load_features()

        print("\n=== Team Toolkit (Group 11) ===")

        for i, module in enumerate(items, 1):
            print(f"{i}. {module.NAME}")

        print("0. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "0":
            print("Goodbye!")
            break

        if choice.isdigit() and 1 <= int(choice) <= len(items):
            items[int(choice) - 1].run()
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()