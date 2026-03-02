from ex0.Card import Card


class SpellCard(Card):
    def __init__(self, name: str, cost: int, rarity: str, effect_type: str):
        super().__init__(name, cost, rarity)
        if effect_type not in ['damage', 'heal', 'buff', 'debuff']:
            raise ValueError(
                "effect_type must be one of: "
                "'damage', 'heal', 'buff', 'debuff'"
            )
        self.effect_type = effect_type

    def play(self, game_state: dict) -> dict:
        effect_messages = {
            'damage': f'Deal {self.cost} damage to target',
            'heal': f'Restore {self.cost} health to target',
            'buff': f'Buff target with +{self.cost} stats',
            'debuff': f'Debuff target with -{self.cost} stats',
        }
        return {
            'card_played': self.name,
            'mana_used': self.cost,
            'effect': effect_messages.get(self.effect_type, 'Unknown effect'),
        }

    def get_card_info(self) -> dict:
        """Return card info including spell-specific attributes.

        Returns:
            A dict with spell card information.
        """
        info = super().get_card_info()
        info['effect_type'] = self.effect_type
        return info

    def resolve_effect(self, targets: list) -> dict:
        return {
            'spell': self.name,
            'effect_type': self.effect_type,
            'targets': targets,
            'resolved': True,
        }
