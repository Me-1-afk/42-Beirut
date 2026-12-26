import sys

def ft_score_analytics() -> None:

    print("=== Player Score Analytics ===")
    try:
        if len(sys.argv) <= 1:
            raise Exception(
                f"No scores provided. Usage: {sys.argv[0]} <score1> <score2> ..."
                )
        
        scores: list[int] = []
        for arg in sys.argv[1:]:
            try:
                score = int(arg)
                scores.append(score)
            except:
                continue

        if not scores:
            raise Exception(
                f"No scores provided. Usage: {sys.argv[0]} <score1> <score2> ..."
                )

        print(f"Scores processed: {scores}")
        print(f"Total players: {len(scores)}")
        print(f"Total score: {sum(scores)}")
        print(f"Average score: {sum(scores) / len(scores) if scores else 0}")
        print(f"High score: {max(scores) if scores else 0}")
        print(f"Low score: {min(scores) if scores else 0}")
        print(f"Score range: {max(scores) - min(scores) if scores else 0}")
    except Exception as e:
        print(f"{e}")


if __name__ == "__main__":
    ft_score_analytics()