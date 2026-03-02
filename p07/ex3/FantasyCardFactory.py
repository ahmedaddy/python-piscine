import random
from typing import Union

from ex0.Card import Card
from ex0.CreatureCard import CreatureCard
from ex1.SpellCard import SpellCard
from ex1.ArtifactCard import ArtifactCard
from ex3.CardFactory import CardFactory


class FantasyCardFactory(CardFactory):
    CREATURES = {
        'dragon': ('Fire Dragon', 5, 'Legendary', 7, 5),
        'goblin': ('Goblin Warrior', 2, 'Common', 3, 2),
    }

    SPELLS = {
        'fireball': ('Fireball', 3, 'Rare', 'damage'),
        'lightning': ('Lightning Bolt', 2, 'Uncommon', 'damage'),
    }

    ARTIFACTS = {
        'mana_ring': ('Mana Ring', 2, 'Uncommon', 5, '+1 mana per turn'),
    }

    def create_creature(self, name_or_power: Union[str, None] = None) -> Card:
        if isinstance(name_or_power, str):
            key = name_or_power.lower()
            if key in self.CREATURES:
                data = self.CREATURES[key]
                return CreatureCard(*data)
        data = random.choice(list(self.CREATURES.values()))
        return CreatureCard(*data)

    def create_spell(self, name_or_power: Union[str, None] = None) -> Card:
        if isinstance(name_or_power, str):
            key = name_or_power.lower()
            if key in self.SPELLS:
                data = self.SPELLS[key]
                return SpellCard(*data)
        data = random.choice(list(self.SPELLS.values()))
        return SpellCard(*data)

    def create_artifact(self, name_or_power: Union[str, None] = None) -> Card:
        if isinstance(name_or_power, str):
            key = name_or_power.lower()
            if key in self.ARTIFACTS:
                data = self.ARTIFACTS[key]
                return ArtifactCard(*data)
        data = random.choice(list(self.ARTIFACTS.values()))
        return ArtifactCard(*data)

    def create_themed_deck(self, size: int) -> dict:
        cards: list[Card] = []
        for _ in range(size):
            roll = random.random()
            if roll < 0.5:
                cards.append(self.create_creature())
            if roll < 0.8:
                cards.append(self.create_spell())
            else:
                cards.append(self.create_artifact())
        return {
            "theme": 'Fantasy',
            'size': len(cards),
            'cards': cards
        }

    def get_supported_types(self) -> dict:
        return {
            'creatures': list(self.CREATURES.keys()),
            'spells': list(self.SPELLS.keys()),
            'artifacts': list(self.ARTIFACTS.keys()),
        }
