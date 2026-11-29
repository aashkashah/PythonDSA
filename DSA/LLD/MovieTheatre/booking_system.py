import uuid
from datetime import datetime

from DSA.LLD.MovieTheatre.movie import Movie
from DSA.LLD.MovieTheatre.reservation import Reservation
from DSA.LLD.MovieTheatre.showtime import ShowTime
from DSA.LLD.MovieTheatre.theatre import Theatre


class BookingSystem:
    """Entry point for searching movies and managing reservations."""

    def __init__(self, theatres: list[Theatre] | None = None) -> None:
        # C#: private readonly List<Theatre> _theatres;
        self._theatres: list[Theatre] = theatres if theatres is not None else []
        self._movies_by_id: dict[str, Movie] = {}
        self._showtimes_by_movie_id: dict[str, list[ShowTime]] = {}
        self._showtimes_by_id: dict[str, ShowTime] = {}
        self._reservations_by_id: dict[str, Reservation] = {}
        
        for theatre in theatres:
            for showtime in theatre.get_showtimes():
                movie = showtime.get_movie()
                self._movies_by_id[movie.get_id()] = movie
                self._showtimes_by_movie_id[showtime.get_id]
            
            if movie.get_id() not in self._showtimes_by_movie_id:
                self._showtimes_by_movie_id[movie.get_id()] = []
            self._showtimes_by_movie_id[movie.get_id()].append(showtime)

    @property
    def theatres(self) -> list[Theatre]:
        return self._theatres

    # ---- Public methods ----
    def search_movies(self, title: str) -> list[ShowTime]:
        
        if not title:
            return []
    
        results: list[ShowTime] = []
        search_lower = title.lower()
        now = datetime().now()
        
        for movie in self._movies_by_id.values():
            if search_lower in movie.get_title().lower():
                movie_showtimes = self._showtimes_by_movie_id.get(movie.get_id(), [])
                for showtime in movie_showtimes:
                    if showtime.get_datetime() > now:
                        results.append(showtime)
        
        return results

    def get_showtimes_at_theatre(self, theatre: Theatre) -> list[ShowTime]:
        if theatre is None:
            return []
        
        results = list[ShowTime] = []
        now = datetime.now()
        
        for showtime in theatre.get_showtimes():
            if showtime.get_datetime() > now:
                results.append(showtime)
        
        return results

    def book(self, showtime_id: str, seat_ids: list[str]) -> Reservation:
    
        if not showtime_id and seat_ids:
            raise ValueError("Invalid booking request")
        
        showtime = self._showtimes_by_id(showtime_id)
        if showtime is None:
            raise ValueError(f"Showtime not found: {showtime_id}")
        
        reservation = Reservation(
            str(uuid.uuid4()),
            showtime,
            seat_ids
        )
        
        self._reservations_by_id[reservation.get_confirmation_id] = reservation
        
        return reservation

    def cancel_reservation(self, confirmation_id: str) -> None:
        
        if not confirmation_id:
            raise ValueError("invalid confirmation id")
        
        reservation = self._reservations_by_id[confirmation_id]
        
        if reservation is None:
            raise ValueError("")
        
        showtime = reservation.get_showtime()
        showtime.cancel(reservation)
        
        del self._reservations_by_id[confirmation_id]