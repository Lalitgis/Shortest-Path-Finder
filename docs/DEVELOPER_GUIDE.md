# Shortest Path Router - Developer Guide

This guide covers architecture, customization, and extension of the plugin.

## Architecture Overview

### Module Structure

```
shortest_path_router/
├── __init__.py              # Plugin loader and factory function
├── shortest_path_router.py  # Main plugin class (QGIS integration)
├── router_dialog.py         # UI dialog and user interaction
├── pathfinding.py           # Core algorithms (A*, graph building)
└── metadata.txt             # Plugin metadata
```

### Component Relationships

```
QGIS Interface
    ↓
shortest_path_router.py (Plugin main class)
    ↓
router_dialog.py (UI Dialog)
    ├→ User Input Handling
    ├→ Map Tool Integration
    └→ Visualization
    ↓
pathfinding.py (Routing Engine)
    ├→ NetworkGraph (builds graph from layer)
    ├→ AStarPathfinder (finds optimal path)
    └→ RoutingEngine (high-level interface)
```

## Core Classes

### pathfinding.py

#### Node
Represents a point in the network graph.

```python
@dataclass
class Node:
    point: QgsPoint          # Geographic point
    feature_id: int          # ID of source feature
    segment_index: int       # Position in line segment
```

#### Edge
Represents a connection between nodes.

```python
@dataclass
class Edge:
    start_node: Node         # Starting node
    end_node: Node           # Ending node
    length: float            # Distance between nodes
    feature_id: int          # Source feature ID
    bearing: float           # Direction angle
```

#### NetworkGraph
Builds a routable network from vector layer.

```python
class NetworkGraph:
    def __init__(self, layer, tolerance=0.001):
        # Builds graph from layer features
    
    def get_nearest_node(self, point, snap_distance):
        # Finds closest network node to a point
```

**Key methods:**
- `_build_graph()`: Converts features to edges and nodes
- `_snap_or_create_node()`: Merges nearby nodes
- `_calculate_bearing()`: Gets direction between nodes

#### AStarPathfinder
Implements A* shortest path algorithm.

```python
class AStarPathfinder:
    def __init__(self, graph: NetworkGraph):
        self.graph = graph
    
    def find_path(self, start: Node, end: Node) 
        -> Tuple[List[Node], float]:
        # Returns (path, distance)
```

**Algorithm:**
1. Use priority queue (heapq) for open nodes
2. Track g_score (actual cost) and f_score (estimated total)
3. Heuristic: Euclidean distance to goal
4. Continue until goal found or no path exists

#### RoutingEngine
High-level interface combining all components.

```python
class RoutingEngine:
    def __init__(self, layer, tolerance=0.001):
        self.graph = NetworkGraph(layer, tolerance)
        self.pathfinder = AStarPathfinder(self.graph)
    
    def find_route(self, start_point, end_point, snap_distance)
        -> Tuple[List[QgsPoint], float, List[str]]:
        # Returns (route points, distance, directions)
```

### router_dialog.py

#### PointPickerTool
Custom map tool for capturing canvas clicks.

```python
class PointPickerTool(QgsMapToolEmitPoint):
    # Inherits from QGIS, captures mouse clicks
    # Emits canvasClicked(point) signal
```

#### ShortestPathRouterDialog
Main UI widget (dockable).

```python
class ShortestPathRouterDialog(QDockWidget):
    # Manages user interface
    # Handles user interactions
    # Visualizes results
```

**Key methods:**
- `init_ui()`: Build interface layout
- `refresh_layers()`: Update layer list
- `select_start_point()` / `select_end_point()`: Activate map tool
- `on_canvas_click()`: Handle map clicks
- `calculate_path()`: Compute shortest route
- `visualize_route()`: Draw route on map
- `export_route()` / `export_shapefile()`: Save results

## Customization Examples

### Example 1: Change Algorithm

To use Dijkstra instead of A*:

```python
# In pathfinding.py, create new class:
class DijkstraPathfinder:
    def __init__(self, graph):
        self.graph = graph
    
    def find_path(self, start, end):
        # Implement Dijkstra algorithm
        # (no heuristic, simpler but slower)
        pass

# In router_dialog.py, change:
# routing_engine = RoutingEngine(...)
# To use:
# routing_engine.pathfinder = DijkstraPathfinder(graph)
```

### Example 2: Add Speed Fields

To use speed attribute for travel time:

