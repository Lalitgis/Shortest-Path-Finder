"""
Shortest Path Router Plugin for QGIS
Version 1.0.0
Author: Your Name
Email: lalitiaas@gmail.com

This plugin provides interactive shortest path routing between two points
on a network layer using the A* algorithm.
"""

__version__ = '1.0.0'
__author__ = 'Your Name'
__email__ = 'lalitiaas@gmail.com'


def classFactory(iface):
    """
    This function is called when the plugin is loaded
    """
    from .shortest_path_router import ShortestPathRouter
    return ShortestPathRouter(iface)
