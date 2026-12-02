
from collections import defaultdict


class DataManipulationPractice:
    
    def __init__(self):
        """
        Each flight is a tuple: 
        (flight_number, origin, destination, status, delay_minutes)
        """
        
        self.flights = [
            ("AS101", "SEA", "LAX", "on_time", 0),
            ("AS202", "SEA", "PDX", "delayed", 25),
            ("AS303", "PDX", "SEA", "cancelled", 0),
            ("AS404", "SEA", "ANC", "on_time", 0),
            ("AS505", "ANC", "SEA", "delayed", 40),
        ]
        
        self.members = [
            {"name": "Priya", "miles": 52000, "tier": "gold"},
            {"name": "Sam",   "miles": 8000,  "tier": "basic"},
            {"name": "Lee",   "miles": 31000, "tier": "silver"},
            {"name": "Ana",   "miles": 27500, "tier": "gold"},
        ]
        
        self.rows = [
            ["flight", "route",   "delay_min"],
            ["AS101",  "SEA-LAX", "0"],
            ["AS202",  "SEA-PDX", "25"],
            ["AS505",  "ANC-SEA", "40"],
            ["AS606",  "SEA-PDX", "10"],
        ]
        
        self.bags_by_flight  = [
            [22, 51, 30],
            [],
            [70, 12],
            [49.5],
        ]
    
    def count_by_status(self):
        """
        Write count_by_status(flights) that returns a dict of status → count.
        Expected: {'on_time': 2, 'delayed': 2, 'cancelled': 1}
        """
        
        counts : dict[str, int]= {}
        
        for _, _, _, status, _ in self.flights:
            counts[status] = counts.get(status, 0) + 1
        
        return counts
    
    def gold_names_over(self, min_miles):
        """
        Write gold_names_over(members, min_miles) that returns the names of gold members with at least min_miles, 
        sorted by miles from highest to lowest.
        Expected with min_miles=25000: ['Priya', 'Ana']
        """
        
        gold_members = []
                
        for member in self.members:
            if member["tier"] == "gold" and member["miles"] >= min_miles:
                gold_members.append(member)
                
        gold_members.sort(key=lambda m: m["miles"], reverse=True)
        
        names = []
        for member in gold_members:
            names.append(member["name"])
        
        return names
    
    def avg_delay_by_route(self):
        """
        Write avg_delay_by_route(rows) that skips the header, 
        converts delays to integers, 
        and returns a dict of route → average delay rounded to 1 decimal.

        Expected: {'SEA-LAX': 0.0, 'SEA-PDX': 17.5, 'ANC-SEA': 40.0}
        """
        totals = {}
        counts = {}
        
        for row in self.rows[1:]:
            route = row[1]
            delay = int(row[2])
            
            if route in totals:
                totals[route] = totals[route] + delay
                counts[route] = counts[route] + 1
            else:
                totals[route] = delay
                counts[route] = 1
        
        averages = {}
        for route in totals:
            averages[route] = round(totals[route] / counts[route], 1)
        
        return averages
        
    def count_overweight(self, limit=50):
        """
        Write count_overweight(bags_by_flight, limit=50) 
        that returns how many bags across all flights are over the limit.

        Expected: 2
        """
        
        count = 0
        
        for bags in self.bags_by_flight:
            for weight in bags:
                if weight >  limit:
                    count += 1
        
        return count
    
    
