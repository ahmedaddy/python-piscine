from ex4.TournamentCard import TournamentCard
from ex4.TournamentPlatform import TournamentPlatform


def main() -> None:
    print("\n=== DataDeck Tournament Platform ===\n")
    try:
        platform = TournamentPlatform()
        print("Registering Tournament Cards...\n")
        dragon = TournamentCard(
            "Fire Dragon", 5, "Legendary", attack_power=7, health=5)
        wizard = TournamentCard(
            "Ice Wizard", 4, "Epic", attack_power=4, health=6
        )
        dragon_id = platform.register_card(dragon)
        wizard_id = platform.register_card(wizard)
        print(f"{dragon.name} (ID: {dragon_id}):")
        print("- Interfaces: [Card, Combatable, Rankable]")
        print(f"- Rating: {dragon.calculate_rating()}")
        print(f"- Record: {dragon.wins}-{dragon.losses}\n")

        print(f"{wizard.name} (ID: {wizard_id}):")
        print("- Interfaces: [Card, Combatable, Rankable]")
        print(f"- Rating: {wizard.calculate_rating()}")
        print(f"- Record: {wizard.wins}-{wizard.losses}\n")

        print("Creating tournament match...")
        match_result = platform.create_match(dragon_id, wizard_id)
        print(f"Match result: {match_result}\n")
        print("Tournament Leaderboard:")
        leader_board = platform.get_leaderboard()
        i = 1
        for card in leader_board:
            print(f"{i}. {card['name']} - Rating: {card['rating']} \
    ({card['record']})")
            i += 1
        print("\nPlatform Report:")
        print(platform.generate_tournament_report())
        print("\n=== Tournament Platform Successfully Deployed! ===")
        print("All abstract patterns working together harmoniously!")
    except Exception as e:
        print(f"Error during tournament simulation: {e}")


if __name__ == "__main__":
    main()
