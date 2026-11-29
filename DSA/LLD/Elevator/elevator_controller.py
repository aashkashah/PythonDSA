
from DSA.LLD.Elevator.elevator import Elevator


class ElevatorController:
    def __init__(self):
        self.elevators = [
            Elevator(),
            Elevator(),
            Elevator()
        ]
    
    
    def request_elevator(self, floor, type):
        pass
    
    def step(self):
        for elevator in self.elevators:
            elevator.step()
    
    def select_best_elevator(self, request):
        pass
    
    def find_committed_to_floor(self, request):
        pass
    
    def find_nearest_idle(self, floor):
        pass
    
    def find_nearest(self, floor):
        pass
    