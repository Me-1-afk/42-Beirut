import sys

def ft_inventory_system():
    print("=== Inventory System Analysis ===")

    inventory: dict[str, int] = {}
    try:
        if len(sys.argv) <= 1:
            raise Exception(
                f"No items provided. Usage: {sys.argv[0]} <item_name>:<quantity> ..."
            )
    except Exception as e:
        print(f"{e}")
        return
    
    for arg in sys.argv[1:]:
        try:
            item, quantity = arg.split(':')
        except ValueError:
            print(f"Error - invalid parameter '{arg}'")
            continue

        if item in inventory:
            print(f"Redundant item '{item}' - discarding")
            continue

        try:
            inventory[item] = int(quantity)
        except ValueError as e:
            print(f"Quantity error for '{item}': {e}")
            continue

    if not inventory:
        print(f"No valid items provided. Usage: {sys.argv[0]} <item_name>:<quantity> ...")
        return
    
    print(f"Got inventory: {inventory}")
    print(f"Item list: {list(inventory.keys())}")
    print(f"Total quantity of the {len(inventory)} items: {sum(inventory.values())}")
    for item, quantity in inventory.items():
        print(f"Item {item} represents {quantity / sum(inventory.values()) * 100:.1f}%")
    print(f"Item most abundant: {max(inventory.keys())} with quantity {max(inventory.values())}")
    print(f"Item least abundant: {min(inventory.keys())} with quantity {min(inventory.values())}")
    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")

if __name__ == "__main__":
    ft_inventory_system()