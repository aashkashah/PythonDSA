

from DSA.LLD.Blackjack.card import Card


class Hand:
    
    def __int__(self):
        self._score = 0
        self._cards = []
        
    def addCard(self, card: Card):
        self._cards.append(card)
        
        if card.getValue() == 1:
            newscore = self._score + 11
            
            if newscore >= 21:
                self._score += 1
            else:
                self._score = newscore 
        else:
            self._score += card.getValue()
        
        print('Score ', self._score)
    
    def getScore(self):
        return self._score

    def getCards(self):
        return self._cards

    def print(self):
        for card in self.getCards():
            print(card.getSuit(), card.getValue())