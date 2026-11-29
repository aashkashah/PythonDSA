

from enum import Enum


class Suit(Enum):
     CLUBS, DIAMONDS, HEARTS, SPADES = 'clubs', 'diamonds', 'hearts', 'spades'
     
    
class Card:
    
    def __int__(self, suit, value):
        self._suit = suit
        self._value = value
        
    def getSuit(self):
        return self._suit

    def getValue(self):
        return self._value
    
    def print(self):
        print(self.getSuit(), self.getValue()) 
        