```python
# Modify pathfinding.py Edge class:
@dataclass
class Edge:
    # ... existing fields ...
    speed: float  # km/h or units/hour
    
    @property
    def travel_time(self):
        return self.length / self.speed  # in hours

# In NetworkGraph._build_graph():
for feature in self.layer.getFeatures():
    # Get speed from field:
    speed = feature['speed_field'] or 50  # default
    # Create edge with speed
    edge = Edge(..., speed=speed)
```

### Example 3: Change Visualization Color

In `router_dialog.py`, modify `visualize_route()`:

```python
# Change line color from red to green:
symbol = QgsSymbol.defaultSymbol(layer.geometryType())
symbol.setColor(QColor(0, 255, 0))  # Green instead of (255, 0, 0)
symbol.setWidth(3)  # Make thicker
```

### Example 4: Add One-Way Support

```python
# Modify Edge class:
@dataclass
class Edge:
    # ... existing fields ...
    one_way: bool = False
    forward: bool = True  # Direction allowed

# In NetworkGraph._build_graph():
for feature in self.layer.getFeatures():
    one_way = feature.attribute('oneway') == 'yes'
    if one_way and not reverse:  # Only forward
        edge = Edge(..., one_way=True, forward=True)
    else:
        edge = Edge(..., one_way=False, forward=True)
        if not one_way:
            # Add reverse edge too
            reverse_edge = Edge(...)
```

## Performance Optimization

### Reducing Search Space

```python
# Limit search radius for large networks:
def find_path(self, start, end, radius=1000):
    # Only consider nodes within radius
    nearby_nodes = [n for n in self.graph.nodes.values()
                    if n.point.distance(start) < radius]
    # Build subgraph from nearby_nodes only
```

### Caching

```python
# Cache graph for repeated queries on same layer:
class CachedRoutingEngine:
    _cache = {}  # Cache graphs by layer ID
    
    def __init__(self, layer):
        layer_id = layer.id()
        if layer_id in self._cache:
            self.graph = self._cache[layer_id]
        else:
            self.graph = NetworkGraph(layer)
            self._cache[layer_id] = self.graph
```

### Early Termination

```python
# Stop search if goal unreachable:
def find_path(self, start, end):
    # Check if endpoints connected
    # If too far apart, return early
    if start.point.distance(end.point) > max_allowed:
        return [], float('inf')
    # Otherwise continue with A*
```

## Testing

### Unit Testing Example

```python
# test_pathfinding.py
import unittest
from pathfinding import Node, Edge, AStarPathfinder, NetworkGraph

class TestAStarPathfinder(unittest.TestCase):
    def setUp(self):
        # Create simple graph: 1-2-3
        self.node1 = Node(QgsPoint(0, 0), 1, 0)
        self.node2 = Node(QgsPoint(10, 0), 1, 1)
        self.node3 = Node(QgsPoint(20, 0), 1, 2)
        
        # Create mock graph
        self.graph = MagicMock()
        self.graph.node_neighbors = {
            self.node1: [Edge(self.node1, self.node2, 10, 1, 0)],
            self.node2: [Edge(self.node2, self.node3, 10, 1, 0)]
        }
    
    def test_simple_path(self):
        pathfinder = AStarPathfinder(self.graph)
        path, distance = pathfinder.find_path(self.node1, self.node3)
        
        self.assertEqual(len(path), 3)
        self.assertEqual(distance, 20)
```

## API Reference

### RoutingEngine.find_route()

```python
def find_route(self, start_point: QgsPoint, end_point: QgsPoint,
               snap_distance: float = 100) 
    -> Tuple[Optional[List[QgsPoint]], float, List[str]]:
    """
    Find optimal route between two points.
    
    Args:
        start_point: Starting location (QgsPoint)
        end_point: Destination location (QgsPoint)
        snap_distance: Max distance to search for network nodes
    
    Returns:
        Tuple of:
        - List of route points (QgsPoint), or None if no path
        - Total distance in map units
        - List of direction strings
    
    Example:
        engine = RoutingEngine(roads_layer)
        points, distance, directions = engine.find_route(
            QgsPoint(10, 20),
            QgsPoint(50, 60),
            snap_distance=200
        )
        if points:
            print(f"Distance: {distance}")
            for direction in directions:
                print(direction)
    """
```

### NetworkGraph.get_nearest_node()

