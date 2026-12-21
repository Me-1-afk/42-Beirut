def helper(i:int, days: int) -> None:
    if i > days:
        return
    print(f"Day {i}")
    helper(i + 1, days)

def ft_count_harvest_recursive() -> None:
    days = input("Days until harvest: ")
    helper(1, int(days))
    print("Harvest time!")