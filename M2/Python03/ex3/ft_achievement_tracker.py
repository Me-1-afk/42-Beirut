import random


def gen_player_achievements() -> set[str]:
    achievements = [
        "Crafting Genius",
        "Strategist",
        "World Savior",
        "Speed Runner",
        "Survivor",
        "Master Explorer",
        "Treasure Hunter",
        "Champion",
        "Sharp Mind",
        "Untouchable",
        "Boss Slayer",
        "Hidden Path Finder",
        "Collector Supreme",
        "First Steps",
        "Legendary Hero"
    ]

    count = random.randint(1, len(achievements))
    selected_achievements = random.sample(achievements, count)
    return set(selected_achievements)

    
def ft_achievement_tracker() -> None:
    print("=== Achievement Tracker System ===\n")

    alice = gen_player_achievements()
    print(f"Player Alice: {alice}")
    bob = gen_player_achievements()
    print(f"Player Bob: {bob}")
    charlie = gen_player_achievements()
    print(f"Player Charlie: {charlie}")
    dylan = gen_player_achievements()
    print(f"Player Dylan: {dylan}")

    print(f"Common achievements: {alice.intersection(bob, charlie, dylan)}\n")

    print(F"Only Alice has: {alice.difference(bob, charlie, dylan)}")
    print(f"Only Bob has: {bob.difference(alice, charlie, dylan)}")
    print(f"Only Charlie has: {charlie.difference(alice, bob, dylan)}")
    print(f"Only Dylan has: {dylan.difference(alice, bob, charlie)}\n")

    achievements = [
        "Crafting Genius",
        "Strategist",
        "World Savior",
        "Speed Runner",
        "Survivor",
        "Master Explorer",
        "Treasure Hunter",
        "Champion",
        "Sharp Mind",
        "Untouchable",
        "Boss Slayer",
        "Hidden Path Finder",
        "Collector Supreme",
        "First Steps",
        "Legendary Hero"
    ]

    print(F"Alice is missing: {set(achievements).difference(alice)}")
    print(F"Bob is missing: {set(achievements).difference(bob)}")
    print(F"Charlie is missing: {set(achievements).difference(charlie)}")
    print(F"Dylan is missing: {set(achievements).difference(dylan)}")

if __name__ == "__main__":
    ft_achievement_tracker()