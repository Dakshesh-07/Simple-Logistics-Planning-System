import matplotlib.pyplot as plt

def visualize_route(route, title="Delivery Route"):
    """
    Visualize the delivery route using matplotlib.
    
    Args:
        route (list): List of (x, y) coordinates representing the route
        title (str): Title for the plot
    """
    # Extract x and y coordinates
    x_coords = [loc[0] for loc in route]
    y_coords = [loc[1] for loc in route]
    
    # Create the plot
    plt.figure(figsize=(10, 10))
    
    # Plot the route
    plt.plot(x_coords, y_coords, 'b-', zorder=1)
    
    # Plot the locations
    plt.scatter(x_coords, y_coords, c='red', s=100, zorder=2)
    
    # Highlight warehouse
    plt.scatter([route[0][0]], [route[0][1]], c='green', s=200, label='Warehouse', zorder=3)
    
    # Add location labels
    for i, (x, y) in enumerate(route):
        if i == 0:
            label = 'W'  # Warehouse
        else:
            label = f'D{i}'  # Destination
        plt.annotate(label, (x, y), xytext=(5, 5), textcoords='offset points')
    
    plt.title(title)
    plt.grid(True)
    plt.legend()
    plt.axis('equal')
    plt.show()
