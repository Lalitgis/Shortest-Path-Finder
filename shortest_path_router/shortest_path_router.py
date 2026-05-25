"""
Shortest Path Router Plugin for QGIS
Calculates optimal routes between two points on a network using A* algorithm
"""

from PyQt5.QtWidgets import QAction
from PyQt5.QtGui import QIcon
from qgis.core import QgsApplication
import os

from .router_dialog import ShortestPathRouterDialog


class ShortestPathRouter:
    """Main plugin class for Shortest Path Router"""

    def __init__(self, iface):
        """
        Initialize the plugin

        Args:
            iface: QGIS interface object
        """
        self.iface = iface
        self.plugin_dir = os.path.dirname(__file__)
        self.dialog = None

    def initGui(self):
        """Create action that will start plugin"""
        # Create action
        self.action = QAction(
            "Shortest Path Router",
            self.iface.mainWindow()
        )
        self.action.triggered.connect(self.run)

        # Add menu item
        self.iface.addPluginToVectorMenu(
            "&Analysis",
            self.action
        )

        # Add toolbar button
        self.iface.addVectorToolBarIcon(self.action)

    def unload(self):
        """Remove the plugin menu item and icon"""
        self.iface.removePluginVectorMenu("&Analysis", self.action)
        self.iface.removeVectorToolBarIcon(self.action)

    def run(self):
        """Run plugin - show the dialog"""
        if self.dialog is None:
            self.dialog = ShortestPathRouterDialog(self.iface)

        # Show the dialog as a dockable widget
        self.iface.addDockWidget(0, self.dialog)  # 0 = Left dock area
        self.dialog.show()


def classFactory(iface):
    """Factory function called by QGIS to load the plugin"""
    return ShortestPathRouter(iface)
