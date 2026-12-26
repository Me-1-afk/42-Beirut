import math


def get_player_pos() -> tuple[float, float, float]:
    
    while True:
        input_str = input("Enter new coordinates as floats in format 'x,y,z': ")

        if len(input_str.split(",")) != 3:
            print("Invalid syntax")
            continue
        
        try:
            xt, yt, zt = input_str.split(",")
        except:
            print("Invalid syntax")
            continue

        try:
            x = float(xt)
        except ValueError as e:
            print(f"Error on parameter '{xt}': {e}")
            continue

        try:
            y = float(yt)
        except ValueError as e:
            print(f"Error on parameter '{yt}': {e}")
            continue

        try:
            z = float(zt)
        except ValueError as e:
            print(f"Error on parameter '{zt}': {e}")
            continue

        return (x, y, z)

    
def ft_coordinate_system() -> None:
    print("=== Game Coordinate System ===")
    print("Get a first set of cooedinates")
    coordinates = get_player_pos()
    print(f"Got a first tuple: {coordinates}")
    print(f"It includes: X={coordinates[0]}, Y={coordinates[1]}, Z={coordinates[2]}")
    print(f"Distance to center: {(math.sqrt(coordinates[0]**2 + coordinates[1]**2 + coordinates[2]**2)):.4f}")
    print()
    print("Get a second set of cooedinates")
    coordinates2 = get_player_pos()
    print(f"Distance between the two sets of coordinates:" 
          f" {(math.sqrt((coordinates2[0]-coordinates[0])**2 + (coordinates2[1]-coordinates[1])**2 + (coordinates2[2]-coordinates[2])**2)):.4f}")


if __name__ == "__main__":  
    ft_coordinate_system()