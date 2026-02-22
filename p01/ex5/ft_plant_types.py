class Plant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age

    def display(self, typ: str, pr: str) -> None:
        """
        Display plant information.
        
        :param typ: Type of plant
        :param pr: Property to display
        """
        print(
                f"{self.name.capitalize()} ({typ.capitalize()}): "
                f"{self.height}cm, {self.age} days, {pr}", end="")
        if typ == "flower":
            print(" color")
        elif typ == "tree":
            print("cm diameter")
        elif typ == "vegetable":
            print(" harvest")


class Flower(Plant):
    def __init__(self, name, height, age, color) -> None:
        super().__init__(name, height, age)
        self.color = color

    def bloom(self) -> None:
        """
        Indicate that the flower is blooming.
        """
        print(f"{self.name.capitalize()} is blooming beautifully!")


class Tree(Plant):
    def __init__(self, name, height, age, trunk_diameter) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        """
        Indicate the shade produced by the tree.
        """
        print(f"{self.name.capitalize()} "
            f"provides {int(self.trunk_diameter * 1.56)} square meters of shade")


class Vegetable(Plant):
    def __init__(self, name, height, age, harvest_season, nutritional_value) -> None:
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value

    def vee(self) -> None:
        print(f"{self.name.capitalize()} is rich in {self.nutritional_value}")


if __name__ == "__main__":
    print("=== Garden Plant Types ===")
    print("")
    flowers = [["rose", 25, 30, "red"]]
    for f in flowers:
        flower = Flower(f[0], f[1], f[2], f[3])
        flower.display("flower", f[3])
        flower.bloom()
        print("")

    trees = [["oak", 500, 1825, 50]]
    for t in trees:
        tree = Tree(t[0], t[1], t[2], t[3])
        tree.display("tree", t[3])
        tree.produce_shade()
        print("")

    vegetables = [
                    ["tomato", 80, 90, "summer", "Vitamin C"]
                ]
    for v in vegetables:
        veg1 = Vegetable(v[0], v[1], v[2], v[3], v[4])
        veg1.display("vegetable", v[3])
        veg1.vee()
        print("")
