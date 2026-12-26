import typing
import random


def gen_event() -> typing.Generator[tuple[str, str], None, None]:
    players = ["alice", "bob", "charlie", "dylan"]
    actions = [
        "run",
        "sleep",
        "grab",
        "move",
        "swim",
        "eat",
        "climb",
        "release",
    ]
    while True:
        yield (random.choice(players), random.choice(actions))


def consume_event(event_list: list[tuple[str, str]]) -> typing.Generator[tuple[str, str], None, None]:
    while event_list:
        index = random.randint(0, len(event_list) - 1)
        event = event_list[index]
        del event_list[index]
        yield event


def ft_data_stream() -> None:
    print("=== Game Data Stream Proccesor ===")
    event_gen = gen_event()

    for i in range(100):
        event = next(event_gen)
        print(f"Event {i}: Player {event[0]} did action {event[1]}")

    print()
    event_list: list[tuple[str, str]] = []
    for i in range(0, 10):
        event = next(event_gen)
        event_list.append(event)
    print(f"Built list of 10 events: {event_list}")
    
    print()
    for event in consume_event(event_list):
        print(f"Got event from list: {event}")
        print(f"Remains in list: {event_list}")


if __name__ == "__main__":
    ft_data_stream()