class WateringError(Exception):
    pass


class Plant:
    def __init__(self, name: str, water: int, sun: int):
        self.name = name
        self.water = water
        self.sun = sun


class GardenManager:
    tank = 2

    def __init__(self):
        self.plants = []

    def add_plant(self, garden):
        """
        Adds a plant to the garden management system.

        :param garden: Plant object to be added
        """
        if not garden.name:
            print("Error adding plant: Plant name cannot be empty!")
            return
        self.plants.append(garden)
        print(f"Added {garden.name} successfully")

    def watering(self):
        """
        Waters all plants in the garden.

        :param self: Description
        """
        try:
            for plant in self.plants:
                plant.water += 1
                GardenManager.tank -= 1
                print(f"Watering {plant.name} - success")
        except WateringError as e:
            print(f"Caught GardenError: {e}")
        finally:
            print("Closing watering system (cleanup)")


def check_plant_health(plant_name: str, water_level: int, sun_hours: int):
    try:
        if not plant_name:
            raise ValueError("Plant name cannot be empty!")
        if (water_level > 10):
            raise ValueError(f"Water level {water_level} is too high (max 10)")
        if (sun_hours < 2):
            raise ValueError(
                            "Sunlight hours "
                            f"{sun_hours} is too low (min 2)")
        print(
                f"{plant_name}: healthy (water: {water_level},"
                f"sun: {sun_hours})")
    except ValueError as e:
        print(f"Error checking {plant_name}: {e}")


def check_tank():
    try:
        if GardenManager.tank <= 0:
            raise WateringError("Not enough water in tank")
    except WateringError as e:
        print(f"Caught GardenError: {e}")


if __name__ == "__main__":
    tomato = Plant("tomato", 4, 8)
    lettuce = Plant("lettuce", 14, 3)
    food = Plant("", 5, 3)
    garden = GardenManager()
    print("=== Garden Management System ===\n")
    garden.add_plant(tomato)
    garden.add_plant(lettuce)
    garden.add_plant(food)
    print("\nWatering plants...")
    garden.watering()
    print("\nChecking plant health...")
    for p in garden.plants:
        check_plant_health(p.name, p.water, p.sun)
    print("\nTesting error recovery...")
    check_tank()
    print("System recovered and continuing...")
    print("\nGarden management system test complete!")
