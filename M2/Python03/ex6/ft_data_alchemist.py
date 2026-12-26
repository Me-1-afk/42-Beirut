import random

def ft_data_alchemist() -> None:
    print("=== Game Data Alchemist ===\n")

    players_list = ['Alice', 'bob', 'Charlie', 'dylan', 'Emma', 'Gregory', 'john', 'kevin', 'Liam']

    print(f"Initial list of players: {players_list}")

    players_capitalized_list = [player.capitalize() for player in players_list]
    print(f"New list with all names capitalized: {players_capitalized_list}")

    players_was_capitalized_list = [player for player in players_list if player[0].isupper()]
    print(f"New list of capitalized names only: {players_was_capitalized_list}\n")

    players_dict = {player: random.randint(0, 100) for player in players_capitalized_list}
    print(f"Score dict: {players_dict}")

    avarage_score = sum(players_dict.values()) / len(players_dict)
    print(f"Score average is {avarage_score:.2f}")

    high_scores = {name: players_dict[name] for name in players_dict if players_dict[name] > avarage_score}
    print(f"High scores: {high_scores}")


if __name__ == "__main__":
    ft_data_alchemist()