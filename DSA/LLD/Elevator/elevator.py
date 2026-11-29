from enum import Enum


class Direction(Enum):
    UP = 1
    DOWN = 2
    IDLE = 3 

class Elevator:
    
    def __int__(self):
        self.current_floor = 0
        self.direction = Direction.IDLE
        self.requests = set()
    
    def add_request(self, request):
        # add error cases
        
        self.requests.add(request)
    
    def step(self):
        pass
    
    def has_requests_ahead(sefl, dir):
        pass
    
    def has_requests_at_or_beyond(self, floor, dir):
        pass
    
    def get_current_floor(self):
        pass
    
    def get_direction(self):
        pass