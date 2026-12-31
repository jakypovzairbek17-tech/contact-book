import json
from pathlib import Path

FILE = Path("contacts.json")


def load():
    if FILE.exists():
        return json.loads(FILE.read_text(encoding="utf-8"))
    return {}


def save(contacts):
    FILE.write_text(json.dumps(contacts, ensure_ascii=False, indent=2), encoding="utf-8")


def main():
    contacts = load()
    while True:
        choice = input("1) Кошуу 2) Тизме 3) Өчүрүү 0) Чыгуу: ")
        if choice == "1":
            name = input("Аты: ")
            contacts[name] = input("Телефон: ")
            save(contacts)
        elif choice == "2":
            for name, phone in contacts.items():
                print(f"{name}: {phone}")
        elif choice == "3":
            if contacts.pop(input("Аты: "), None) is None:
                print("Табылган жок")
            save(contacts)
        elif choice == "0":
            break


if __name__ == "__main__":
    main()
