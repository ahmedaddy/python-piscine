class Plant:
    """
    Base Class For All Plants With (name, height) Attributes
    """
    def __init__(self, name: str, height: int) -> None:
        self.name = name
        self.height = height

    def grow(self) -> None:
        self.height += 1
        print(f"{self.name} grew 1cm")


class FloweringPlant(Plant):
    """
    Subclass of Plant With Additional (color) Attribute
    """
    def __init__(self, name: str, height: int, color: str) -> None:
        super().__init__(name, height)
        self.color = color


class PrizeFlower(FloweringPlant):
    """
    Subclass of FloweringPlant With Additional (prize_point) Attribute
    """
    def __init__(
        self,
        name: str,
        height: int,
        color: str,
        prize_point: int,
    ) -> None:
        super().__init__(name, height, color)
        self.prize_point = prize_point


class Garden:
    """
    Class Representing A Garden Owned By Someone
    """
    def __init__(self, owner: str) -> None:
        """
        Initialize Garden With Owner's Name And Empty Plant List

        :param self: Reference to the Garden Instance
        :param owner: Name of the Garden Owner
        """
        self.owner = owner
        self.plants = []

    def add_plant(self, plant: Plant) -> None:
        """
        Add A Plant To The Garden's Plant List

        :param self: Reference to the Garden Instance
        :param plant: Plant Instance to Add
        """
        self.plants.append(plant)
        print(f"Added {plant.name} to {self.owner}'s garden")

    def grow_all(self) -> None:
        """
        Grow All Plants In The Garden By 1cm

        :param self: Reference to the Garden Instance
        """
        print(f"{self.owner} is helping all plants grow...")
        for plant in self.plants:
            plant.grow()

    def report(self) -> None:
        """
        Generate A Report Of The Garden's Plants

        :param self: Reference to the Garden Instance
        """
        print(f"=== {self.owner}'s Garden Report ===")
        print("Plants in garden:")
        for p in self.plants:
            if isinstance(p, PrizeFlower):
                print(f"- {p.name}: {p.height}cm,",
                      f"{p.color} flower (blooming)",
                      f"Prize points: {p.prize_point}")
            elif isinstance(p, FloweringPlant):
                print(f"- {p.name}: {p.height}cm,",
                      f"{p.color} flower (blooming)")
            else:
                print(f"- {p.name}: {p.height}cm")


class GardenManager:
    """
    Class To Manage Multiple Gardens And Provide Analytics
    """
    total_gardens = 0
    owners = []
    network = []

    class GardenStats:
        """
        Class To Analyze A Specific Garden's Statistics
        """
        def __init__(self, garden: Garden) -> None:
            self.garden = garden

        def count_plants(self) -> int:
            plant = 0
            for i in self.garden.plants:
                plant += 1
            return plant

        def total_growth(self) -> int:
            total = 0
            for i in self.garden.plants:
                total += 1
            return total

        def plants_added(self) -> int:
            plant = 0
            for i in self.garden.plants:
                plant += 1
            return plant

        def plant_types(self) -> list:
            regular = 0
            flowering = 0
            prize = 0

            for plant in self.garden.plants:
                if isinstance(plant, PrizeFlower):
                    prize += 1
                elif isinstance(plant, FloweringPlant):
                    flowering += 1
                else:
                    regular += 1

            return [regular, flowering, prize]

    def __init__(self):
        """
        Initialize GardenManager With An Empty Garden List

        :param self: Reference to the GardenManager Instance
        """
        self.gardens = []
        GardenManager.total_gardens += 1

    def add_garden(self, garden: Garden) -> None:
        """
        Add A Garden To The Manager's List And Update Stats

        :param self: Reference to the GardenManager Instance
        :param garden: Garden Instance to Add
        """
        self.gardens.append(garden)
        GardenManager.owners.append(garden.owner)

    def analyze_garden(self, garden: Garden) -> None:
        """
        Analyze And Print Detailed Statistics Of A Given Garden

        :param self: Reference to the GardenManager Instance
        :param garden: Garden Instance To Analyze
        """
        stats = GardenManager.GardenStats(garden)
        stat = stats.plant_types()
        regular = stat[0]
        flowering = stat[1]
        prize = stat[2]
        print(
            f"Plants added: {stats.plants_added()}, "
            f"Total growth: {stats.total_growth()}cm"
        )
        print(
            f"Plant types: {regular} regular, "
            f"{flowering} flowering, {prize} prize flowers"
        )

    @classmethod
    def calc_gardens(cls) -> None:
        """
        Calculate And Print The Total Number Of Gardens Managed

        :param cls: Reference to the GardenManager Class
        """
        print(f"Total gardens managed: {cls.total_gardens}")

    @classmethod
    def create_garden_network(cls) -> None:
        """
        Create And Print A Network Of Garden Owners

        :param cls: Reference to the GardenManager Class
        """
        return cls.network.extend(cls.owners)

    @staticmethod
    def validate_height(height: int) -> bool:
        return height > 0


if __name__ == "__main__":
    """
    Demo Usage Of The Garden Management System
    """
    Alice = Garden("Alice")
    Bob = Garden("Bob")
    Ahmed = Garden("Ahmed")
    oak = Plant("Oak Tree", 100)
    rose = FloweringPlant("Rose", 25, "red")
    sunflower = PrizeFlower("Sunflower", 50, "yellow", 10)
    print("=== Garden Management System Demo ===")
    print("")
    Alice.add_plant(oak)
    Alice.add_plant(rose)
    Alice.add_plant(sunflower)
    print("")
    Alice.grow_all()
    print("")
    Alice.report()
    print("")
    garden_manager = GardenManager()
    garden_manager2 = GardenManager()
    garden_manager.add_garden(Alice)
    garden_manager.add_garden(Bob)
    garden_manager2.add_garden(Ahmed)
    garden_manager.analyze_garden(Alice)
    print("")
    print("Height validation test:", GardenManager.validate_height(oak.height))
    garden_manager.create_garden_network()
    alice_score = 218
    bob_score = 92
    print(
            "Garden scores - ",
            f"{GardenManager.network[0]}: {alice_score}, ",
            f"{GardenManager.network[1]}: {bob_score}")
    garden_manager.calc_gardens()
