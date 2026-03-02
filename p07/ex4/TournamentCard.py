from ex0.Card import Card
from ex2.Combatable import Combatable
from ex4.Rankable import Rankable


class TournamentCard(Card, Combatable, Rankable):
    def __init__(
        self, name: str, cost: int, rarity: str,
        attack_power: int, health: int
    ) -> None:
        super().__init__(name, cost, rarity)
        self.attack_power = attack_power
        self.health = health
        self.armor = 2
        self.wins = 0
        self.losses = 0
        self.rating = 1200

    def play(self, game_stats: dict) -> dict:
        return {
            'card_played': self.name,
            'mana_used': self.cost,
            'effect': 'Tournament card deployed to battlefield'
        }

    def get_card_info(self):
        info = super().get_card_info()
        info['rating'] = self.rating
        info['record'] = f'{self.wins}-{self.losses}'
        return info

    def attack(self, target: str) -> dict:
        return {
            'attacker': self.name,
            'target': target,
            'damage_dealt': self.attack_power,
            'combat_resolved': True,
        }

    def defend(self, incoming_damage: int) -> dict:
        blocked = min(incoming_damage, self.armor)
        actual_damage = incoming_damage - blocked
        self.health -= actual_damage
        return {
            'defender': self.name,
            'damage_taken': actual_damage,
            'damage_blocked': blocked,
            'still_alive': self.health > 0,
        }

    def get_combat_stats(self):
        return {
            'attack_power': self.attack_power,
            'health': self.health,
            'armor': self.armor,
        }

    def calculate_rating(self) -> int:
        return self.rating

    def update_wins(self, wins: int) -> None:
        self.wins += wins
        self.rating += wins * 16

    def update_losses(self, losses: int) -> None:
        self.losses += losses
        self.rating -= losses * 66

    def get_rank_info(self):
        return {
            'name': self.name,
            'rating': self.rating,
            'wins': self.wins,
            'losses': self.losses,
            'record': f'{self.wins}-{self.losses}',
        }

    def get_tournament_stats(self) -> dict:
        return {
            'card_info': self.get_card_info(),
            'combat_stats': self.get_combat_stats(),
            'rank_info': self.get_rank_info(),
        }
