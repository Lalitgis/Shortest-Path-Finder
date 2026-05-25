"""
Simple example of using Shortest Path Router plugin programmatically

This script demonstrates how to use the routing engine directly
without the GUI.
"""

from qgis.core import QgsProject, QgsPoint


def find_simple_route():
    """
    Find a route between two points on a road network
    """
    from shortest_path_router.pathfinding import RoutingEngine

    # Get the QGIS project
    project = QgsProject.instance()

    # Get the roads layer
    # Adjust the layer name to match your data
    roads_layer = None
    for layer in project.mapLayers().values():
        if layer.name() == "roads":  # Change to your layer name
            roads_layer = layer
            break

    if not roads_layer:
        print("Error: Could not find 'roads' layer")
        return

    # Create routing engine
    routing_engine = RoutingEngine(roads_layer, tolerance=0.001)

    # Define start and end points
    # Adjust coordinates to match your data
    start_point = QgsPoint(-122.4194, 37.7749)  # San Francisco example
    end_point = QgsPoint(-122.2713, 37.8044)    # Oakland example

    # Find route
    print("Calculating shortest path...")
    route_points, distance, directions = routing_engine.find_route(
        start_point,
        end_point,
        snap_distance=200  # Search radius for network
    )

    # Display results
    if route_points:
        print(f"\nRoute found!")
        print(f"Total distance: {distance:.2f} units")
        print(f"Number of waypoints: {len(route_points)}")
        print("\nDirections:")
        for direction in directions:
            print(f"  - {direction}")

        # Print waypoints
        print("\nWaypoints:")
        for i, point in enumerate(route_points):
            print(f"  {i+1}. ({point.x():.6f}, {point.y():.6f})")
    else:
        print("Error: No route found between points")


def find_route_and_save(output_path):
    """
    Find a route and save it as a shapefile
    """
    from shortest_path_router.pathfinding import RoutingEngine
    from qgis.core import QgsVectorLayer, QgsFeature, QgsGeometry, \
                          QgsLineString, QgsField, QgsVectorFileWriter
    from PyQt5.QtCore import QVariant

    # ... (setup code as above) ...

    project = QgsProject.instance()
    roads_layer = project.mapLayersByName("roads")[0]

    routing_engine = RoutingEngine(roads_layer)

    start_point = QgsPoint(-122.4194, 37.7749)
    end_point = QgsPoint(-122.2713, 37.8044)

    route_points, distance, _ = routing_engine.find_route(
        start_point,
        end_point,
        snap_distance=200
    )

    if not route_points:
        print("No route found")
        return

    # Create memory layer
    output_layer = QgsVectorLayer(
        "LineString?crs=EPSG:4326",
        "Route",
        "memory"
    )

    output_layer.startEditing()

    # Add fields
    output_layer.addAttribute(QgsField("distance", QVariant.Double))
    output_layer.addAttribute(QgsField("num_points", QVariant.Int))

    # Create feature
    line = QgsLineString(route_points)
    feature = QgsFeature()
    feature.setGeometry(QgsGeometry(line))
    feature.setAttributes([distance, len(route_points)])

    output_layer.addFeature(feature)
    output_layer.commitChanges()

    # Save to shapefile
    QgsVectorFileWriter.writeAsVectorFormat(
        output_layer,
        output_path,
        "UTF-8",
        output_layer.crs()
    )

    print(f"Route saved to: {output_path}")


def batch_routing(start_points, end_points, roads_layer):
    """
    Find routes between multiple start/end point pairs
    """
    from shortest_path_router.pathfinding import RoutingEngine

    routing_engine = RoutingEngine(roads_layer)
    results = []

    for i, (start, end) in enumerate(zip(start_points, end_points)):
        print(f"Computing route {i+1}/{len(start_points)}...")

        route_points, distance, directions = routing_engine.find_route(
            start,
            end,
            snap_distance=200
        )

        if route_points:
            results.append({
                'start': start,
                'end': end,
                'distance': distance,
                'waypoints': route_points,
                'directions': directions
            })
        else:
            print(f"  Warning: No route found for pair {i+1}")

    return results


if __name__ == "__main__":
    # Example 1: Simple route finding
    print("=" * 50)
    print("Example 1: Simple Route Finding")
    print("=" * 50)
    find_simple_route()

    # Example 2: Save route as shapefile
    # find_route_and_save("/tmp/my_route.shp")

    # Example 3: Batch routing
    # start_points = [QgsPoint(-122.4194, 37.7749), ...]
    # end_points = [QgsPoint(-122.2713, 37.8044), ...]
    # results = batch_routing(start_points, end_points, roads_layer)
