import sys

def ft_inventory_system() -> None:
    print("=== Inventory System Analysis ===")

    inventory: dict[str, int] = {}

    if len(sys.argv) <= 1:
        print(f"No items provided. Usage: {sys.argv[0]} <item_name>:<quantity> ...")
        return
    
    for arg in sys.argv[1:]:
        try:
            item, quantity_str = arg.split(':')
        except ValueError:
            print(f"Error - invalid parameter '{arg}'")
            continue

        if item in inventory:
            print(f"Redundant item '{item}' - discarding")
            continue

        try:
            quantity = int(quantity_str)
            if quantity < 0:
                raise ValueError("Quantity cannot be negative")
            inventory[item] = quantity
        except ValueError as e:
            print(f"Quantity error for '{item}': {e}")
            continue

    if not inventory:
        print(f"No valid items provided. Usage: {sys.argv[0]} <item_name>:<quantity> ...")
        return
    
    print(f"Got inventory: {inventory}")
    print(f"Item list: {list(inventory.keys())}")

    total_quantity = sum(inventory.values())
    print(f"Total quantity of the {len(inventory)} items: {total_quantity}")

    most_item = ""
    most_quantity = 0
    least_item = ""
    least_quantity = 0
    first = True

    for item, quantity in inventory.items():
        if total_quantity > 0:
            print(f"Item {item} represents {quantity / total_quantity * 100:.1f}%")

        if first or quantity > most_quantity:
            most_item = item
            most_quantity = quantity

        if first or quantity < least_quantity:
            least_item = item
            least_quantity = quantity

        first = False

    print(f"Item most abundant: {most_item} with quantity {most_quantity}")
    print(f"Item least abundant: {least_item} with quantity {least_quantity}")

    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    ft_inventory_system()