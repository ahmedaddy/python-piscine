def check_temperature(temp_str: str) -> int:
    """
    Validates a temperature string and make sure it is within
    the acceptablee range for plants (0–40°C).
    """
    try:
        temp = int(temp_str)
    except ValueError:
        print(f"Error: '{temp_str}' is not a valid number")
        return None

    try:
        if temp < 0:
            raise ValueError(f"{temp}°C is too cold for plants (min 0°C)")
        if temp > 40:
            raise ValueError(f"{temp}°C is too hot for plants (max 40°C)")

        return temp

    except ValueError as e:
        print(f"Error: {e}")
        return None


def test_temperature_input():
    print("=== Garden Temperature Checker ===")
    print("")
    test_values = ["25", "abc", "100", "-50"]

    for value in test_values:
        print(f"Testing temperature: {value}")
        result = check_temperature(value)

        if result is not None:
            print(f"Temperature {result}°C is perfect for plants!")
        print("")

    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature_input()
