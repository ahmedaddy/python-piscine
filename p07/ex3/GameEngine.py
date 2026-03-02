from ex3.CardFactory import CardFactory
from ex3.GameStrategy import GameStrategy


class GameEngine:

    def __init__(self) -> dict:
        self.factory: CardFactory = None
        self.strategy: GameStrategy = None
        self.hand: list = []
        self.battlefield: list = []
        self.turns_played: int = 0
        self.total_damage: int = 0
        self.created_cards: int = 0

    def configure_engine(
            self, factory: CardFactory, strategy: GameStrategy
            ) -> None:
        self.factory = factory
        self.strategy = strategy

    def simulate_turn(self) -> dict:
        if self.factory is None or self.strategy is None:
            raise RuntimeError("Engine not configured. "
                               "Call configure_engine first.")
        self.hand = [
            self.factory.create_creature(),
            self.factory.create_creature(),
            self.factory.create_spell()
        ]
        self.created_cards += len(self.hand)

        result = self.strategy.execute_turn(self.hand, self.battlefield)

        self.turns_played += 1
        damage = result['actions']['damage_dealt']
        self.total_damage += damage

        return result

    def get_engine_status(self) -> dict:
        return {
            'turns_simulated': self.turns_played,
            'strategy_used': (
                self.strategy.get_strategy_name()
                if self.strategy else None
            ),
            'total_damage': self.total_damage,
            'cards_created': self.created_cards,
        }
