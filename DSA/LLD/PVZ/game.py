     
from DSA.LLD.PVZ.character import Player


class Session:
    
    def __init__(self, id: int):
        self._id: int = id
        self._players: list[Player] = []
        
    def addPlayer(self, player: Player):
        self._players.append(player)

class PVZ:
    # orchestrator
    
    def __init__(self):
        self._sessions: dict[int, Session] = {}
        self._nextSessionId: int = 1 # private counter
    
    def createSession(self) -> Session:
        sessionId = self._nextSessionId
        self._nextSessionId += 1

        sn = Session(sessionId)
        self._sessions[sessionId] = sn
        return sn

    def endSession(self, sessionId: int):
        
        if self._sessions[sessionId] is None:
            raise ValueError("invalid session")
        
        del self._sessions[sessionId]

    def addPlayersToSession(self, player: Player, sessionId: int):
        
        session = self._sessions[sessionId]
        
        if len(session._players) == 4:
            raise ValueError("session full")
        
        sn = self._sessions[sessionId]
        sn.addPlayer(player)
        
    def rewardXpToPlayers(self, xp: int, playerId: int, sessionId: int):
        sn = self._sessions[sessionId]
        
        found: Player | None = None
        for pl in sn._players:
            if pl._playerId == playerId:
                found = pl
                break
        
        if found is None:
            raise ValueError("player not found")
        
        found.addXp(xp)