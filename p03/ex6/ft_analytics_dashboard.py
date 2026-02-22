if __name__ == "__main__":
    print("=== Game Analytics Dashboard ===")
    print("\n=== List Comprehension Examples ===")
    players_scores = {
                        "alice": 2300, "bob": 1800,
                        "charlie": 2150, "diana": 2050}
    achievements = {
        "alice": [
                    "first_kill", "level_10", "treasure_hunter",
                    "boss_slayer", "explorer"],
        "bob": ["first_kill", "level_5", "team_player"],
        "charlie": [
                    "first_kill", "level_10", "boss_slayer",
                    "speed_runner", "collector", "explorer", "strategist"],
        "diana": ["first_kill", "level_8"]
    }
    regions = {
        "alice": "north",
        "bob": "east",
        "charlie": "central",
        "diana": "north"
    }
    high_scorers = [
        player
        for player, score in players_scores.items()
        if score > 2000]
    print(f"High scorers (>2000): {high_scorers}")
    scores_double = [score * 2 for player, score in players_scores.items()]
    print(f"Scores doubled: {scores_double}")
    active_players = [
        player
        for player in achievements
        if len(achievements[player]) >= 3]
    print(f"Active players: {active_players}")
    print("\n=== Dict Comprehension Examples ===")
    print(f"Player scores: {players_scores}")
    score_cat = {
        "high": sum(1 for s in players_scores.values() if s >= 2100),
        "medium": sum(1 for s in players_scores.values() if s >= 2100),
        "low": sum(1 for s in players_scores.values() if s < 1900)
    }
    print(f"Score categories: {score_cat}")
    achievements_counter = {p: len(i) for p, i in achievements.items()}
    print(f"Achievement counts: {achievements_counter}")
    print("\n=== Set Comprehension Examples ===")
    unique_players = {p for p in players_scores.keys()}
    print(f"Unique players: {unique_players}")
    unique_acheivments = {
        ach
        for list in achievements.values()
        for ach in list}
    print(f"Unique achievements: {unique_acheivments}")
    active_regions = {reg for reg in regions.values()}
    print(f"Active regions: {active_regions}")
    print("\n=== Combined Analysis ===")
    print(f"Total players: {len(players_scores)}")
    print(f"Total unique achievements: {len(unique_acheivments)}")
    print(
            "Average score: "
            f"{sum(players_scores.values()) / len(players_scores):.1f}")
    scores = [s for s in players_scores.values()]
    top_player = ""
    for p, v in players_scores.items():
        if v is max(scores):
            top_player = p
    print(
        "Top performer:",
        top_player,
        f"({players_scores[top_player]} points, "
        f"{len(achievements[top_player])} achievements)")
