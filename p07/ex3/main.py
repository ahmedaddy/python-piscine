from ex3.AggressiveStrategy import AggressiveStrategy
from ex3.FantasyCardFactory import FantasyCardFactory
from ex3.GameEngine import GameEngine


def main() -> None:
    print("\n=== DataDeck Game Engine ===\n")
    try:
        factory = FantasyCardFactory()
        strategy = AggressiveStrategy()
        print("Configuring Fantasy Card Game...")
        print("Factory: FantasyCardFactory")
        print(f"Strategy: {strategy.get_strategy_name()}")
        engine = GameEngine()
        engine.configure_engine(factory, strategy)
        print(f"Available types: {factory.get_supported_types()}\n")

        dragon = factory.create_creature("dragon")
        goblin = factory.create_creature("goblin")
        bolt = factory.create_spell("lightning")
        hand = [goblin, bolt, dragon]
        print("\nSimulating aggressive turn...")
        print(f"Hand: [{', '.join(f'{c.name} ({c.cost})' for c in hand)}]\n")
        result = strategy.execute_turn(hand, [])
        print("Turn execution:")
        print(f"Strategy: {result['strategy']}")
        print(f"Actions: {result['actions']}\n")
        print("Game Report:")
        engine.simulate_turn()
        print(engine.get_engine_status())
        print("\nAbstract Factory + Strategy Pattern: Maximum flexibility \
    achieved!")
    except Exception as e:
        print(f"Error during game simulation: {e}")


if __name__ == "__main__":
    main()
