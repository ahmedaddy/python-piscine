from ex3.GameStrategy import GameStrategy


def get_target(t: dict) -> int:
    return getattr(t, 'health', 0)


def get_cost(c: dict) -> int:
    return c.cost


class AggressiveStrategy(GameStrategy):
    def execute_turn(
        self, hand: list, battlefield: list
    ) -> dict:
        sorted_hand = sorted(hand, key=get_cost)
        cards_played = []
        mana_used = 0
        damage_dealt = 0
        available_mana = 10  # default mana per turn
        for card in sorted_hand:
            if available_mana >= card.cost:
                cards_played.append(card.name)
                available_mana -= card.cost
                mana_used += card.cost
                damage_dealt += getattr(card, 'attack', card.cost)
        targets_attacked = ['Enemy Player'] if cards_played else []
        return {
            'strategy': self.get_strategy_name(),
            'actions': {
                'cards_played': cards_played,
                'mana_used': mana_used,
                'targets_attacked': targets_attacked,
                'damage_dealt': damage_dealt,
            }
        }

    def get_strategy_name(self) -> str:
        return 'AggressiveStrategy'

    def prioritize_targets(self, available_targets: list) -> list:
        return sorted(available_targets, key=get_target)
