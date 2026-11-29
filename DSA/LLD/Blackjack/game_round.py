

from DSA.LLD.Blackjack.deck import Deck
from DSA.LLD.Blackjack.player import Dealer, Userplayer


class GameRound:
    
    def __init__(self, player, dealer, deck):
        self._player: Userplayer = player
        self._dealer: Dealer = dealer
        self._deck: Deck = deck
    
    def play(self):
        
        self._deck.shuffle()
        
        