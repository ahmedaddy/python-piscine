
def acheivment_tracker() -> None:
    """
    Achievement Tracker System
    """
    print("=== Achievement Tracker System ===\n")
    alice = {'first_kill', 'level_10', 'treasure_hunter', 'speed_demon'}
    bob = {'first_kill', 'level_10', 'boss_slayer', 'collector'}
    charlie = {
            'level_10',
            'treasure_hunter',
            'boss_slayer',
            'speed_demon',
            'perfectionist'}

    print(f"Player alice achievements: {alice}")
    print(f"Player bob achievements: {bob}")
    print(f"Player charlie achievements: {charlie}")
    print("")

    print("=== Achievement Analytics ===")
    unique_acheivments = alice | bob | charlie
    print(f"All unique achievements: {unique_acheivments}")
    print(f"Total unique achievements: {len(unique_acheivments)}")
    print("")

    unique_to_all_players = alice & bob & charlie
    print(f"Common to all players: {unique_to_all_players}")
    rare_acheivments = (unique_acheivments -
                        (alice & bob) -
                        (alice & charlie) -
                        (bob & charlie))

    print(f"Rare achievements (1 player): {rare_acheivments}")
    print("")
    alice_vs_bob = alice & bob
    print(f"Alice vs Bob common: {alice_vs_bob}")
    alice_unique = alice - bob
    print(f"Alice unique: {alice_unique}")
    bob_unique = bob - alice
    print(f"Bob unique: {bob_unique}")


if __name__ == "__main__":
    acheivment_tracker()
