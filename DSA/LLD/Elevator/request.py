
from enum import Enum


class RequestType(Enum):
    PICKU_UP = 1
    PICKUP_DOWN = 2
    DESTINATION = 3
    
class Request:
    
    def __init__(self, floor: int, type: RequestType):
        pass
    
    def get_floor(self) -> int:
        pass
    
    def get_type(self) -> RequestType:
        pass
    
    def __eq__(self, value):
        pass