```python
def get_nearest_node(self, point: QgsPoint, 
                     snap_distance: float = 100) 
    -> Optional[Node]:
    """
    Find nearest network node to a point.
    
    Args:
        point: Query point (QgsPoint)
        snap_distance: Maximum search distance
    
    Returns:
        Nearest Node, or None if none found within snap_distance
    
    Example:
        graph = NetworkGraph(roads_layer)
        node = graph.get_nearest_node(QgsPoint(10, 20), 100)
        if node:
            print(f"Found node at {node.point}")
    """
```

## Debugging

### Enable Debug Output

Add to `pathfinding.py`:

```python
import logging
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

# In find_path():
logger.debug(f"Starting at {start.point}")
logger.debug(f"Goal: {end.point}")
logger.debug(f"Path found: {len(path)} nodes")
logger.debug(f"Distance: {distance}")
```

### Using Python Console in QGIS

```python
# In QGIS Python Console:
from shortest_path_router.pathfinding import RoutingEngine
from qgis.core import QgsProject, QgsPoint

# Get layer
project = QgsProject.instance()
layer = project.mapLayersByName('roads')[0]

# Create engine
engine = RoutingEngine(layer)

# Test find_route
points, distance, dirs = engine.find_route(
    QgsPoint(0, 0),
    QgsPoint(100, 100)
)

print(f"Found route: {distance} units")
```

## Extension Points

### Adding New Export Formats

```python
# In router_dialog.py, add new method:
def export_csv(self):
    """Export route as CSV"""
    if not hasattr(self, 'current_route'):
        return
    
    import csv
    with open('route.csv', 'w') as f:
        writer = csv.writer(f)
        writer.writerow(['Latitude', 'Longitude', 'Sequence'])
        for i, point in enumerate(self.current_route['points']):
            writer.writerow([point.y(), point.x(), i])
```

### Adding Custom Heuristics

```python
# In AStarPathfinder:
def _heuristic_manhattan(self, node, goal):
    """Manhattan distance heuristic"""
    dx = abs(node.point.x() - goal.point.x())
    dy = abs(node.point.y() - goal.point.y())
    return dx + dy

def _heuristic_euclidean(self, node, goal):
    """Euclidean distance heuristic (current)"""
    # ... existing code ...
```

## Documentation Standards

When modifying code, follow these standards:

```python
def function_name(param1, param2) -> ReturnType:
    """
    One-line summary of what function does.
    
    Longer description explaining the purpose, behavior,
    and any important details.
    
    Args:
        param1: Description of first parameter
        param2: Description of second parameter
    
    Returns:
        Description of return value and type
    
    Raises:
        ValueError: Condition when this is raised
        RuntimeError: Other error condition
    
    Example:
        >>> result = function_name(arg1, arg2)
        >>> print(result)
    """
    # Implementation
```

## Performance Benchmarks

Typical performance on different network sizes:

| Network Size | Nodes | Calculation Time | RAM Used |
|--------------|-------|------------------|----------|
| Small | < 1,000 | < 100 ms | < 10 MB |
| Medium | 1,000 - 10,000 | 100-500 ms | 10-50 MB |
| Large | 10,000 - 100,000 | 0.5 - 5 sec | 50-200 MB |
| Very Large | > 100,000 | 5-30 sec | 200+ MB |

## Common Pitfalls

### 1. Modifying NetworkGraph After Creation
Don't add/remove features from the layer after creating NetworkGraph - rebuild instead:

```python
# Wrong:
graph = NetworkGraph(layer)
# ... layer changes ...
# graph is now stale!

# Right:
graph = NetworkGraph(layer)
# Use graph
# If layer changes:
graph = NetworkGraph(layer)  # Rebuild
```

### 2. Not Handling No-Path Cases
Always check if route_points is None:

```python
# Wrong:
points, distance, _ = engine.find_route(...)
for point in points:  # Crashes if None!
    pass

# Right:
points, distance, _ = engine.find_route(...)
if points:
    for point in points:
        pass
else:
    print("No route found")
```

### 3. Using Decimal Precision
Node snapping uses coordinate rounding - be consistent:

```python
# Can cause precision issues:
node1 = Node(QgsPoint(10.123456789, 20.987654321), 1, 0)
node2 = Node(QgsPoint(10.123456788, 20.987654320), 2, 0)
# These won't merge even though very close!

# Solution: Use consistent tolerance
tolerance = 0.001  # 1 meter in lat/lon
```

## Contributing

To contribute improvements:

1. Test thoroughly with diverse networks
2. Document all changes with docstrings
3. Include unit tests for new functionality
4. Keep backward compatibility
5. Submit with example use cases

---

**Need Help?** See README.md for more information or email: lalitiaas@gmail.com
