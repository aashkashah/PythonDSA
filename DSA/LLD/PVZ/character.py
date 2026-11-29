
from enum import Enum


class PlayerLevel(Enum):
    NOVICE, INTERMEDIATE, EXPERT = 1, 2, 3

class CharacterType(Enum):
    Sunflower = 1
    Chomper = 2
    Peashooter = 3
    
class Character:
    
    def __init__(self, characterType: CharacterType, color: str, clothes: str):
        self._id: int
        self._characterType = characterType 
        self._color: str
        self._clothes: str

class Player:
    
    def __init__(self, id: int, level: PlayerLevel):
        self._playerId: int = id
        self._name: str
        self._level: PlayerLevel = level
        self._xp: int = 0
        self._currentCharacter: CharacterType
        self._characters: dict[CharacterType, Character] = {}
        
        self.playerXpMap = {
            100: PlayerLevel.NOVICE,
            200: PlayerLevel.INTERMEDIATE,
            300: PlayerLevel.EXPERT
        }
        
    def addXp(self, exp: int) -> int:
        self._xp += exp
        
        for key, val in self.playerXpMap.items():
            if self._xp >= key:
                self._level = val
                
        return self._xp
     
    def chooseCharacter(self, character: CharacterType):
        self._currentCharacter = character
    
    def customizeCharacter(self, color, clothes):
        c = Character(CharacterType.Sunflower, "yellow", "regal")
        self._characters[CharacterType.Sunflower] = c
    
    def getCurrentCharacter(self) -> CharacterType:
        return self._currentCharacter
        
        

     

        
    
    
