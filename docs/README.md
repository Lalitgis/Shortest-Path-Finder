# Shortest Path Router QGIS Plugin

A powerful QGIS plugin for calculating optimal routes between two points on a network using the A* algorithm. This plugin replaces the functionality of the deprecated "Road to graph" plugin with a modern, user-friendly interface.

## Features

### Core Functionality
- **Interactive Map Clicking**: Click directly on the map to select start and end points
- **A* Pathfinding Algorithm**: Efficient shortest path calculation optimized for large networks
- **Real-time Visualization**: See the calculated route highlighted on the map
- **Multiple Output Formats**: Export routes as GeoJSON or Shapefiles

### Output Information
- **Distance Calculation**: Get accurate route distances in map units
- **Travel Time Estimation**: Approximate travel time based on route characteristics
- **Step-by-Step Directions**: Detailed navigation instructions with bearings and distances
- **Route Attributes**: Store start/end coordinates and distance with route data

### Network Support
- **Any Polyline Layer**: Works with any vector layer containing line geometries
- **Flexible Snapping**: Configurable snap distance to network (default: 100 units)
- **Node Tolerance**: Adjustable tolerance for merging nearby nodes
- **Bidirectional Networks**: Automatically handles line segments in both directions

## Installation

### Requirements
- QGIS 3.16 or higher
- Python 3.7+
- PyQt5

### Installation Steps

1. **Find QGIS Plugin Directory**
   - Windows: `C:\Users\[YourUsername]\AppData\Roaming\QGIS\QGIS3\profiles\default\python\plugins`
   - Linux: `~/.local/share/QGIS/QGIS3/profiles/default/python/plugins`
   - macOS: `~/Library/Application Support/QGIS/QGIS3/profiles/default/python/plugins`

2. **Create Plugin Folder**
   ```bash
   mkdir shortest_path_router
   cd shortest_path_router
   ```

3. **Copy Plugin Files**
   Copy all the plugin files to the folder:
   - `__init__.py`
   - `shortest_path_router.py`
   - `router_dialog.py`
   - `pathfinding.py`
   - `metadata.txt`

4. **Restart QGIS**

5. **Enable Plugin**
   - Go to: Plugins → Manage and Install Plugins
   - Search for "Shortest Path Router"
   - Check the box to enable it

## Usage

### Basic Workflow

1. **Load Network Data**
   - Add a vector layer with line geometries (e.g., roads, pipes, networks) to your QGIS project

2. **Open Plugin**
   - Go to: Vector → Analysis → Shortest Path Router
   - A dock widget will appear on the left side

3. **Select Network Layer**
   - In the "Network Layer" section, choose your road/network layer from the dropdown

4. **Set Start Point**
   - Click the green "📍 Select on Map" button under "Start Point"
   - Click on the map where your route should start
   - OR manually enter X, Y coordinates in the input fields

5. **Set End Point**
   - Click the blue "📍 Select on Map" button under "End Point"
   - Click on the map where your route should end
   - OR manually enter X, Y coordinates in the input fields

6. **Configure Settings** (Optional)
   - **Snap Distance**: How far the algorithm will search for the network (default: 100 units)
   - **Node Tolerance**: For merging nodes that are very close together (default: 0.001)

7. **Calculate Path**
   - Click "🚀 Calculate Shortest Path"
   - The plugin will compute the optimal route

8. **View Results**
   - Route will appear highlighted in red on the map
   - Distance and step-by-step directions will display below
   - Map will automatically zoom to show the entire route

9. **Export Route** (Optional)
   - **💾 Save to Layer (GeoJSON)**: Creates a new memory layer that you can save later
   - **💾 Save to Shapefile**: Directly saves to a shapefile on disk

### Advanced Settings

#### Snap Distance
- Controls how far from the network the algorithm will search for connection points
- Larger values allow more flexibility but may produce unexpected results
- Recommended range: 50-500 units (depending on your data)

#### Node Tolerance
- Controls merging of nodes that are very close together
- Prevents duplicate/redundant nodes in the graph
- Smaller values = more precise but slower calculations
- Recommended range: 0.0001 - 0.01 (in coordinate units)

## How It Works

### Algorithm: A* Pathfinding

The plugin uses the A* algorithm, which combines:
1. **Actual Cost (G Score)**: Distance traveled from start point
2. **Heuristic Estimate (H Score)**: Straight-line distance to endpoint
3. **Total Cost (F Score)**: G + H

This approach finds optimal paths quickly, especially for large networks.

### Network Graph Construction

1. All line segments from the selected layer are converted to edges
2. Endpoints of line segments become nodes
3. Adjacent nodes within the tolerance are merged
4. An adjacency list is built for efficient traversal

### Route Calculation Steps

1. Find nearest network node to start point (within snap distance)
2. Find nearest network node to end point (within snap distance)
3. Apply A* algorithm to find shortest path
4. Convert node path back to coordinates
5. Calculate total distance and generate directions

## Coordinate System

The plugin works with your QGIS project's current coordinate system. All coordinates and distances use the project's CRS (Coordinate Reference System).

For best results:
- Use a projected coordinate system (e.g., UTM) for accurate distance calculations
- Avoid geographic coordinate systems (lat/lon) for distance-sensitive analysis

## Troubleshooting

### "No route found" Error

**Possible causes:**
- Start/end point is too far from network (increase snap distance)
- Network is not connected between start and end points
- Network layer has no line geometries
- Wrong layer selected

