from src.logistics_problem import LogisticsProblem
from src.planning_system import PlanningSystem
from src.visualizer import visualize_route

def main():
    # Define the logistics problem
    warehouse = (0, 0)
    destinations = [
        (3, 4),   # Destination 1
        (6, 1),   # Destination 2
        (2, 7),   # Destination 3
        (5, 5)    # Destination 4
    ]
    
    # Create and solve the problem
    problem = LogisticsProblem(warehouse, destinations)
    planner = PlanningSystem(problem)
    
    # Get the optimal route
    best_route, min_distance = planner.plan_route()
    
    # Print the results
    print("\nOptimal Delivery Route:")
    print("----------------------")
    for i, location in enumerate(best_route):
        if i == 0 or i == len(best_route) - 1:
            print(f"Warehouse: {location}")
        else:
            print(f"Destination {i}: {location}")
    print(f"\nTotal distance: {min_distance:.2f} units")
    
    # Visualize the route
    visualize_route(best_route, "Optimal Delivery Route")

if __name__ == "__main__":
    main()
