from ex2.EliteCard import EliteCard


def main() -> None:
    print("\n=== DataDeck Ability System ===\n")
    try:
        print("EliteCard capabilities:")
        print("- Card: ['play', 'get_card_info', 'is_playable']")
        print("- Combatable: ['attack', 'defend', 'get_combat_stats']")
        print("- Magical: ['cast_spell', 'channel_mana', 'get_magic_stats']")
        warrior = EliteCard("Arcane Warrior", 6, "Legendary",
                            attack_power=5, health=8, mana_pool=8)
        print(f"\nPlaying {warrior.name} Warrior (Elite Card):\n")
        print("Combat phase:")
        print(f"Attack result: {warrior.attack('Enemy')}")
        print(f"Defense result: {warrior.defend(5)}")
        print("\nMagic phase:")
        print(
            f"Spell cast: \
        {warrior.cast_spell('Fireball', ['Enemy1', 'Enemy2'])}"
        )
        print(f"Mana channel: {warrior.channel_mana(3)}")
        print("\nMultiple interface implementation successful!")
    except Exception as e:
        print(f"Error during EliteCard demonstration: {e}")


if __name__ == "__main__":
    main()
