"""
Shortest Path Finding Module for QGIS
Implements A* algorithm for efficient pathfinding on network layers
"""

import heapq
import math
from dataclasses import dataclass
from typing import List, Tuple, Dict, Optional
from qgis.core import QgsGeometry, QgsPoint, QgsLineString, QgsFeature, QgsField
from PyQt5.QtCore import QVariant


@dataclass
class Node:
    """Represents a node in the network graph"""
    point: QgsPoint
    feature_id: int
    segment_index: int

    def __hash__(self):
        return hash((self.point.x(), self.point.y(), self.feature_id))

    def __eq__(self, other):
        if not isinstance(other, Node):
            return False
        return (self.point.x() == other.point.x() and
                self.point.y() == other.point.y() and
                self.feature_id == other.feature_id)


@dataclass
class Edge:
    """Represents an edge between two nodes"""
    start_node: Node
    end_node: Node
    length: float
    feature_id: int
    bearing: float  # Direction angle


class NetworkGraph:
    """Builds and manages a network graph from polyline features"""

    def __init__(self, layer, tolerance=0.001):
        """
        Initialize network graph from a layer

        Args:
            layer: QGIS vector layer with line/multiline geometry
            tolerance: Snapping tolerance for node merging
        """
        self.layer = layer
        self.tolerance = tolerance
        self.nodes: Dict[Tuple[float, float], Node] = {}
        self.edges: List[Edge] = []
        self.node_neighbors: Dict[Node, List[Edge]] = {}

        self._build_graph()

    def _build_graph(self):
        """Build the network graph from layer features"""
        node_id = 0

        # Iterate through all features in the layer
        for feature in self.layer.getFeatures():
            geometry = feature.geometry()
            feature_id = feature.id()

            if geometry.isMultipart():
                lines = geometry.asMultiPolyline()
            else:
                lines = [geometry.asPolyline()]

            for line_idx, line in enumerate(lines):
                if len(line) < 2:
                    continue

                prev_node = None

                # Process each point in the line
                for point_idx, point in enumerate(line):
                    qgs_point = QgsPoint(point)
                    snapped_node = self._snap_or_create_node(
                        qgs_point, feature_id, point_idx
                    )

                    if prev_node and snapped_node != prev_node:
                        # Create edge between consecutive nodes
                        length = prev_node.point.distance(snapped_node.point)
                        bearing = self._calculate_bearing(prev_node.point, snapped_node.point)

                        edge = Edge(
                            start_node=prev_node,
                            end_node=snapped_node,
                            length=length,
                            feature_id=feature_id,
                            bearing=bearing
                        )

                        self.edges.append(edge)

                        # Build adjacency list
                        if prev_node not in self.node_neighbors:
                            self.node_neighbors[prev_node] = []
                        self.node_neighbors[prev_node].append(edge)

                    prev_node = snapped_node

    def _snap_or_create_node(self, point: QgsPoint, feature_id: int,
                            segment_index: int) -> Node:
        """Snap point to existing node or create new one"""
        key = (round(point.x() / self.tolerance) * self.tolerance,
               round(point.y() / self.tolerance) * self.tolerance)

        if key in self.nodes:
            return self.nodes[key]

        node = Node(point=point, feature_id=feature_id, segment_index=segment_index)
        self.nodes[key] = node
        return node

    @staticmethod
    def _calculate_bearing(start: QgsPoint, end: QgsPoint) -> float:
        """Calculate bearing angle in degrees"""
        dx = end.x() - start.x()
        dy = end.y() - start.y()
        bearing = math.atan2(dx, dy)
        return math.degrees(bearing) % 360

    def get_nearest_node(self, point: QgsPoint, snap_distance: float = 100) -> Optional[Node]:
        """Find the nearest node to a point"""
        nearest = None
        min_distance = snap_distance

        for node in self.nodes.values():
            distance = node.point.distance(point)
            if distance < min_distance:
                nearest = node
                min_distance = distance

        return nearest


