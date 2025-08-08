<<<<<<< HEAD
# Simple Logistics Planning System

A Python-based logistics planning system that optimizes delivery routes for a single warehouse and multiple destinations.

## Features

- Calculate optimal delivery routes
- Visualize routes using matplotlib
- Calculate total distance for each route
- Easily extendable for additional constraints and optimization criteria

## Project Structure

- `src/logistics_problem.py`: Core problem definition and distance calculations
- `src/planning_system.py`: Route optimization implementation
- `src/visualizer.py`: Route visualization using matplotlib
- `main.py`: Example usage and demonstration

## Requirements

- Python 3.x
- matplotlib

## Installation

1. Clone the repository:
```bash
git clone https://github.com/Dakshesh-07/Simple-Logistics-Planning-System.git
cd Simple-Logistics-Planning-System
```

2. Create a virtual environment (optional but recommended):
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows, use `.venv\Scripts\activate`
```

3. Install required packages:
```bash
pip install matplotlib
```

## Usage

Run the example scenario:
```bash
python main.py
```

This will:
1. Create a sample problem with one warehouse and four destinations
2. Calculate the optimal delivery route
3. Display the route and total distance
4. Show a visualization of the route

## Customization

You can modify the warehouse location and destinations in `main.py`:

```python
warehouse = (0, 0)
destinations = [
    (3, 4),   # Destination 1
    (6, 1),   # Destination 2
    (2, 7),   # Destination 3
    (5, 5)    # Destination 4
]
```

## License

MIT License
=======
# Simple-Logistics-Planning-System
 This report presents the development of a simple planning system for a logistics problem. The  problem involves determining the optimal route for delivering packages from a warehouse to  multiple destinations and returning to the warehouse while minimizing the total travel distance 
>>>>>>> 5a37e62da900a7fdf8729e2cd4b22063535353d8