**Solutions:**
- Increase the "Snap Distance" value (try 500 or 1000)
- Check that network has continuous connection
- Verify the layer contains line geometries
- Use Plugins → Manage and Install Plugins to reinstall if corrupted

### Route Seems Incorrect

**Possible causes:**
- Network has one-way restrictions not configured
- Multiple overlapping network layers
- Network has disconnected segments

**Solutions:**
- Use the "Snap Distance" setting to refine snapping behavior
- Ensure only relevant network layer is visible
- Verify network connectivity before calculating

### Plugin Won't Load

**Possible causes:**
- QGIS version is older than 3.16
- Python 3.7+ not available
- Plugin files missing or corrupted

**Solutions:**
- Upgrade QGIS to 3.16 or newer
- Check Python version in QGIS (Plugins → Python Console)
- Reinstall the plugin

## Examples

### Example 1: Road Network Routing
```
1. Load a roads shapefile (OSM roads or similar)
2. Select the roads layer
3. Click on a starting location (hospital, fire station, etc.)
4. Click on destination
5. Get turn-by-turn directions for the route
```

### Example 2: Utility Network Analysis
```
1. Load a pipe/power line network
2. Find shortest path for maintenance route
3. Export the route to a shapefile
4. Share with field crews for execution
```

### Example 3: Network Planning
```
1. Load proposed network segments
2. Test connectivity between two important nodes
3. Identify missing segments if no route found
4. Refine network topology
```

## Performance

### Speed Considerations

- **Small networks** (< 1,000 nodes): Typically < 1 second
- **Medium networks** (1,000 - 50,000 nodes): 1-5 seconds
- **Large networks** (> 50,000 nodes): 5-30 seconds

The A* algorithm is much faster than exhaustive search but still depends on:
- Number of nodes in the network
- Complexity of network structure (branching factor)
- Snap distance (larger = slower search)

### Optimization Tips

1. Use a smaller snap distance if possible
2. Filter network layer to only relevant features before calculating
3. Use projected CRS instead of geographic
4. Simplify line geometries if they have many vertices

## Output Format Details

### Route Layer Attributes

When exporting, the route layer includes:
- `distance`: Total route distance in map units
- `start_x`, `start_y`: Starting point coordinates
- `end_x`, `end_y`: Ending point coordinates
- `geometry`: LineString with all route points

### Directions Format

Directions include:
1. Navigation instruction with cardinal direction
2. Distance for that segment
3. Total route summary

Example:
```
START: Navigate from starting point to network
Step 1: Continue NE for 245.32 units
Step 2: Continue E for 189.45 units
... and 5 more segments ...
DESTINATION: Arrive at end point
```

## Limitations

1. **One-way Streets**: Currently treats all networks as bidirectional. For one-way restrictions, preprocess your network layer
2. **Turn Restrictions**: No support for turn restrictions. Advanced routing requires pre-computed routing tables
3. **Time-dependent Routing**: No support for time-varying travel times. Use constant speed assumption
4. **Network Attributes**: Does not use speed or time fields. All distances are geometric

## Future Enhancements

Potential features for future versions:
- Speed field support for time-based routing
- One-way direction field support
- Turn restriction table support
- Multi-destination routing
- Isochrone generation
- Real-time traffic-aware routing
- Support for vehicle restrictions (width, height, weight)

## Technical Details

### Dependencies

- **QGIS Core**: QgsVectorLayer, QgsGeometry, QgsPoint
- **QGIS GUI**: QgsMapToolEmitPoint, QgsMapCanvas
- **PyQt5**: UI widgets and dialogs
- **Python stdlib**: heapq, dataclasses, math

### File Structure

```
shortest_path_router/
├── __init__.py              # Plugin entry point
├── metadata.txt             # Plugin metadata
├── shortest_path_router.py  # Main plugin class
├── router_dialog.py         # UI and interaction
├── pathfinding.py           # A* algorithm implementation
└── README.md                # This file
```

### Key Classes

- **RoutingEngine**: High-level routing interface
- **NetworkGraph**: Builds graph from vector layer
- **AStarPathfinder**: A* algorithm implementation
- **ShortestPathRouterDialog**: Qt UI widget
- **PointPickerTool**: Map interaction tool

## Contributing

To improve this plugin:

1. Identify issues or desired features
2. Modify the code
3. Test thoroughly with various network datasets
4. Submit improvements with test cases

## License

MIT License - Feel free to use, modify, and distribute

## Citation

If you use this plugin in your work, please cite:

```
Shortest Path Router Plugin for QGIS (v1.0.0)
Available: https://github.com/yourusername/shortest-path-router
```

## Support and Contact

For issues, questions, or suggestions:
- Email: lalitiaas@gmail.com
- Report issues on GitHub

## References

- [QGIS Plugin Development Documentation](https://docs.qgis.org/testing/en/docs/pyqgis_developer_guide/)
- [A* Pathfinding Algorithm](https://en.wikipedia.org/wiki/A*_search_algorithm)
- [QGIS Network Analysis](https://docs.qgis.org/3.28/en/docs/user_manual/processing/algs/qgis/vectoranalysis.html)
- [Original Road Graph Plugin](https://download.qgis.org/qgisdata/2.8/en/docs/user_manual/plugins/plugins_road_graph.html)

## Changelog

### Version 1.0.0 (2024)
- Initial release
- A* algorithm implementation
- Interactive map clicking
- Route visualization
- GeoJSON and Shapefile export
- Step-by-step directions
- Distance calculation

---

**Last Updated**: May 2026
**Tested with**: QGIS 3.28 LTR
**Python Version**: 3.9+
