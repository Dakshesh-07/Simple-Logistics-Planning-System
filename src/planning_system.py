import itertools

class PlanningSystem:
    def __init__(self, problem):
        """
        Initialize the planning system with a logistics problem.
        
        Args:
            problem (LogisticsProblem): The logistics problem to solve
        """
        self.problem = problem
    
    def plan_route(self):
        """
        Plan the optimal route for visiting all destinations.
        
        Returns:
            tuple: (best_route, min_distance) where best_route is a tuple of locations
                  and min_distance is the total distance of the route
        """
        all_locations = self.problem.locations
        
        # Generate all possible routes (permutations of destinations)
        possible_routes = list(itertools.permutations(all_locations[1:]))
        
        # Add warehouse to each route (start and end at the warehouse)
        routes_with_warehouse = [
            (self.problem.warehouse,) + route + (self.problem.warehouse,)
            for route in possible_routes
        ]
        
        # Calculate total distance for each route
        routes_distances = [
            (route, self.problem.total_distance(route))
            for route in routes_with_warehouse
        ]
        
        # Choose the route with the minimum total distance
        best_route, min_distance = min(routes_distances, key=lambda x: x[1])
        
        return best_route, min_distance
