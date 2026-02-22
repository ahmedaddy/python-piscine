import math


def create_position(x: int, y: int, z: int) -> tuple:
    return (x, y, z)


def calc_distance(t1: tuple, t2: tuple) -> float:
    x1, y1, z1 = t1
    x2, y2, z2 = t2
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2 + (z2 - z1) ** 2)


def pars_coord(coord: str) -> tuple | None:
    try:
        c = coord.split(",")
        x = int(c[0])
        y = int(c[1])
        z = int(c[2])
        return (x, y, z)
    except ValueError as e:
        (message,) = e.args
        print(f"Parsing invalid coordinates: \"{coord}\"")
        print(f"Error parsing coordinates: {message}")
        print(f"Error details - Type: ValueError, Args : {e.args}")
        return None


if __name__ == "__main__":
    print("=== Game Coordinate System ===")
    print("")
    pos = create_position(10, 20, 5)
    print(f"Position created: {pos}")
    origin = (0, 0, 0)
    dist = calc_distance(origin, pos)
    print(f"Distance between {origin} and {pos}: {dist:.2f}")
    print("")
    coord_str = "3,4,0"
    print(f'Parsing coordinates: "{coord_str}"')
    parsed_pos = pars_coord(coord_str)
    if parsed_pos:
        print(f"Parsed position: ({", ".join(coord_str.split(","))})")
        dist = calc_distance(origin, parsed_pos)
        print(f"Distance between {origin} and {parsed_pos}: {dist:.1f}")
    print("")
    bad_input = "abc,def,ghi"
    pars_coord(bad_input)
    print("")
    print("Unpacking demonstration:")
    x, y, z = parsed_pos
    print(f"Player at x={x}, y={y}, z={z}")
    print(f"Coordinates: X={x}, Y={y}, Z={z}")
