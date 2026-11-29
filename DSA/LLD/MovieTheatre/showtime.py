import datetime
import threading

from DSA.LLD.MovieTheatre.movie import Movie
from DSA.LLD.MovieTheatre.reservation import Reservation
from DSA.LLD.MovieTheatre.theatre import Theatre


class ShowTime:
    
    def __int__(self, showtime_id: str, 
                movie: Movie, theatre: Theatre, 
                dt: datetime, screen_label: str):
        self._id = showtime_id
        self._movie = ""
        self._theatre = theatre
        self._date = dt
        self._reservations = list[Reservation] = []
        self._screen_label = screen_label
        self._lock = threading.Rlock()
        
    def get_id(self) -> str:
        return self._id
    
    def get_movie(self) -> Movie:
        return self._movie
    
    def get_theatre(self) -> Theatre:
        return self._theatre
    
    def get_datetime(self) -> datetime:
        return self._date
    
    def is_available(self, seat_id: str) -> bool:
        for reservation in self._reservations:
            if seat_id in reservation.get_seat_ids():
                return False
        return True
    
    def get_available_seats(self) -> list[str]:
        booked: set[str] = set()
        for reservation in self._reservations:
            for seat in reservation.get_seat_ids():
                booked.add(seat)
                
        available: list[str] = []
        
        for row in range(ord("A"), ord("Z") + 1):
            for num in range(21):
                seat_id = chr(row) + str(num)
                if seat_id not in booked:
                    available.append(seat_id)
                    
        return available
    
    def book(self, reservation: Reservation) -> None:
        with self._lock:
            seat_ids = reservation.get_seat_ids()
            
            if not seat_ids:
                raise ValueError("must select at least one seat")
            
            for seat_id in seat_ids:
                if not self._is_valid_seat_id(seat_id):
                    raise ValueError("invalid seat_id")
            
            for seat_id in seat_ids:
                if not self.is_available(seat_id):
                    raise ValueError("seat not available")
            
            self._reservations.append(reservation)
            
    def cancel(self, reservation: Reservation) -> None:
        with self._lock:
            self._reservations.remove(reservation)
    
    @staticmethod
    def _is_valid_seat_id() -> bool:
        return True