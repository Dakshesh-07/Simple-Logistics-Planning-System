class LogisticsProblem:
    def __init__(self, warehouse, destinations):
        """
        Initialize the logistics problem with a warehouse and destinations.
        
        Args:
            warehouse (tuple): (x, y) coordinates of the warehouse
            destinations (list): list of (x, y) coordinates for delivery destinations
        """
        self.warehouse = warehouse
        self.destinations = destinations
        self.locations = [warehouse] + destinations
    
    def distance(self, loc1, loc2):
        """
        Calculate the straight-line distance between two locations.
        
        Args:
            loc1 (tuple): (x, y) coordinates of first location
            loc2 (tuple): (x, y) coordinates of second location
            
        Returns:
            float: Euclidean distance between the two locations
        """
        return ((loc1[0] - loc2[0]) ** 2 + (loc1[1] - loc2[1]) ** 2) ** 0.5
    
    def total_distance(self, route):
        """
        Calculate the total distance of a given route.
        
        Args:
            route (list): List of locations representing the delivery route
            
        Returns:
            float: Total distance of the route
        """
        total_dist = 0
        for i in range(len(route) - 1):
            total_dist += self.distance(route[i], route[i + 1])
        return total_dist
