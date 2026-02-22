def garden_operations(error_type):
    """
    Simulates different garden operations that can raise various errors.

    :param error_type: Type of error to simulate. Can be one of \
                       "ValueError", "ZeroDivisionError", \
                       "FileNotFoundError", "KeyError".
    """
    if error_type == "ValueError":
        print(int("abs"))
    elif error_type == "ZeroDivisionError":
        print(10 / 0)
    elif error_type == "FileNotFoundError":
        open("missing.txt", "r")
    elif error_type == "KeyError":
        data = {'name': "ahmed", 'lastName': "addy"}
        print(data["_plant"])


def test_error_types():
    """
    Tests the garden_operations function for different error types.
    """
    print("Testing ValueError...")
    try:
        garden_operations("ValueError")
    except ValueError:
        print("Caught ValueError: invalid literal for int()")
    print("")
    print("Testing ZeroDivisionError...")
    try:
        garden_operations("ZeroDivisionError")
    except ZeroDivisionError:
        print("Caught ZeroDivisionError: division by zero")
    print("")
    print("Testing FileNotFoundError...")
    try:
        garden_operations("FileNotFoundError")
    except (FileNotFoundError, IsADirectoryError):
        print("Caught FileNotFoundError: No such file 'missing.txt'")
    print("")
    print("Testing KeyError...")
    try:
        garden_operations("KeyError")
    except KeyError:
        print("Caught KeyError: 'missing\\_plant'")
    print("")
    print("Testing multiple errors together...")
    try:
        garden_operations("ZeroDivisionError")
    except (ValueError, ZeroDivisionError, FileNotFoundError, KeyError):
        print("Caught an error, but program continues!")


if __name__ == "__main__":
    print("=== Garden Error Types Demo ===")
    print("")
    test_error_types()
    print("")
    print("All error types tested successfully!")
