

from abc import ABC, abstractmethod

from DSA.LLD.Blackjack.hand import Hand


class Player(ABC):
    def __int__(self, hand):
        self._hand = hand
        
    def getHand(self):
        return self._hand

    def clearHand(self):
        self._hand = Hand()
    
    def addCard(self, card):
        self._hand.addCard(card)
    
    @abstractmethod
    def makeMove(self):
        pass
    
class Userplayer(Player):
    def __int__(self, hand, balance):
        super().__int__(hand)
        self._balance = balance
    
    def placeBet(self, amount):
        if amount > self._balance:
            raise ValueError("")
        
        self._balance -= amount
        return amount
    
    def makeMove(self):
        if self.getHand().getScore() > 21:
            return False
        
        move = input('draw card? [y/n]').lower()
        return move == 'y'

class Dealer(Player):
    def __int__(self, hand):
        super().__int__(hand)
        self._targetScore = 17
        
    def updateTargetScore(self, score):
        self._targetScore = score
    
    def makeMove(self):
        return self.getHand().getScore() < self._targetScore