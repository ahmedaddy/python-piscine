class SecurePlant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self._height = SecurePlant.set_height(height)
        self._age = SecurePlant.set_age(age)

    def set_height(self, new_height: int) -> None:
        if new_height >= 0:
            self._height = new_height
            print(f"Height updated: {new_height}cm [OK]")
        else:
            print(
                "Invalid operation attempted: height "
                f"{new_height}cm [REJECTED]")
            print("Security: Negative height rejected")

    def set_age(self, new_age: int) -> None:
        if new_age >= 0:
            self._age = new_age
            print(f"Age updated: {new_age} days [OK]")
        else:
            print("Invalid operation attempted: age "
                  f"{new_age} days [REJECTED]")
            print("Security: Negative age rejected")

    def get_height(self) -> int:
        return self._height

    def get_age(self) -> int:
        return self._age


if __name__ == "__main__":
    p = SecurePlant("Rose", 4, 6)
    print(f"Plant created: {p.name}")
    p.set_height(25)
    p.set_age(30)
    print("")
    p.set_height(-5)
    print("")
    print(f"Current plant: {p.name} ({p.get_height()}cm, {p.get_age()} days)")
