from ex4.TournamentCard import TournamentCard


def get_rating(e: dict) -> float:
    return e['rating']


class TournamentPlatform:
    def __init__(self) -> None:
        self.cards: dict[str, TournamentCard] = {}
        self.matches_played: int = 0

    def register_card(self, card: TournamentCard) -> str:
        cart_type = card.name.split()[1].lower()
        count = sum(
            1 for card in self.cards
            if card.startswith(cart_type)
        )
        card_id = f"{cart_type}_{count + 1:03d}"
        self.cards[card_id] = card
        return card_id

    def create_match(
        self, card1_id: str, card2_id: str
    ) -> dict:
        if card1_id not in self.cards:
            raise ValueError(f"Card '{card1_id}' not registered.")
        if card2_id not in self.cards:
            raise ValueError(f"Card '{card2_id}' not registered.")

        c1 = self.cards[card1_id]
        c2 = self.cards[card2_id]

        score1 = c1.attack_power + c1.health
        score2 = c2.attack_power + c2.health
        if score1 >= score2:
            winner_id, loser_id = card1_id, card2_id
            winner, loser = c1, c2
        else:
            winner_id, loser_id = card2_id, card1_id
            winner, loser = c2, c1

        winner.update_wins(1)
        loser.update_losses(1)
        self.matches_played += 1
        return {
            'winner': winner_id,
            'loser': loser_id,
            'winner_rating': winner.calculate_rating(),
            'loser_rating': loser.calculate_rating()
            }

    def get_leaderboard(self) -> list:
        board: list[dict] = []
        for card_id, card in self.cards.items():
            board.append(
                {
                    'id': card_id,
                    'name': card.name,
                    'rating': card.calculate_rating(),
                    'record': f'{card.wins}-{card.losses}'
                }
            )
        board.sort(key=get_rating, reverse=True)
        return board

    def generate_tournament_report(self) -> None:
        ratings = [c.calculate_rating() for c in self.cards.values()]
        avg_rating = sum(ratings) / len(ratings)
        return {
                'total_cards': len(self.cards),
                'matches_played': self.matches_played,
                'avg_rating': avg_rating,
                'platform_status': 'active'
        }
