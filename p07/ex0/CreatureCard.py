from ex0.Card import Card


class CreatureCard(Card):
    def __init__(self,
                 name: str,
                 cost: int,
                 rarity: str,
                 attack: str,
                 health: str):
        super().__init__(name, cost, rarity)
        self.attack = attack
        self.health = health

    def play(self, game_stats: dict) -> dict:
        return {
            'card_played': self.name,
            'mana_used': self.cost,
            'effect': 'Creature summoned to battlefield'
        }

    def get_card_info(self) -> dict:
        info = super().get_card_info()
        info['attack'] = self.attack
        info['health'] = self.health
        return info

    def attack_target(self,
                      target: str,
                      combat_resolved: bool) -> dict:
        return {'attacker': self.name,
                'target': target,
                'damage_dealt': self.attack,
                'combat_resolved': combat_resolved}
