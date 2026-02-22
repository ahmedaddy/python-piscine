class plant_error(Exception):
    pass


def water_plants(plant_list):
    print("Opening watering system")
    if (plant_list is None):
        raise plant_error("Cannot water None - invalid plant!")
    for plant in plant_list:
        if (plant is None):
            raise plant_error("Cannot water None - invalid plant!")
        print(f"Watering {plant}")


def test_watering_system():
    print("=== Garden Watering System ===")
    print("\nTesting normal watering...")
    try:
        water_plants(["tomato", "lettuce", "carrots"])
    except plant_error as e:
        print(f"Error: {e}")
    finally:
        print("Closing watering system (cleanup)")
    print("Watering completed successfully!")
    print("\nTesting with error...")
    try:
        water_plants(["tomato", None])
    except plant_error as e:
        print(f"Error: {e}")
    finally:
        print("Closing watering system (cleanup)")
    print("\nCleanup always happens, even with errors!")


if __name__ == "__main__":
    test_watering_system()
