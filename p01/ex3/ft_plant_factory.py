class plants:
    def __init__(self, name: str, height: int, age: int):
        self.name = name
        self.height = height
        self.age = age

    def display(self) -> None:
        print(f"Created: {self.name} ({self.height}cm, {self.age} days)")


if __name__ == "__main__":
    i = 0
    print("=== Plant Factory Output ===")
    p = [
            plants("Rose", 25, 30),
            plants("Oak", 200, 365),
            plants("Cactus", 5, 90),
            plants("Sunflower", 80, 45),
            plants("Fern", 15, 120)
        ]
    for plant in p:
        i += 1
    for idx in range(i):
        p[idx].display()
    print(f"Total plants created: {i}")
