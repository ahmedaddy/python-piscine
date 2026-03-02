from ex0.CreatureCard import CreatureCard


def main() -> None:
    print("\n=== DataDeck Card Foundation ===\n")
    print("Testing Abstract Base Class Design:\n")
    print("CreatureCard Info:")
    creature_card = CreatureCard(name="Fire Dragon", cost=5,
                                 rarity="Legendary",
                                 attack=7, health=5)
    print(creature_card.get_card_info())
    print("\nPlaying Fire Dragon with 6 mana available:")
    print(f"Playable: {creature_card.is_playable(available_mana=6)}")
    game_stats = {'card_played': 'Fire Dragon', 'mana_used': 5,
                  'effect': 'Creature summoned to battlefield'}
    print(f"Play result: {creature_card.play(game_stats)}")
    print("\nFire Dragon attacks Goblin Warrior:")
    print(f"Attack result: \
{creature_card.attack_target('Goblin Warrior', True)}")
    print("\nTesting insufficient mana (3 available):")
    print(f"Playable: {creature_card.is_playable(available_mana=3)}")
    print("\nAbstract pattern successfully demonstrated!")


main()
