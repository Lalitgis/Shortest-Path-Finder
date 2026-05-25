"""
Tests for pathfinding module
"""

import unittest
from unittest.mock import MagicMock, patch
from qgis.core import QgsPoint


class TestNode(unittest.TestCase):
    """Tests for Node class"""

    def test_node_creation(self):
        """Test creating a Node"""
        from shortest_path_router.pathfinding import Node

        point = QgsPoint(10, 20)
        node = Node(point=point, feature_id=1, segment_index=0)

        self.assertEqual(node.point.x(), 10)
        self.assertEqual(node.point.y(), 20)
        self.assertEqual(node.feature_id, 1)
        self.assertEqual(node.segment_index, 0)

    def test_node_equality(self):
        """Test node equality comparison"""
        from shortest_path_router.pathfinding import Node

        point1 = QgsPoint(10, 20)
        point2 = QgsPoint(10, 20)

        node1 = Node(point=point1, feature_id=1, segment_index=0)
        node2 = Node(point=point2, feature_id=1, segment_index=0)

        self.assertEqual(node1, node2)

    def test_node_hashing(self):
        """Test that nodes can be used in sets/dicts"""
        from shortest_path_router.pathfinding import Node

        point = QgsPoint(10, 20)
        node = Node(point=point, feature_id=1, segment_index=0)

        node_set = {node}
        self.assertIn(node, node_set)


class TestEdge(unittest.TestCase):
    """Tests for Edge class"""

    def test_edge_creation(self):
        """Test creating an Edge"""
        from shortest_path_router.pathfinding import Node, Edge

        start = Node(point=QgsPoint(0, 0), feature_id=1, segment_index=0)
        end = Node(point=QgsPoint(10, 0), feature_id=1, segment_index=1)

        edge = Edge(
            start_node=start,
            end_node=end,
            length=10,
            feature_id=1,
            bearing=90
        )

        self.assertEqual(edge.length, 10)
        self.assertEqual(edge.bearing, 90)


class TestAStarPathfinder(unittest.TestCase):
    """Tests for A* pathfinding algorithm"""

    def test_simple_path(self):
        """Test finding path in simple network"""
        from shortest_path_router.pathfinding import Node, Edge, AStarPathfinder

        # Create simple 3-node network: 1 -- 2 -- 3
        node1 = Node(point=QgsPoint(0, 0), feature_id=1, segment_index=0)
        node2 = Node(point=QgsPoint(10, 0), feature_id=1, segment_index=1)
        node3 = Node(point=QgsPoint(20, 0), feature_id=1, segment_index=2)

        # Create mock graph
        graph = MagicMock()
        graph.node_neighbors = {
            node1: [Edge(node1, node2, 10, 1, 0)],
            node2: [Edge(node2, node3, 10, 1, 0)],
            node3: []
        }

        pathfinder = AStarPathfinder(graph)
        path, distance = pathfinder.find_path(node1, node3)

        self.assertEqual(len(path), 3)
        self.assertEqual(distance, 20)

    def test_no_path(self):
        """Test when no path exists"""
        from shortest_path_router.pathfinding import Node, AStarPathfinder

        # Create 2 disconnected nodes
        node1 = Node(point=QgsPoint(0, 0), feature_id=1, segment_index=0)
        node2 = Node(point=QgsPoint(100, 100), feature_id=2, segment_index=0)

        # Create mock graph with no connections
        graph = MagicMock()
        graph.node_neighbors = {node1: [], node2: []}

        pathfinder = AStarPathfinder(graph)
        path, distance = pathfinder.find_path(node1, node2)

        self.assertEqual(len(path), 0)
        self.assertEqual(distance, float('inf'))

    def test_heuristic(self):
        """Test heuristic calculation"""
        from shortest_path_router.pathfinding import AStarPathfinder, Node
        import math

        node1 = Node(point=QgsPoint(0, 0), feature_id=1, segment_index=0)
        node2 = Node(point=QgsPoint(3, 4), feature_id=1, segment_index=1)

        graph = MagicMock()
        pathfinder = AStarPathfinder(graph)

        # Euclidean distance: sqrt(3^2 + 4^2) = 5
        heuristic = pathfinder._heuristic(node1, node2)
        self.assertAlmostEqual(heuristic, 5.0)


class TestNetworkGraph(unittest.TestCase):
    """Tests for NetworkGraph class"""

    @patch('shortest_path_router.pathfinding.NetworkGraph._build_graph')
    def test_graph_initialization(self, mock_build):
        """Test NetworkGraph initialization"""
        from shortest_path_router.pathfinding import NetworkGraph

        layer = MagicMock()
        graph = NetworkGraph(layer, tolerance=0.001)

        self.assertEqual(graph.tolerance, 0.001)
        mock_build.assert_called_once()


class TestRoutingEngine(unittest.TestCase):
    """Tests for high-level RoutingEngine"""

    @patch('shortest_path_router.pathfinding.NetworkGraph')
    @patch('shortest_path_router.pathfinding.AStarPathfinder')
    def test_engine_initialization(self, mock_pathfinder, mock_graph):
        """Test RoutingEngine initialization"""
        from shortest_path_router.pathfinding import RoutingEngine

        layer = MagicMock()
        engine = RoutingEngine(layer)

        self.assertIsNotNone(engine.graph)
        self.assertIsNotNone(engine.pathfinder)


if __name__ == '__main__':
    unittest.main()
