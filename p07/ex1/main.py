from ex0.CreatureCard import CreatureCard
from ex1.SpellCard import SpellCard
from ex1.ArtifactCard import ArtifactCard
from ex1.Deck import Deck


def main() -> None:
    print("\n=== DataDeck Deck Builder ===\n")
    print("Building deck with different card types...")
    try:
        bolt = SpellCard("Lightning Bolt", 5, "Rare", "damage")
        crystal = ArtifactCard("Mana Crystal", 2, "Common", 5, "+1 mana per \
turn")
        dragon = CreatureCard("Fire Dragon", 5, "Legendary", 7, 5)
        deck = Deck()
        deck.add_card(bolt)
        deck.add_card(dragon)
        deck.add_card(crystal)

        print(f"Play result: {deck.get_deck_stats()}")
        print("\nDrawing and playing cards:\n")
        print("Drew: Lightning Bolt (Spell)")
        print(f"Play result: {bolt.play({})}")
        print("\nDrew: Mana Crystal (Artifact)")
        print(f"Play result: {crystal.play({})}")
        print("\nDrew: Fire Dragon (Creature)")
        print(f"Play result: {dragon.play({})}")
        print("\nPolymorphism in action: Same interface, different card \
    behaviors!")
    except Exception as e:
        print(f"Error during deck building: {e}")


if __name__ == "__main__":
    main()