class AStarPathfinder:
    """A* pathfinding algorithm implementation"""

    def __init__(self, graph: NetworkGraph):
        """Initialize pathfinder with a network graph"""
        self.graph = graph

    @staticmethod
    def _heuristic(node: Node, goal: Node) -> float:
        """Euclidean distance heuristic"""
        dx = node.point.x() - goal.point.x()
        dy = node.point.y() - goal.point.y()
        return math.sqrt(dx*dx + dy*dy)

    def find_path(self, start: Node, end: Node) -> Tuple[List[Node], float]:
        """
        Find shortest path using A* algorithm

        Args:
            start: Starting node
            end: Ending node

        Returns:
            Tuple of (path as list of nodes, total distance)
        """
        open_set = []
        heapq.heappush(open_set, (0, id(start), start))

        came_from: Dict[Node, Node] = {}
        g_score: Dict[Node, float] = {start: 0}
        f_score: Dict[Node, float] = {start: self._heuristic(start, end)}

        closed_set = set()

        while open_set:
            _, _, current = heapq.heappop(open_set)

            if current == end:
                return self._reconstruct_path(came_from, current), g_score[current]

            closed_set.add(current)

            # Check neighbors
            if current in self.graph.node_neighbors:
                for edge in self.graph.node_neighbors[current]:
                    neighbor = edge.end_node

                    if neighbor in closed_set:
                        continue

                    tentative_g = g_score[current] + edge.length

                    if neighbor not in g_score or tentative_g < g_score[neighbor]:
                        came_from[neighbor] = current
                        g_score[neighbor] = tentative_g
                        f_score[neighbor] = tentative_g + self._heuristic(neighbor, end)

                        heapq.heappush(
                            open_set,
                            (f_score[neighbor], id(neighbor), neighbor)
                        )

        return [], float('inf')  # No path found

    @staticmethod
    def _reconstruct_path(came_from: Dict[Node, Node], current: Node) -> List[Node]:
        """Reconstruct path from A* search results"""
        path = [current]
        while current in came_from:
            current = came_from[current]
            path.append(current)
        return list(reversed(path))


class RoutingEngine:
    """High-level routing engine combining graph building and pathfinding"""

    def __init__(self, layer, tolerance=0.001):
        """Initialize routing engine with a network layer"""
        self.layer = layer
        self.graph = NetworkGraph(layer, tolerance)
        self.pathfinder = AStarPathfinder(self.graph)

    def find_route(self, start_point: QgsPoint, end_point: QgsPoint,
                   snap_distance: float = 100) -> Tuple[Optional[List[QgsPoint]], float, List[str]]:
        """
        Find optimal route between two points

        Args:
            start_point: Starting point coordinates
            end_point: Ending point coordinates
            snap_distance: Maximum distance to snap to network

        Returns:
            Tuple of (route geometry points, total distance, directions)
        """
        # Find nearest nodes
        start_node = self.graph.get_nearest_node(start_point, snap_distance)
        end_node = self.graph.get_nearest_node(end_point, snap_distance)

        if not start_node or not end_node:
            return None, 0, ["Error: Could not snap to network"]

        # Find path
        path_nodes, distance = self.pathfinder.find_path(start_node, end_node)

        if not path_nodes:
            return None, 0, ["Error: No route found"]

        # Convert nodes to geometry points
        route_points = [node.point for node in path_nodes]

        # Generate directions
        directions = self._generate_directions(path_nodes, distance)

        return route_points, distance, directions

    @staticmethod
    def _generate_directions(nodes: List[Node], total_distance: float) -> List[str]:
        """Generate step-by-step directions"""
        directions = [
            f"START: Navigate from starting point to network",
            f"TOTAL ROUTE: {total_distance:.2f} units",
        ]

        if len(nodes) > 1:
            for i in range(1, min(len(nodes), 6)):  # Limit to first 5 segments
                prev_node = nodes[i-1]
                curr_node = nodes[i]
                segment_distance = prev_node.point.distance(curr_node.point)

                bearing = NetworkGraph._calculate_bearing(prev_node.point, curr_node.point)
                direction = NetworkGraph._get_cardinal_direction(bearing)

                directions.append(
                    f"Step {i}: Continue {direction} for {segment_distance:.2f} units"
                )

            if len(nodes) > 6:
                directions.append(f"... and {len(nodes) - 6} more segments ...")

        directions.append("DESTINATION: Arrive at end point")

        return directions

    @staticmethod
    def _get_cardinal_direction(bearing: float) -> str:
        """Convert bearing to cardinal direction"""
        directions = ['N', 'NNE', 'NE', 'ENE', 'E', 'ESE', 'SE', 'SSE',
                     'S', 'SSW', 'SW', 'WSW', 'W', 'WNW', 'NW', 'NNW']
        index = round(bearing / 22.5) % 16
        return directions[index]
