import sys


def get_value(x: tuple) -> int:
    """
    Get the value from a tuple.

    :param x: Input tuple
    :type x: tuple
    :return: Value from the tuple
    :rtype: int
    """
    return x[1]


def pars_inventory(args: list) -> dict:
    """
    Parse inventory items from command line arguments.

    :param args: List of inventory items in "name:quantity" format
    :type args: list
    :return: Parsed inventory dictionary
    :rtype: dict
    """
    inventory = {}
    for item in args:
        try:
            name, quant = item.split(":")
            quant = int(quant)
            if quant < 0:
                continue
            inventory[name] = quant
        except Exception:
            continue
    return inventory


def get_total_items(items: dict) -> int:
    """
    Calculate the total number of items in the inventory.

    :param items: Inventory dictionary
    :type items: dict
    :return: Total number of items
    :rtype: int
    """
    total_items = 0
    for value in items.values():
        total_items += int(value)
    return total_items


def display_inventory(inventory: dict) -> None:
    """
    Display the inventory items with their quantities and percentages.

    :param inventory: Inventory dictionary
    :type inventory: dict
    """
    print("=== Current Inventory ===")
    total_items = sum(inventory.values())
    for name, quant in sorted(inventory.items(), key=get_value, reverse=True):
        percent = (quant / total_items) * 100
        if quant == 1:
            print(f"{name}: {quant} unit ({percent:.1f}%)")
        else:
            print(f"{name}: {quant} units ({percent:.1f}%)")


def inventory_stats(inventory: dict) -> None:
    """
    Display statistics about the inventory,
    including most and least abundant items.

    :param inventory: Inventory dictionary
    :type inventory: dict
    """
    most_item = max(inventory.items(), key=get_value)
    least_item = min(inventory.items(), key=get_value)

    print("=== Inventory Statistics ===")
    print(f"Most abundant: {most_item[0]} ({most_item[1]} units)")
    print(f"Least abundant: {least_item[0]} ({least_item[1]} units)")


def items_categories(inventory: dict) -> None:
    """
    Categorize items in the inventory based on their quantities.

    :param inventory: Description
    :type inventory: dict
    """
    categories = {
        "Abundant": {},
        "Moderate": {},
        "Scarce": {}
    }
    for name, quant in inventory.items():
        if quant >= 6:
            categories["Abundant"].update({name: quant})
        elif quant >= 4:
            categories["Moderate"].update({name: quant})
        else:
            categories["Scarce"].update({name: quant})
    print("=== Item Categories ===")
    for cat, items in categories.items():
        if items:
            print(f"{cat}: {items}")


def managment_system(inventory: dict) -> None:
    """
    Identify items that need restocking (quantity of 1).

    :param inventory: Inventory dictionary
    """
    items = []
    for name, quant in sorted(inventory.items(), key=get_value):
        if quant == 1:
            items.append(name)
    print(f"Restock needed: {items}")


def dictionary_demo(inventory: dict) -> None:
    """
    Demonstrate dictionary properties: keys, values, and membership test.

    :param inventory: Inventory dictionary
    :type inventory: dict
    """
    print("=== Dictionary Properties Demo ===")
    print(f"Dictionary keys: {list(inventory.keys())}")
    print(f"Dictionary values: {list(inventory.values())}")
    print(f"Sample lookup - 'sword' in inventory: {'sword' in inventory}")


if __name__ == "__main__":
    inventory = pars_inventory(sys.argv[1:])
    if not inventory:
        print("No valid inventory items provided.")
        sys.exit(0)
    print("=== Inventory System Analysis ===")
    print(f"Total items in inventory: {get_total_items(inventory)}")
    print(f"Unique item types: {len(inventory)}\n")
    display_inventory(inventory)
    print("")
    inventory_stats(inventory)
    print("")
    items_categories(inventory)
    print("")
    managment_system(inventory)
    print("")
    dictionary_demo(inventory)