class Levels:
    
    """"
    level 1: tuples
    level 2: list of dicts 
    level 3: list of lists
    level 4: combining ideas
    
    """
    def __init__(self) -> None:
        self.orders = [("AS101", 2, 89.5), ("AS202", 1, 120.0), ("AS303", 3, 45.0)]
        
        self.passengers = [
            {"name": "Ravi", "bags": 2, "seat": "12A"},
            {"name": "Mia",  "bags": 0, "seat": "3C"},
            {"name": "Tom",  "bags": 1, "seat": "12B"},
        ]
        
        self.routes = [
            [5, 7, 9],   # route 1: bookings per day
            [2, 3],      # route 2
            [10],        # route 3
        ]
        
        self.flights = [
            {"route": "SEA-LAX", "delay": 20},
            {"route": "SEA-PDX", "delay": 5},
            {"route": "SEA-LAX", "delay": 30},
            {"route": "ANC-SEA", "delay": 45},
        ]
        
        self.people = [("Ravi", "economy"), ("Tom", "first"), ("Mia", "economy")]
        
        self.records = [
            "AS101,SEA,LAX,on_time",
            "AS202,SEA,PDX,delayed",
            "AS303,PDX,SEA,cancelled",
        ]
        
        self.delays = [("AS505", 40), ("AS202", 25), ("AS101", 40), ("AS606", 0)]

        self.loyalty = {
            "Priya": {"miles": 52000, "tier": "gold"},
            "Sam":   {"miles": 8000,  "tier": "basic"},
        }
    
    # Total revenue
    def level_1_total_revenue(self):
        """
        Write total_revenue(orders) that returns seats × price added up across all orders.
        Expected: 434.0
        """
        total = 0
        
        for _, seat, price in self.orders:
             total += seat * price
            
        return total
    
    # Seats for one flight
    def level_1_seats_for(self, flight: str) -> int:
        """
        Using the same orders, write seats_for(orders, flight_number) 
        that returns the seats booked for that flight, or 0 if it isn't there.
        Expected: seats_for(orders, "AS202") → 1, and seats_for(orders, "XX") → 0
        """
        
        for fl, seat, _ in self.orders:
            if fl == "flight":
                return seat

        return 0

    # Bag holders
    def level_2_names_with_bags(self):
        """
        Write names_with_bags(passengers) that returns the names of 
        everyone with at least one bag, in their original order.
        Expected: ['Ravi', 'Tom']
        """
        names = []
        for passenger in self.passengers:
            
            if passenger["bags"] >= 1:
                names.append(passenger["name"])
        
        return names
    
    # Unique rows
    def level_2_seat_rows(self):
        """
        Write seat_rows(passengers) that returns the 
        unique row numbers as integers, sorted from lowest to highest. 
        The row is the seat without its last letter, so "12A" is row 12.
        Expected: [3, 12]
        """
        
        unique_rows : set[int] = set()
        
        for passenger in self.passengers:
            seat = passenger["seat"]
            row: int = int(seat[:-1])
            
            unique_rows.add(row)
        
        return sorted(unique_rows)
        
    # Totals per route
    def level_3_total_per_route(self):
        """
        Write total_per_route(routes) that returns a list 
        with the total bookings for each route.
        Expected: [21, 5, 10]   
        """
        
        result = []
        
        for route in self.routes:
            result.append(sum(route))
        
        return result
    
    # Busiest day
    def level_3_busiest_day(self, bookings: list[int]):
        """
        Write busiest_day(bookings) that takes one route's list 
        and returns the index of its highest value. 
        If there's a tie, return the first one.
        Expected: busiest_day([5, 7, 9]) → 2
        """
        
        best_index = 0
        
        for b in range(1, len(bookings)):
            if bookings[b] > bookings[best_index]:
                best_index = b
        
        return best_index
    
    # Worst route
    def level_4_worst_route(self) -> str:
        """
        Write worst_route(flights) that returns the route with the most flights delayed over 15 minutes.
        Expected: 'SEA-LAX'
        """
        
        worst_route = ""
        worst_delay = -1
        
        route_counts = {}
        
        for flight in self.flights:
            route = flight["flight"]
            delay = flight["delay"]
            
            if delay > 15:
                if route not in route_counts:
                    route_counts[route] = 1
                else:
                    route_counts[route] = route_counts[route] + int(delay)
         
        for route, count in route_counts.items():
            
            if count > worst_delay:
                worst_delay = count
                worst_route = route
                
        return worst_route
    
    # Group by class
    def level_4_group_by_class(self):
        """
        Write group_by_class(people) that returns a dict of class → list of names.
        Expected: {'economy': ['Ravi', 'Mia'], 'first': ['Tom']}
        """
        
        group_class : defaultdict[str, list[str]] = defaultdict(list)
        
        for name, cl in self.people:
            group_class[cl].append(name)
            
        return dict(group_class)
            
    # Problem flights
    def level_5_problem_flights(self) -> list[str]:
        """
        Write problem_flights(records) that returns the flight numbers whose status is not on_time.
        Hint: "a,b,c".split(",") gives you ["a", "b", "c"].
        Expected: ['AS202', 'AS303']
        """
        result = []
        
        for record in self.records:
            flight, _, _, status = record.split(",")
            
            if status != "on_time":
                result.append(flight)
        
        return result
        
    # Unique airports
    def level_5_unique_airports(self) -> list[str]:
        """
        Write unique_airports(records) that returns a sorted list of every airport code that appears as an origin or a destination, with no repeats.
        Expected: ['LAX', 'PDX', 'SEA']
        """
        
        result = set()
        
        for record in self.records:
            _, src, dest, _  = record.split(",")
            
            result.add(src)
            result.add(dest)
            
        return sorted(result)
    
    # Sort by delay, then by flight
    def level_6_sort_delays(self):
        """
        Write sort_delays(delays) that sorts by delay from highest to lowest. When two delays tie, sort those flights alphabetically by flight number.
        Expected: [('AS101', 40), ('AS505', 40), ('AS202', 25), ('AS606', 0)]
        """
        
        result = sorted(self.delays, key=lambda x: (-x[1], x[0]))
        
        return result
        
    def level_6_top_n_delays(self, n: int):
        """
        Using sort_delays from K, write top_n_delays(delays, n) that returns the flight numbers of the n worst delays.
        Expected: top_n_delays(delays, 2) → ['AS101', 'AS505']
        """
        
        sorted_delays = self.level_6_sort_delays()
        
        result= []
        
        for flight,_ in sorted_delays[:n]:
            result.append(flight)
        
        return result
  
    def level_7_unique_in_order(self, items: list[str]):
        """
        Write unique_in_order(items) that removes duplicates but keeps the first appearance of each item in its original position. Don't use sorted, since it would change the order.
        Expected: unique_in_order(["SEA", "LAX", "SEA", "PDX", "LAX"]) → ['SEA', 'LAX', 'PDX']
        """
        
        seen : set[str] = set()
        result = []
        
        for airport in items:
            if airport not in seen:
                result.append(airport)
                seen.add(airport)
        
        return result
    
    def level_7_add_miles(self, name, miles):
        """
        Adds miles to a member and returns their new total. If the member isn't in the dictionary yet, create them with tier "basic".
        Expected:
        add_miles(loyalty, "Sam", 2000) → 10000
        add_miles(loyalty, "Zed", 500) → 500
        """
        if name not in self.loyalty:
            self.loyalty[name] = {"miles":0, "tier": "basic"}
        
        self.loyalty[name]["miles"] += miles
        tier: str = self.loyalty[name]["tier"]
        
        return tier
     
class WarmUp:
    
    def __init__(self) -> None:
        self.scores = [("Ana", 88), ("Ben", 92), ("Cy", 88), ("Dee", 70)]    
        self.routes = ["SEA-LAX", "SEA-PDX", "LAX-SEA"]
        self.rows = [["AS1", "12"], ["AS2", "x"], ["AS3", "30"]]
        
    def highest_scorers(self):
        """Returns the names with the highest score, in input order."""
        
        highest_score = float("-inf")
        
        for name, score in self.scores:
            highest_score = max(highest_score, score)
        
        result = []
        
        for name,score in self.scores:
            if score >= highest_score:
                result.append(name)
        
        return result
    
    def departures_per_airport(self):
        """Counts how many routes start at each origin."""
        origin_count= {}
        
        for route in self.routes:
            src , _ = route.split("-")
            origin_count[src] = origin_count.get(src, 0) + 1
        
        return origin_count
    
    def total_delay_over(self, minimum):
        """Adds the delays that are at least minimum. Skip any row whose delay isn't a valid number."""
        
        result = 0
        for _, val in self.rows:
            if not val.isdigit():
                continue
            delay = int(val)
            if delay < minimum:
                continue
            
            result += delay
        
        return result
        
            
        
        
        
        
        
        