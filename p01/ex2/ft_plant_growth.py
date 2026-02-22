class plant:
    def __init__(self, name: str, height: int, days: int) -> None:
        self.name = name
        self.height = height
        self.days = days

    def grow(self, add_height: int) -> None:
        self.height += add_height

    def age(self, add_age: int) -> None:
        self.days += add_age

    def get_info(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.days} days old")


if __name__ == "__main__":
    p = plant("Rose", 25, 30)
    print("=== Day 1 ===")
    p.get_info()
    print("=== Day 7 ===")
    add_height = 6
    add_age = 6
    p.grow(add_height)
    p.age(add_age)
    p.get_info()
    print(f"Growth this week: +{add_age}cm")
